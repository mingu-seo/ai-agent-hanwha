# 사내 규정 도우미

사내 규정(취업규칙)을 물으면 **근거 조항과 함께** 답하고, 연차 조회와 신청까지 처리하는 LLM 에이전트 챗봇이다.
Streamlit 화면과 FastAPI 서버가 HTTP로 분리되어 있고, 단순한 LLM 호출에서 RAG, 에이전트, LangGraph까지 단계별로 만들어 간 학습 프로젝트다.

> 에이랩 주식회사와 그 규정, 직원 데이터는 모두 가상이다.

![Python](https://img.shields.io/badge/Python-3.13%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?logo=langgraph&logoColor=white)

## 주요 기능

- **근거 있는 답변**: 62개 조항을 조항 단위로 나눠 검색하고, 답변에 근거 조항 번호를 붙인다
- **검색 방법 선택**: 벡터 · 키워드(Kiwi + BM25) · 하이브리드(RRF), 질문 다시 쓰기, 리랭커를 설정으로 바꾼다
- **업무 도우미 에이전트**: 규정 검색, 내 연차 조회, 영업일 계산, 웹 검색 중 필요한 도구를 골라 쓴다
- **사람 승인(Human-in-the-loop)**: 연차 신청 · 취소는 직원이 승인 · 수정 · 거절한 뒤에만 처리한다
- **대화 저장**: 대화와 승인 대기 상태를 SQLite에 저장해 서버를 다시 켜도 남는다
- **MCP**: 시간 MCP 서버를 도구로 가져오고, 규정 검색을 MCP 서버로 내놓는다
- **평가 체계**: 규칙 채점, LLM 채점자, 검색 지표(Hit · MRR · Recall)로 변경 효과를 잰다

## 구조

```mermaid
flowchart LR
    UI["Streamlit 화면<br/>ui.py"] -->|HTTP| API["FastAPI 서버<br/>app/"]
    API --> CHAT["/chat<br/>자유 대화"]
    API --> ASK["/ask<br/>규정 검색 RAG"]
    API --> AGENT["/agent<br/>LangGraph 에이전트"]
    ASK --> RAG["검색기<br/>Chroma · BM25"]
    AGENT --> RAG
    AGENT --> TOOLS["도구<br/>연차 DB · 영업일 · 웹 · MCP"]
    CHAT --> LLM["OpenAI"]
    ASK --> LLM
    AGENT --> LLM
```

| 모드        | 엔드포인트 | 규정 검색             | 앞 대화                                  |
| ----------- | ---------- | --------------------- | ---------------------------------------- |
| 업무 도우미 | `/agent`   | 필요할 때 도구로 검색 | 서버가 저장                              |
| 규정 검색   | `/ask`     | 항상 검색             | 요청의 `history`로 전달(최대 6개 메시지) |
| 자유 대화   | `/chat`    | 검색하지 않음         | 서버가 파일에 저장                       |

### 에이전트 그래프

```mermaid
flowchart TD
    START((시작)) -->|대화가 길면| SUM[summarize]
    START --> MODEL[model]
    SUM --> MODEL
    MODEL -->|일반 도구| TOOLS[tools]
    MODEL -->|신청 · 취소| APPROVE["approve<br/>직원의 결정을 기다림"]
    MODEL -->|답변| ANSWER[answer]
    TOOLS --> MODEL
    APPROVE --> MODEL
    ANSWER --> DONE((끝))
```

## 빠른 시작

[uv](https://docs.astral.sh/uv/)와 Python 3.13 이상, OpenAI API 키가 필요하다. 모든 명령은 저장소 루트에서 실행한다.

```bash
# 1. 의존성 설치
uv sync

# 2. 환경 변수 파일을 만들고 OPENAI_API_KEY를 넣는다
cp .env.example .env

# 3. 실습용 인사 DB 만들기 (업무 도우미에 필요)
uv run python -m step05.make_hr_db
uv run python -m step06.add_requests_table

# 4. 서버 실행: http://127.0.0.1:8000/docs
uv run uvicorn app.main:app --reload

# 5. 다른 터미널에서 화면 실행: http://127.0.0.1:8501
uv run streamlit run ui.py
```

- 벡터 DB(`data/vectordb/`)는 처음 검색할 때 만들어진다. 규정 문서나 `CHUNK_HEADER`를 바꾸면 폴더를 지우고 다시 실행한다.
- 인사 DB의 연차는 만든 해를 기준으로 한다. 해가 바뀌면 3번을 다시 실행한다.

## 설정

`.env`에 적는다. 필수는 `OPENAI_API_KEY`뿐이다.

| 키                     | 기본값                     | 설명                                           |
| ---------------------- | -------------------------- | ---------------------------------------------- |
| `MODEL_NAME`           | `gpt-6-luna`               | 답변 모델                                      |
| `REASONING_EFFORT`     | `none`                     | 추론 강도                                      |
| `MAX_OUTPUT_TOKENS`    | `800`                      | 최대 출력 토큰                                 |
| `HISTORY_TOKEN_BUDGET` | `3000`                     | `/chat`이 보내는 대화 기록의 토큰 상한         |
| `EMBEDDING_MODEL`      | `text-embedding-3-small`   | 임베딩 모델                                    |
| `RULES_PATH`           | `data/docs/alab_rules.pdf` | 규정 문서 (txt · md · pdf · hwp · docx)        |
| `VECTORDB_DIR`         | `data/vectordb`            | 벡터 DB 폴더                                   |
| `TOP_K`                | `4`                        | 검색할 조항 수                                 |
| `SEARCH_MODE`          | `vector`                   | `vector` · `keyword` · `hybrid`                |
| `QUERY_REWRITE`        | `none`                     | `none` · `rewrite` · `multi`                   |
| `RERANKER`             | `none`                     | `none` · `flashrank` · `cross-encoder`         |
| `FETCH_K`              | `12`                       | 리랭커에 넘길 후보 수                          |
| `CHUNK_HEADER`         | `none`                     | `chapter`면 조항 앞에 장 이름을 붙인다         |
| `HR_DB_PATH`           | `data/hr.db`               | 실습용 인사 DB                                 |
| `AGENT_MAX_STEPS`      | `6`                        | 에이전트 단계 상한                             |
| `MCP_ENABLED`          | `false`                    | MCP 시간 서버 사용                             |
| `TAVILY_API_KEY`       | (없음)                     | 있으면 웹 검색 도구를 켠다                     |
| `RAG_CHECK`            | `false`                    | 검색한 조항을 채점하고, 부족하면 다시 검색한다 |
| `RAG_MAX_RETRIES`      | `1`                        | 다시 검색하는 최대 횟수                        |
| `MEMORY_KEEP_TURNS`    | `3`                        | 요약하지 않고 두는 최근 질문 수                |
| `CHECKPOINT_DB`        | `data/checkpoints.db`      | 에이전트 대화 · 승인 대기 저장 파일            |

`cross-encoder`와 `flashrank`는 처음 사용할 때 모델을 내려받는다.

## API

| 메서드 | 주소                         | 설명                                                                                                    |
| ------ | ---------------------------- | ------------------------------------------------------------------------------------------------------- |
| POST   | `/agent`                     | `question`, `employee_id`, `thread_id`를 받는다. 답변과 도구 기록, 승인이 필요하면 `pending`을 돌려준다 |
| POST   | `/agent/resume`              | 승인 대기를 `approve` · `edit` · `reject`로 이어서 실행한다. 대기가 없으면 409                          |
| POST   | `/ask`                       | 규정을 검색해 답변, 근거 조항, 검색한 질문을 돌려준다                                                   |
| POST   | `/chat`                      | 자유 대화                                                                                               |
| GET    | `/chat/{session_id}/history` | 대화 기록                                                                                               |
| DELETE | `/chat/{session_id}`         | 대화 초기화                                                                                             |
| GET    | `/health`                    | 상태 확인                                                                                               |

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "연차는 며칠 전에 신청해야 해?"}'
```

`/memos`는 챗봇과 무관한 CRUD 연습용 API다.

### 규정 MCP 서버

```bash
uv run python -m app.mcp_server          # stdio
uv run python -m app.mcp_server --http   # http://127.0.0.1:8001/mcp
```

`search_rules`, `get_article` 도구와 조항 목록 리소스를 제공한다.
HTTP 모드는 **인증 없이 `0.0.0.0`(모든 네트워크 인터페이스)에서 열리므로** 신뢰할 수 있는 환경에서만 실행한다.

## 평가

### 검색 성능

정답 조항이 있는 35문항, 상위 4개 조항 기준이다.

| 검색 설정                              | Hit@4 | MRR  | Recall@4 | 문항당 |
| -------------------------------------- | ----- | ---- | -------- | ------ |
| 벡터                                   | 89%   | 0.81 | 87%      | 0.28초 |
| 하이브리드                             | 97%   | 0.90 | 94%      | 0.28초 |
| 하이브리드 + 질문 다시 쓰기            | 100%  | 0.91 | 98%      | 1.72초 |
| 하이브리드 + cross-encoder             | 100%  | 0.96 | 97%      | 2.01초 |
| 하이브리드 + 다시 쓰기 + cross-encoder | 100%  | 0.97 | 97%      | 2.93초 |

별도 실험(32문항)에서 `flashrank` 리랭커는 Hit@4가 28%로 떨어졌다. 전체 기록은 [`evals/history.csv`](evals/history.csv)에 있다.

### 답변 품질

`gpt-6-luna`, 3회 평균이다.

| 단계           | 문항 수 | 전체 통과(평균/최저) | 출처 정확도 |
| -------------- | ------- | -------------------- | ----------- |
| 검색 없음      | 42      | 36% / 36%            | 0%          |
| 조항 검색(RAG) | 42      | 92% / 90%            | 89%         |
| 검색 개선      | 45      | 92% / 91%            | 100%        |

검색 개선 단계는 앞 대화에 기대는 문항을 더한 평가셋이라 위 두 줄과 직접 비교하기는 어렵다.

### 에이전트

17문항 × 3회다.

| 설정                     | 도구 선택 | 승인 | 규칙 | 모두 통과 | 문항당 |
| ------------------------ | --------- | ---- | ---- | --------- | ------ |
| 기본 (`RAG_CHECK=false`) | 94%       | 100% | 100% | 94%       | 3.9초  |
| `RAG_CHECK=true`         | 94%       | 100% | 96%  | 90%       | 5.4초  |

### 평가 실행

```bash
# API 비용 없이 도는 테스트
uv run pytest tests/test_graders.py tests/test_rag.py tests/test_hybrid.py tests/test_agent.py tests/test_graph.py

# 아래는 실제 LLM · 임베딩을 호출한다 (비용 발생)
uv run python -m evals.retrieval --search hybrid --label 이름
uv run python -m evals.run_eval --rag --runs 3 --label 이름
uv run python -m evals.agent_eval --runs 3 --label 이름
uv run python -m evals.compare 이전결과.json 이후결과.json
uv run pytest tests/test_eval.py
```

인자 없이 `uv run pytest`를 실행하면 유료 평가까지 함께 돈다.

## 폴더 구조

```text
app/
├── main.py          # FastAPI 앱
├── config.py        # 설정값
├── llm.py           # LLM 호출과 구조화 출력
├── guards.py        # 인젝션 의심 · 프롬프트 유출 · 답변 점검
├── judge.py         # LLM 채점자
├── mcp_server.py    # 규정 MCP 서버
├── routers/         # /agent, /ask, /chat, /memos
├── rag/             # 문서 읽기, 조항 분할, 벡터 · 키워드 검색, 리랭커
├── agent/           # 도구, MCP 클라이언트, 에이전트 실행
└── graph/           # 에이전트 그래프, 채점하며 다시 찾는 검색
prompts/             # 프롬프트 (Markdown)
data/docs/           # 가상의 취업규칙 (txt · pdf · hwp)
evals/               # 평가셋, 채점기, 평가 스크립트
tests/               # 테스트
step01/ ~ step06/    # 단계별 실습 스크립트
ui.py                # Streamlit 화면
```

`step01/`~`step06/`은 학습 기록이며, 일부 초기 스크립트는 현재 코드와 맞지 않아 실행되지 않는다.

## 알려진 한계

이 프로젝트는 학습용이며 실제 업무에 그대로 쓸 수 있다.

- **인증이 없다.** `employee_id`를 요청으로 받아 누구나 다른 직원의 기록을 조회하고 신청할 수 있다
- 대화 요약은 만들어지지만 현재 모델 호출에는 전달되지 않아, 오래된 대화는 기억하지 못한다
- 연차 취소의 승인 화면에는 신청 번호가 표시되지 않는다
- 영업일 계산은 주말과 창립기념일만 빼고, 법정 공휴일은 모른다
- 부서장 승인 흐름은 없다
- `data/checkpoints.db`를 정리하는 규칙이 없어 계속 커진다

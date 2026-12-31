# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 프로젝트

사내 규정(에이랩 주식회사)을 묻는 LLM 챗봇. Streamlit 화면(`ui.py`)과 FastAPI 서버(`app/`)가 HTTP로 분리되어 있다. 단계별로 만들어 가는 학습 프로젝트라서 주석, docstring, 로그, 예외 메시지를 한국어(`~다`체)로 쓴다. 사용자에게 보이는 답변은 존댓말이다.

## 명령어

패키지 관리는 uv를 쓴다 (Python 3.13+). `.env.example`을 `.env`로 복사해 API 키를 넣는다. 린터는 설정되어 있지 않다.

```powershell
uv sync
uv run uvicorn app.main:app --reload          # 서버: http://127.0.0.1:8000/docs
uv run streamlit run ui.py                    # 화면: 서버가 먼저 떠 있어야 한다

uv run pytest tests/test_graders.py                              # LLM을 부르지 않는 빠른 테스트
uv run pytest tests/test_graders.py::test_injection_detector     # 테스트 하나
uv run pytest tests/test_eval.py                                 # 실제 LLM 호출 (비용 발생, MIN_PASS_RATE 기본 0.8)

uv run python -m evals.run_eval --runs 3 --label 이름     # --with-rules: 근거 없는 문항에 규정 전체를 넣는다
uv run python -m evals.compare 이전결과.json 이후결과.json

uv run python -m step03.split_long            # step 스크립트는 루트에서 -m으로 실행한다
```

- 인자 없는 `uv run pytest`는 `test_eval.py`까지 돌려 API 비용이 든다.
- 데이터 경로(`data/`, `evals/`)가 상대 경로라서 모든 명령은 저장소 루트에서 실행한다.

## 구조

### 답변 경로

`POST /chat` (`app/routers/chat.py`)의 흐름:

1. `Conversation`이 `data/conversations/{session_id}.json`에서 기록을 읽는다. `session_id`는 파일 이름이 되므로 `SESSION_ID_PATTERN`(`app/models.py`)으로 제한한다.
2. `trim_by_tokens`가 `HISTORY_TOKEN_BUDGET` 안으로 기록을 자른다. 저장은 전체를 한다.
3. `generate_answer`(`app/llm.py`)가 LangChain `ChatOpenAI`(Responses API)로 구조화 출력 `ChatAnswer`(`app/schemas.py`)를 받는다. 모든 LLM 실패는 `LLMError`로 바뀌고 라우터에서 503이 된다.
4. `app/guards.py` 검사. 시스템 프롬프트 유출만 답변을 차단하고, 인젝션 의심과 `check_answer` 문제는 로그만 남긴다.

`ChatAnswer`의 필드 `description`은 모델에게 전달되는 지시이므로, 바꾸면 답변과 평가 점수가 달라진다. 설정값은 `app/config.py`에 모여 있고, 프롬프트는 `prompts/*.md`를 `load_prompt`가 `{{키}}` 치환해 읽는다.

`/memos` 라우터는 챗봇과 무관한 메모리 저장 CRUD 연습이다.

### 평가

`evals/run_eval.py`는 서버를 거치지 않고 `generate_answer`를 직접 부른다. `evals/dataset.jsonl`의 문항마다 스키마 → 규칙(`graders.grade_rule`) → LLM 채점자(`app/judge.py`) 순으로 보고, 앞 단계에서 떨어지면 다음 단계를 건너뛴다. 답변 생성, 규칙 검사, 채점자는 반드시 같은 `context`를 봐야 한다. 점수표는 `README.md`에 버전별로 기록한다.

`app/judge.py`는 `grade_judge` 안에서 늦게 import한다. API 키 없이 규칙 테스트를 돌리기 위해서다.

### RAG (진행 중)

`app/rag/`는 아직 서버에 연결되어 있지 않다. `load_document`(txt·md·pdf·hwp·docx) → `split_by_article`(조항 하나 = 청크 하나, `article`·`title`·`chapter` 메타데이터)까지 있고, 검색 단계는 없다. 그래서 지금 서버는 규정 본문 없이 답하며, 규정 주입(`prompts/grounded.md`)은 평가에서만 쓴다. 원본 문서는 `data/docs/`에 있다.

### 학습용 코드

- `step01/`~`step03/`은 장별 실습 스크립트다. 일부는 지금 `app/`에 없는 이름(`generate_reply`, `MAX_TOKENS`)을 import해 실행되지 않는다. 제품 코드가 아니므로 `app/` 변경에 맞춰 고칠 필요는 없다.
- `app/cost.py`, `app/chat_utils.py`, 루트의 `main.py`는 서버가 쓰지 않는 실습 흔적이다.
- 모델 가격은 `evals/run_eval.py`의 `PRICE_PER_1M`에 직접 적혀 있다. `MODEL_NAME`을 바꾸면 함께 고친다.

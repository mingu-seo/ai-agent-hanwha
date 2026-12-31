import datetime
import random
import math

now = datetime.datetime.now()
print(type(now))
print(now.strftime("%Y-%m-%d %H:%M"))

greetings = ["안녕하세요!", "반갑습니다!", "무엇을 도와드릴까요?"]
print(random.choice(greetings))

print(math.ceil(7 / 2))

from datetime import datetime
from math import ceil as round_up

print(datetime.now().year)
print(round_up(3.2))

# step01/chapter08.py
from app.chat_utils import add_message, format_history, ALLOWED_ROLES, is_valid_message, trim_history

conversation = []
add_message(conversation, "system", "너는 사내 규정 도우미다.")
add_message(conversation, "user", "연차는 며칠이야?")
print(format_history(conversation))
print(ALLOWED_ROLES)

import os
from dotenv import load_dotenv

load_dotenv()          # .env 파일을 읽어 환경 변수로 등록

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("MODEL_NAME", "gpt-6-luna")
timeout = os.getenv("TIMEOUT_SECONDS", "30")

print("API 키 설정 여부:", bool(api_key))
print(f"모델: {model}")
print(f"타임아웃: {timeout} ({type(timeout).__name__})")
print(os.getenv("NOT_EXIST"))

print(is_valid_message({"role": "user", "content": "연차?"}))     # True
print(is_valid_message({"role": "admin", "content": "연차?"}))    # False
print(is_valid_message({"role": "user", "content": "   "}))        # False

for m in trim_history(conversation):
    print(m["role"], m["content"])

# step01/chapter08.py
from app.config import MODEL_NAME, MAX_TOKENS

print(MODEL_NAME, MAX_TOKENS, type(MAX_TOKENS))


len = 10
print(len(conversation))
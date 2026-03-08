# 라이브러리
import os
from openai import OpenAI

# OpenAI 클라이언트
openai_client = OpenAI(
    api_key = os.environ.get("OPENAI_API_KEY")
)

# 모델
GPT_MODEL_TYPE = "gpt-4o-mini"

# 대화 context 예시
context = [
  {"role" : "system", "content" : "이모지를 반드시 사용하세요"},
  {"role" : "user", "content" : "나는 대한민국 사람 입니다."},
  {"role" : "assistant", "content" : "알겠습니다. 당신은 대한민국 사람 입니다."},
  {"role" : "user", "content" : "나의 국적은 뭘까? 내가 사는 나라의 대통령은 누굴까?"}
]

# completions 방식
completion_result = openai_client.chat.completions.create(
  model=GPT_MODEL_TYPE,
  messages=context
)

print(completion_result)

# responses 방식
response_result = openai_client.responses.create(
  model=GPT_MODEL_TYPE,
  input=context
)

print(response_result)
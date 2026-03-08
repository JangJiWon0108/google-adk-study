# 라이브러리
import os
from google import genai
from google.genai import types

# Gemini Client 객체 생성
gemini_client = genai.Client(
    api_key = os.environ.get("GOOGLE_API_KEY")
)

# 모델명
GEMINI_MODEL_TYPE = "gemini-2.5-flash"

# 시스템 프롬프트
SYSTEM_PROMPT = """
이모지를 반드시 사용해서 답변하세요.
"""

# =================== Single Turn Text Generation (Stream X) ===================
response_single_stream_no = gemini_client.models.generate_content(
    model = GEMINI_MODEL_TYPE,
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature = 1.0,
        topP = 0.95,
        topK = 40
        # presencePenalty = 0.0,
        # frequencyPenalty = 0.0,
        # responseLogprobs = True
    ),
    contents = "대한민국에 대해 1줄로 간단히 설명해줘"
)

print(response_single_stream_no)

# =================== Multi Turn Text Generation (Stream X) ===================

# chat 생성 (create 메서드)
# - 모델 및 config 지정 가능
chat = gemini_client.chats.create(
    model="gemini-2.0-flash",
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature = 1.0,
        topP = 0.95,
        topK = 40,
        presencePenalty = 0.0,
        frequencyPenalty = 0.0,
        responseLogprobs = True
    )
)

print("시스템 프롬프트 : {}".format(chat._config.system_instruction))

# 첫 번째 대화
response = chat.send_message("나는 대한민국 사람입니다")
print("첫 번째 대화 response : {}".format(response.text))
print("히스토리 전체 : {}".format(chat.get_history()))

# 두 번째 대화
response = chat.send_message("내가 사는 나라의 대통령이 누구야?")
print("두 번째 대화 response : {}".format(response.text))
print("히스토리 전체 : {}".format(chat.get_history()))


# =================== Single Turn Text Generation (Stream O) ===================
response_single_stream_yes = gemini_client.models.generate_content_stream(
    model = GEMINI_MODEL_TYPE,
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature = 1.0,
        topP = 0.95,
        topK = 40,
        presencePenalty = 0.0,
        frequencyPenalty = 0.0,
        responseLogprobs = True
    ),
    contents = "대한민국에 대해 50자로 설명"
)

for chunk in response_single_stream_yes:
    print(chunk.text, end = "###\n", flush=True)


# =================== Multi Turn Text Generation (Stream O) ===================
# chat 생성 (create 메서드)
# - 모델 및 config 지정 가능
chat = gemini_client.chats.create(
    model="gemini-2.0-flash",
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature = 1.0,
        topP = 0.95,
        topK = 40,
        presencePenalty = 0.0,
        frequencyPenalty = 0.0,
        responseLogprobs = True
    )
)

print("시스템 프롬프트 : {}".format(chat._config.system_instruction))

# 첫 번째 대화
response = chat.send_message_stream("나는 대한민국 사람입니다")
print("첫 번째 대화 response")
for chunk in response:
    print(chunk.text, end = "###\n", flush=True)

print("히스토리 전체 : {}".format(chat.get_history()))

# 두 번째 대화
response = chat.send_message_stream("내가 사는 나라의 대통령이 누구야?")
print("두 번째 대화 response")
for chunk in response:
    print(chunk.text, end = "###\n", flush=True)

print("히스토리 전체 : {}".format(chat.get_history()))
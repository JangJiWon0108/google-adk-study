# 라이브러리
import os
from google import genai
from google.genai import types

# Client 객치
gemini_client = genai.Client(
    api_key = os.environ.get("GOOGLE_API_KEY")
)

# 모델
GEMINI_MODEL_TYPE = "gemini-2.5-flash-lite"

# 시스템 프롬프트
SYSTEM_PROMPT = ""

# 테스트를 위한 쿼리
QUERY = "겨울에 대한 짧은 시를 15자 이내로 지으세요."

# LLM Call 메서드
def llm_call(temperature_value : float) -> str:
    return gemini_client.models.generate_content(
            model = GEMINI_MODEL_TYPE,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature = temperature_value,
                # topP = 0.95,
                # topK = 40
                # presencePenalty = 0.0,
                # frequencyPenalty = 0.0,
                # responseLogprobs = True
            ),
            contents = QUERY
        ).text


# Loop 돌면서 temperature 실험
for temperature_value in [0.0, 0.5, 1, 1.5, 2.0]:
    print("temperature = {}".format(temperature_value))
    for count in range(3):
        llm_answer = llm_call(temperature_value)
        print("="*50)
        print(llm_answer)
    print("\n\n")
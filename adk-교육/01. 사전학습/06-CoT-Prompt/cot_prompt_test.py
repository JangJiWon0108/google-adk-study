# 라이브러리
import os
from google import genai
from google.genai import types

# google genai Client 객체 생성
client = genai.Client(
    api_key = os.environ.get("GOOGLE_API_KEY")
)

# LLM 모델
GEMINI_MODEL_TYPE = "gemini-2.5-flash-lite"

# 시스템 프롬프트
SYSTEM_PROMPT = ""

# 일반 프롬프트
STANDARD_PROMPT = """
지원은 프로젝트를 위해 총 120페이지 문서를 검토해야합니다.
첫째 날은 전체의 1/4 를 검토했습니다.
둘째 날은 남은 분량의 1/3 을 검토했습니다.
셋째 날은 팀원 중 한명이 10페이지를 대신 검토해줬습니다.
마지막 날은 남은 분량의 절반을 검토했습니다.

지원이 아직 검토하지 못한 페이지 수는? 정답만 말해주세요.
"""

# CoT 프롬프트
CoT_PROMPT = """
다음은 복잡한 논리 문제를 단계별로 해결하는 예시입니다. 
마지막 질문에 대해 동일한 방식으로 "단계별 추론 과정"을 거쳐 정답을 도출해 주세요.

### 예시 (Example)
질문: 
과일 가게에 사과가 50개 있었습니다. 오전에 15개를 팔았고, 오후에 상한 사과 5개를 버렸습니다. 
그 후 남은 사과의 절반을 근처 보육원에 기부했습니다. 저녁에 사과 20개를 새로 들여왔다면, 현재 사과는 몇 개인가요?

추론 과정:
1. 시작 수량: 50개
2. 판매 후: 50 - 15 = 35개
3. 폐기 후: 35 - 5 = 30개
4. 기부 전 수량: 30개
5. 기부 후(절반): 30 / 2 = 15개 남음
6. 새로 들여온 수량 추가: 15 + 20 = 35개
정답: 35개

---

### 본 질문 (Your Task)
질문: 
지원이네 팀은 5명으로 구성되어 있습니다. 지원이는 이번 프로젝트를 위해 총 120페이지의 문서를 검토해야 합니다.
1. 첫째 날, 지원이는 전체의 1/4을 검토했습니다.
2. 둘째 날, 남은 분량의 1/3을 검토했습니다.
3. 셋째 날, 팀원 중 한 명인 '김영훈' 시니어님이 지원이가 검토해야 할 분량 중 10페이지를 대신 검토해 주었습니다.
4. 마지막 날, 지원이는 남은 분량의 정확히 절반을 끝냈습니다.

지원이가 아직 검토하지 못한 페이지는 몇 페이지인가요? 단계별로 생각해서(Let's think step by step) 답을 도출해 주세요.
"""

# LLM Call 메서드
def llm_call(user_prompt : str) -> str:
    return client.models.generate_content(
        model = GEMINI_MODEL_TYPE,
        config = types.GenerateContentConfig(
            system_instruction = SYSTEM_PROMPT,
            temperature = 1.0
        ),
        contents = user_prompt
    ).text

# Main 
if __name__ == "__main__":
    print("="*50)
    print("일반 프롬프트")
    print("="*50, end = "\n")

    for x in range(5):
        result = llm_call(STANDARD_PROMPT)
        print(result, end = "\n")

    print("="*50)
    print("CoT 프롬프트")
    print("="*50, end = "\n")

    for x in range(5):
        result = llm_call(CoT_PROMPT)
        print(result, end = "\n")
from google import genai
from google.genai import types
from config.config import Settings
import time
from config.logging import get_logger
from openai import OpenAI
from openai.types.beta.realtime import ResponseTextDeltaEvent

# 환경변수 로딩
settings = Settings()

# 커스텀 로거
log = get_logger("01-cl-llm-answer")

# Gen AI Client 객체 생성
client = genai.Client(
    api_key = settings.GEMINI_API_KEY
)
 
# ============================== Text Generation (스트림x) ==============================
# response = client.models.generate_content(
#     model = settings.GEMINI_MODEL_TYPE,
#     config = types.GenerateContentConfig(
#             system_instruction = "반드시 답변을 한국어로 하세요. 반드시 답변을 3줄 이내로 하세요.",
#             temperature = 0.1
#        ),
#     contents = "대한민국의 대통령이 누구야?"
# )

# print("스트림X")
# print(response.text)

# ============================== Text Generation (스트림O) ==============================
# print("\n스트림O")
# response = client.models.generate_content_stream(
#     model = settings.GEMINI_MODEL_TYPE,
#     config = types.GenerateContentConfig(
#             system_instruction = "반드시 답변을 한국어로 하세요.",
#             temperature = 0.1
#        ),
#     contents = "대한민국의 역사를 300자 내외로 아주 상세하게 설명해줘."
# )

# print("타입 : {}".format(response)) # <generator object Models.generate_content_stream at 0x7794e363dfe0>
# print("for 로 출력")
# for chunk in response:
#     print(chunk.text, end = "#####", flush = True)
#     time.sleep(1)


# ============================== Text Generation (스트림X) 기본 로깅/예외 처리 ==============================
def run_chat_log_except_no_stream(query : str) -> str:

    log.info("run_chat_log_except_no_stream 함수 진입점")

    try:
        openai_client = OpenAI(
            api_key = settings.OPENAI_API_KEY
        )

        response = openai_client.responses.create(
            model = "gpt-4o-mini",
            temperature = 0.5,
            input = [
                {"role" : "system", "content" : "반드시 한글로 답변하세요"},
                {"role" : "user", "content" : query}
            ]
        )
        
        log.info("Gemini 응답 성공적으로 받아옴")

        return response.output_text
    
    except Exception as e:
        log.info("에러 발생 : {}".format(e))

    finally:
        log.info("finally 구문")


# ============================== Text Generation (스트림O) 기본 로깅/예외 처리 ==============================
def run_chat_log_except_yes_stream(query : str) -> str:

    log.info("run_chat_log_except_yes_stream 함수 진입점")

    try:
        openai_client = OpenAI(
            api_key = settings.OPENAI_API_KEY
        )

        response = openai_client.responses.create(
            model = "gpt-4o-mini",
            temperature = 0.5,
            stream = True,
            input = [
                {"role" : "system", "content" : "반드시 한글로 답변하세요"},
                {"role" : "user", "content" : query}
            ]
        )
        
        log.info("Gemini 응답 성공적으로 받아옴")

        return response 
    
    except Exception as e:
        log.info("에러 발생 : {}".format(e))

    finally:
        log.info("finally 구문")


# main 진입점
if __name__ == "__main__":
    query = input("질문 입력 : ")
    # result = run_chat_log_except_no_stream(query)
    # log.info("응답 : {}".format(result))


    result = run_chat_log_except_yes_stream(query)
    print("리턴 : {}".format(result))
    for chunk in result:
        if type(chunk).__name__ == 'ResponseTextDeltaEvent':
            log.info(chunk.delta)

            # print 사용
            # print(chunk.delta, end = "", flush=True)

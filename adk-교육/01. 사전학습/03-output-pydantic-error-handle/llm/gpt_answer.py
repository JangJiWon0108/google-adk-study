# 외부 라이브러리APIRouter
from openai import OpenAI

# 커스텀 모듈
from schemas.request_model import ReqModel
from schemas.response_model import ResModel
from config.properties import Settings
from config.logging import get_logger

# 환경변수
settings = Settings()

# 로깅
log = get_logger("02-fastapi-llm-answer")

# OpenAI Client 객체 생성
openai_client = OpenAI(
    api_key = settings.OPENAI_API_KEY
)

# 시스템 프롬프트
SYSTEM_PROMPT = """
[**아래 지침을 반드시 따르세요**]
- 반드시 **한국어**로 답변 하세요. 
- **이모지**를 최대한 많이 사용하세요.
"""

# GPT 답변 메서드
# 로깅/예외 처리 추가
# Input/Output 모두 Pydantic 모델 사용
def get_llm_answer(req: ReqModel) -> ReqModel:

    log.info("Input : {}".format(req.model_dump_json()))

    try:
        response = openai_client.responses.create(
            model = settings.OPENAI_MODEL_TYPE,
            temperature = req.temperature,
            input = [
                {"role" : "system", "content" : SYSTEM_PROMPT},
                {"role" : "user", "content" : req.query}
            ]
        )

        response = ResModel(
            status = True,
            answer = response.output_text
        )

        log.info("Output  : {}".format(response.model_dump_json()))

        # log.info("error 발생!")
        # 1/0
    
        return response

    except Exception as e:
        log.info("에러 발생 : {}".format(e))

        error_response = ResModel(
            status = False,
            error = str(e)
        )

        log.info("Output  : {}".format(error_response.model_dump_json()))

        return error_response
    finally:
        log.info("finally 구문 실행")

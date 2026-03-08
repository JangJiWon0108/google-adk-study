# 외부 라이브러리
from fastapi import APIRouter
from openai import OpenAI
from openai.types.beta.realtime import ResponseTextDeltaEvent
from fastapi.responses import StreamingResponse

# 커스텀 모듈
from schemas.request_model import ReqModel
from schemas.response_model import ResModel
from config.properties import Settings
from config.logging import get_logger

# 환경변수
settings = Settings()

# 로깅
log = get_logger("02-fastapi-llm-answer")

# 라우터 객체 생성
router = APIRouter()

# OpenAI Client 객체 생성
openai_client = OpenAI(
    api_key = settings.OPENAI_API_KEY
)

# 시스템 프롬프트
SYSTEM_PROMPT = """
반드시 한국어로 답변 하세요.
"""

# /chat/no/stream 경로 POST 엔드포인트
@router.post("/chat/no/stream")
async def chat_no_stream(req : ReqModel):

    log.info("[/chat/no/stream] 요청 : {}".format(req.model_dump_json()))

    response = openai_client.responses.create(
        model = settings.OPENAI_MODEL_TYPE,
        temperature = 0.5,
        input = [
            {"role" : "system", "content" : SYSTEM_PROMPT},
            {"role" : "user", "content" : req.query}
        ]
    )

    result = ResModel(
        type = "no-stream-answer",
        status = True,
        answer = response.output_text
    )

    log.info("[/chat/no/stream] 응답 : {}".format(result.model_dump_json()))

    return result


# 스트림 응답 메서드
def call_chat_stream(query : str):

    response = openai_client.responses.create(
        model = settings.OPENAI_MODEL_TYPE,
        temperature = 0.5,
        input = [
            {"role" : "system", "content" : SYSTEM_PROMPT},
            {"role" : "user", "content" : query}
        ],
        stream = True
    )

    for chunk in response:
        if type(chunk).__name__ == 'ResponseTextDeltaEvent':
            log.info("chunk : {}".format(chunk.delta))
            yield chunk.delta
            

# /chat/yes/stream 경로 POST 엔드포인트 장지온 바부  ㅎㅎ 수타벅스에서음ㄹ수 사오자~ 몸=ㄱ마름 그래두대 ? 산책 ㄱㄱ?
# schemas 에 정의된 ResModel 로 RETRUN 하지 않고,
# fastapi의 StreamingResponse 로 리턴 (테스트용)
@router.post("/chat/yes/stream")
async def chat_no_stream(req : ReqModel):
    
    log.info("[/chat/yes/stream] 요청 : {}".format(req.model_dump_json()))

    return StreamingResponse(call_chat_stream(req.query), media_type="text/plain")
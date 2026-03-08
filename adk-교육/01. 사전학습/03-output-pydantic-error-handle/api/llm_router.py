# 외부 라이브러리
from fastapi import APIRouter

# 커스텀 모듈
from schemas.request_model import ReqModel
from schemas.response_model import ResModel
from llm.gpt_answer import get_llm_answer

# 라우터 객체 생성
router = APIRouter()

# /chat/no/stream 경로 POST 엔드포인트
@router.post("/chat/no/stream")
async def chat_no_stream(req : ReqModel) -> ResModel:

    return get_llm_answer(req)
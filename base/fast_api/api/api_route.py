from fastapi import APIRouter
from schemas.request_model import request_model
from schemas.response_model import response_model

# 라우터 객체 생성
router = APIRouter()

# /run 경로 post 엔드포인트 생성
@router.post("/run", response_model = response_model)
async def run(req : request_model):
    result_data = {
        "type" : "일반적인 질문 타입",
        "answer" : "테스트 질문 결과 입니다"   
    }
    result = response_model(**result_data)

    return result
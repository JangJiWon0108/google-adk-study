from fastapi import FastAPI
from api.llm_router import router

# fast api 객체 생성
app = FastAPI(
    title = "03-output-pydantic-error-handle App!"
)

# 라우터 include
app.include_router(
    router,
    prefix = ""
)

# 루트 헬스체크 엔드포인트
@app.get("/")
async def root():
    return {
        "status" : True,
        "message" : "헬스 체크 성공"
    }
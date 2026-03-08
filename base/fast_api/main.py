from fastapi import FastAPI
from api.api_route import router

# fastapi 객체 생성
app = FastAPI(
    title = "Fast API Server"
)

# 라우터 include 
app.include_router(
    router,
    prefix = "/jjw"
)

# 루트 헬스체크
@app.get("/")
async def root():
    return {
        "status" : "success",
        "message" : "헬스 체크 성공"
    }
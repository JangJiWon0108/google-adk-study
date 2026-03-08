from pydantic import BaseModel

# 응답 모델
class response_model(BaseModel):
    type : str
    answer : str


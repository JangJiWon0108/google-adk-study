from pydantic import BaseModel

# 요청 모델
class request_model(BaseModel):
    id : int
    name : str
    query : str

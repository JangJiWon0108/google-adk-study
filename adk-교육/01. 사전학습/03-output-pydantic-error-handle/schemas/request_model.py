from pydantic import BaseModel
from typing import Optional

class ReqModel(BaseModel):
    query : str
    temperature : Optional[float] = 0.5
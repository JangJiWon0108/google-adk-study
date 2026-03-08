from pydantic import BaseModel
from typing import Optional

class ReqModel(BaseModel):
    name : Optional[str] = ""
    query : str
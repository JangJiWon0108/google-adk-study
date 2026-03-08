from pydantic import BaseModel
from typing import Optional

class ResModel(BaseModel):
    status : bool
    answer : Optional[str] = ""
    error : Optional[str] = ""

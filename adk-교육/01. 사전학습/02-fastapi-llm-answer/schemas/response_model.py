from pydantic import BaseModel
from typing import Optional

class ResModel(BaseModel):
    type : Optional[str] = ""
    status : bool
    answer : str
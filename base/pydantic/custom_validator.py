from pydantic import BaseModel, field_validator

class User(BaseModel):
    id : int
    name : str

    @field_validator("name")
    def name_length(cls, value):
        if len(value) < 2:
            raise ValueError("이름은 2글자 이상이어야 합니다.")
        return value
    

user_data1 = {
    "id" : 1,
    "name" : "지"
}

user1 = User(**user_data1)

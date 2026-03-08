from pydantic import BaseModel
from typing import Optional

# pydantic의 Basemodel 을 상속하는 User클래스
# Optional : 값을 입력해도 되고, 안해도 되며, 입력하지 않으면 기본값 None 으로 됨
class User(BaseModel):
    id: int
    name: str
    age: Optional[int] = None   # 기본값

# 정상
user1_data = {
    "id" : 1,
    "name" : "지원",
    "age" : 20
}


# age를 입력하지 않음
user2_data = {
    "id" : 2,
    "name" : "수빈"
}

# age를 str로 입력
user3_data = {
    "id" : 3,
    "name" : "길동",
    "age" : "30"
}

# 생성
try:
    user1 = User(**user1_data)
    print("===========")
    print("user1 생성 완료 : {}".format(user1), end = "\n")

    user2 = User(**user2_data)
    print("===========")
    print("user2 생성 완료 : {}".format(user2), end = "\n")

except Exception as e:
    print("에러 발생 : ".format(e))


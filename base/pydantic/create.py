from pydantic import BaseModel

class User(BaseModel):
	id: int
	name: str
	email: str
	
user1_data = {
    "id": 1,
    "name": "지원",
    "email": "jjw@0108"
}
user1 = User(**user1_data)

print(type(user1))  # <class '__main__.User'>
print(user1)

# 에러 발생
user2_data = {
    "id": 2,
    "name": "수빈",
    "email": 12345  # 이메일은 문자열이어야 하는데 숫자로 잘못 입력
}

try:
	user2 = User(**user2_data)
except Exception as e:
	print("에러 발생:", e) # 1 validation error for User
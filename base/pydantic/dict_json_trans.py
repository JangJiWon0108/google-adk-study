from pydantic import BaseModel

class User(BaseModel):
    id : int
    name : str

user_data1 = {
    "id" : 1,
    "name" : "지원"
}

user1 = User(**user_data1)

to_dict = user1.model_dump()
to_json = user1.model_dump_json()

print("딕셔너리 : {}".format(to_dict))
print("json : {}".format(to_json))
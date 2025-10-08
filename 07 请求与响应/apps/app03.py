from fastapi import APIRouter
from typing import Union, Optional
from pydantic import BaseModel, Field, field_validator
from datetime import date
from typing import List

app03 = APIRouter()


class Addr(BaseModel):
    province: str
    city: str

# 当类型不一致时，会自动进行类型转换，例如 str "3" -> int 3
class User(BaseModel):
    # name: str = Field(regex="^a")
    name: str
    age: int = Field(default=0, gt=0, lt=100)
    birth: Union[date, None] = None
    friends: List[int] = []
    description: Optional[str] = None
    addr: Addr # 类型嵌套

    # 校验 name 字段是否为字母
    @field_validator("name")
    def name_must_alpha(cls, value):
        assert value.isalpha(), 'name must be alpha'
        return value


# 类型嵌套
class Data(BaseModel):
    data: List[User]


# 请求体数据，接收的是json对象，解析成User对象，然后进行类型检查
@app03.post("/user")
async def user(user: User):
    print(user, type(user))
    print(user.name, user.birth)
    print(user.model_dump())
    return user # fastapi 会自动将user对象转换为json对象


@app03.post("/data")
async def data(data: Data):
    return data

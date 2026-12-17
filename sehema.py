from pydantic import BaseModel


class UserCreated(BaseModel):
    username: str
    passward: str


class Userout(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class Todocreated(BaseModel):
    title: str


class Todoresponed(BaseModel):
    id: int
    title: str
    complete: bool
    user_id: int

    class Config:
        from_attributes = True

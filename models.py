from sqlalchemy import Integer, Column, String, Boolean , ForeignKey
from database import Base

class User(Base):
    __tablename__="user"
    id= Column(Integer, primary_key=True, index=True)
    username= Column(String(50), unique= True)
    passward= Column(String(200))

class Todo(Base):
    __tablename__="todos"
    id = Column(Integer, primary_key=True, index=True)
    title =  Column(String(200))
    complete  = Column(Boolean, default=False)
    user_id= Column(Integer,  ForeignKey("user.id"))


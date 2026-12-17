from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from sehema import UserCreated, Userout, Todocreated, Todoresponed, Token
from models import User, Todo
from auth import hash_passward, verify_tokken, create_tokken, verrify_passward

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post("/signup", response_model=Userout)
def signup(data: UserCreated, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.username == data.username).first()
    if existing:
        raise HTTPException(400, "User already exists")

    hashed = hash_passward(data.passward)
    new_user = User(username=data.username, passward=hashed)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user:
        raise HTTPException(401, "User not found")

    if not verrify_passward(form_data.password, user.passward):
        raise HTTPException(401, "Password is incorrect")

    token = create_tokken({"tokken": user.username})
    return {"access_token": token, "token_type": "bearer"}


@app.get("/todos", response_model=list[Todoresponed])
def get_todos(db: Session = Depends(get_db), username: str = Depends(verify_tokken)):
    user = db.query(User).filter(User.username == username).first()
    return db.query(Todo).filter(Todo.user_id == user.id).all()


@app.post("/todos", response_model=Todoresponed, status_code=201)
def create_todo(
    data: Todocreated,
    db: Session = Depends(get_db),
    username: str = Depends(verify_tokken),
):
    user = db.query(User).filter(User.username == username).first()
    todo = Todo(title=data.title, user_id=user.id)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo


@app.put("/todos/{todo_id}", response_model=Todoresponed)
def complete_todo(
    todo_id: int,
    db: Session = Depends(get_db),
    username: str = Depends(verify_tokken),
):
    user = db.query(User).filter(User.username == username).first()
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(404, "Todo not found")
    if todo.user_id != user.id:
        raise HTTPException(403, "Its not yours Todo!")

    todo.complete = True
    db.commit()
    db.refresh(todo)
    return todo


@app.delete("/todos/{todo_id}")
def delete_todo(
    todo_id: int,
    db: Session = Depends(get_db),
    username: str = Depends(verify_tokken),
):
    user = db.query(User).filter(User.username == username).first()
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(404, "Todo not found")
    if todo.user_id != user.id:
        raise HTTPException(403, "Its not yours Todo!")

    db.delete(todo)
    db.commit()
    return {"message": "Todo is been deleted"}
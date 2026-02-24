from fastapi import FastAPI,Depends,HTTPException
from schemas import Todo  as TodoSchema, TodoCreate as TodoCreateSchema
from sqlalchemy.orm import Session
from database import Base, sessionmaker, engine
from models import Todo 


#uvicorn main:app --host 0.0.0.0 --port 8000(to run the application)
Base.metadata.create_all(bind=engine) #create all the tables in models.py in the database
app = FastAPI()

#dependency for DB session
def get_db():
    db = sessionmaker()
    try:
        yield db
    finally:
        db.close()

#post =create TODO
@app.post("/todos",response_model=TodoSchema)
def create(todo:TodoCreateSchema, db:Session = Depends(get_db)):
    db_todo = Todo(**todo.dict())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

#GET- ALL todos
@app.get("/todos", response_model = list[TodoSchema])
def read_todos(db:Session = Depends(get_db)):
    return db.query(Todo).all()

#GET- single todo
@app.get("/todos/{todo_id}",response_model =TodoSchema)
def read_todo(todo_id:int,db:Session = Depends(get_db)):
    todo= db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code = 404, detail="Todo not found")
    return todo

#PUT- update todo
@app.put("/todos/{todo_id}",response_model =TodoSchema )
def update_todo(todo_id:int,updated:TodoCreateSchema,db:Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id==todo_id).first()
    if not todo:
        raise HTTPException(status_code = 404, detail="Todo not found")
    for key,value in updated.dict().items():#convert to dict as response will be json
        setattr(todo,key,value)
    db.commit()
    db.refresh(todo)
    return todo   

#DELETE- to delete todo, no data returned so response data not needed
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int,db:Session = Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()
    if not todo:
        raise HTTPException(status_code = 404, detail="Todo not found")
    db.delete(todo)
    db.commit()
    return {"message":"todo deleted success"}


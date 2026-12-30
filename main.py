from typing import Optional
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field
from database import engine,Base,db_dependency
from models import movies

app = FastAPI()

Base.metadata.create_all(bind=engine)
class moviereq(BaseModel):
  movie_id:int
  title: str
  genre: str
  duration: int
  rating: float

class movieupdate(BaseModel):
  movie_id:Optional[int]
  title: Optional[str]= Field(max_length=100)
  genre: Optional[str]
  duration: Optional[int]
  rating: Optional[float]
@app.get('/movie')
def read_tickets(db:db_dependency):
  return db.query(movies).all()
@app.get('/movie/sort')
def sort_movies(db: db_dependency,sort_by:str=Query("rating",description="duration or rating"), order:str =Query("desc", description="asc or desc")):
    validfields = ["duration","rating"]
    if sort_by not in validfields:
        raise HTTPException(status_code=400,detail=f"Invalid field. Select from {validfields}")
    if order not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Choose asc or desc")
    data = db.query(movies).all()
    sort_order = True if order == "desc" else False
    data.sort(key=lambda x: getattr(x, sort_by), reverse=sort_order)
    return data

@app.get('/movie/{movies_id}')
def readbyid(db:db_dependency , movies_id: int):
  movies_model = db.query(movies).filter(movies.movie_id == movies_id).first()
  if movies_model is None:
    raise HTTPException(status_code=404,detail='ticket is not found')
  return movies_model
@app.get('/movie/{movies_id}')
def readbyid(db:db_dependency , movies_id: int):
  movies_model =db.query(movies).filter(movies.movie_id==movies_id).first()
  if movies_model is None:
    raise HTTPException(status_code=404,detail='ticket is not found')
  return movies_model

@app.post('/create')
def create_movie(db: db_dependency,new_req:moviereq):
  movies_model= movies(**new_req.model_dump())
  db.add(movies_model)
  db.commit()
  return JSONResponse(status_code=201, content={'message':'ticket created successfully'})

@app.put('/edit/{movies_id}')
def update_movie(db: db_dependency, movies_id: int,updatedmovie:movieupdate):
  movies_model = db.query(movies).filter(movies.movie_id == movies_id).first()
  if movies_model is None:
    raise HTTPException(status_code=404,detail='ticket not found')
  if movieupdate.movie_id is not None:
    movies_model.title= movieupdate.title
  if movieupdate.genre is not None:
    movies_model.genre = movieupdate.genre
  if movieupdate.duration is not None:
      movies_model.duration = movieupdate.duration
  if movieupdate.rating is not None:
    movies_model.rating = movieupdate.rating
  db.commit()
  return JSONResponse(status_code=200, content={'message':' movies updated'})

@app.delete('/delete/{movies_id}')
def delete_todo(db: db_dependency, todo_id: int):
    movies_model = db.query(movies).filter(movies.movie_id == todo_id).first()
    if movies_model is None:
        raise HTTPException(status_code=404, detail='ticket not found')
    db.delete(movies_model)
    db.commit()
    return JSONResponse(status_code=200, content={'message': 'ticket deleted successfully'})


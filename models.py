from sqlalchemy import Column,Float ,Integer,String,Boolean
from database import Base

class movies(Base):
  __tablename__= 'movies'
  movie_id= Column(Integer,primary_key= True)
  title= Column(String)
  director=Column(String)
  genre= Column(String)
  duration= Column(Integer)
  rating= Column(Float)
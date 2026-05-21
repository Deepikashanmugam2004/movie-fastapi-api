from pydantic import BaseModel, Field
class Movie(BaseModel): 
    id:int=Field(gt=0)
    title:str=Field(min_length=1)
    director:str=Field(min_length=1)
    release_year:float=Field(gt=1900)
    rating:int=Field(ge=0, le=10)
    genre:str=Field(min_length=1)
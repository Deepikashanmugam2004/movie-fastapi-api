from fastapi import APIRouter, HTTPException, status
from app.models.movie_model import Movie
from app.database.db import movies
router=APIRouter()


#Welcome route
@router.get("/")
def welcome():
    return {"message": "Welcome to Movie API"}

# Get All Movies
@router.get("/movies")
def get_movies():
    return movies

# Get Movie By ID
@router.get("/movies/{movie_id}")
def get_movie(movie_id: int):
    for i in movies:
        if i["id"]==movie_id:
            return i
    raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="Movie not found"
    )

# Add Movie
@router.post(
    "/movies",
    status_code=status.HTTP_201_CREATED
)

def add_movie(movie:Movie):
    for i in movies :
        if i["id"]==movie.id:
            raise HTTPException(
               status_code=status.HTTP_400_BAD_REQUEST,
               detail="Movie Id already exists"   
           )   
    movies.append(movie.dict())
    return{
        "message":"Movie added successfully",
        "data":movie.dict()
    }


# Update Movie
@router.put("/movies/{movie_id}")
def update_movie(movie_id: int, updated_movie: Movie):
    for index, i in enumerate(movies):
        if i["id"] == movie_id:
            movies[index] = updated_movie.dict()
            return {
                "message": "Movie updated successfully",
                "movie": updated_movie
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Movie not found"
    )
    
# Delete Movie
@router.delete("/movies/{movie_id}")
def delete_movie(movie_id: int):
    for i in movies:
      if i["id"] == movie_id:
        movies.remove(i)
        return {
                "message": "Movie deleted successfully"
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Movie not found"
    )

# Search Movies By Title
@router.get("/search")

def search_movie(title: str):
    matched_movies = []
    for i in movies:
        if title.lower() in i["title"].lower():
            matched_movies.append(i)
    return matched_movies
from fastapi import FastAPI
from app.routes.movie_routes import router
import uvicorn
import webbrowser
import threading
import time


app = FastAPI(
    title="Movie CRUD API",
    description="FastAPI Movie CRUD application without database",
    version="1.0.0"
)


app.include_router(router)

def open_browser():
    time.sleep(1)
    webbrowser.open("http://127.0.0.1:8000/docs")

if __name__ == "__main__":
    import threading

    threading.Thread(target=open_browser).start()

    uvicorn.run(
       "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
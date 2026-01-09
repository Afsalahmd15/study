from fastapi import FastAPI
from . import model
from .database import engine
from .routers import user,blog,authentication
app = FastAPI()
app.include_router(authentication.router)
app.include_router(blog.router)

app.include_router(user.router)

model.Base.metadata.create_all(engine)





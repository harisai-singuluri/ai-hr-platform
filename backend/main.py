from fastapi import FastAPI
from database import engine
from models.user import User
from database import Base

app = FastAPI(title="AI HR Platform")

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "AI HR Platform Backend Running"}
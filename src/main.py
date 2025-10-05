import time
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl, Field
from sqlalchemy import text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional


from db import engine, SessionLocal
from models import Base, Game

app = FastAPI(title="Ludothèque API")

# CORS: autoriser l'UI sur http://localhost:8080
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Attente DB au démarrage + création des tables
@app.on_event("startup")
def init_db_with_retry():
    for _ in range(30):
        try:
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            Base.metadata.create_all(bind=engine)
            break
        except OperationalError:
            time.sleep(1)

class GameIn(BaseModel):
    name: str = Field(min_length=2, max_length=255)
    description: str = Field(min_length=5, max_length=1000)
    image: Optional[str] = ""
    age: int = Field(ge=2, le=99)
    players: str = Field(pattern=r"^\d+(-\d+)?$")
    duration: int = Field(ge=5, le=600)

class GameOut(BaseModel):
    id: int
    name: str
    description: str
    image: Optional[str]
    age: int
    players: str
    duration: int

@app.get("/health")
def health():
    with engine.connect() as conn:
        version = conn.execute(text("SELECT version();")).scalar()
    return {"ok": True, "postgres_version": version}

@app.post("/games", response_model=GameOut, status_code=201)
def create_game(g: GameIn):
    with SessionLocal() as s:
        game = Game(
            name=g.name,
            description=g.description,
            image=g.image if g.image else None,
            age=g.age,
            players=g.players,
            duration=g.duration,
        )
        s.add(game)
        s.commit()
        s.refresh(game)
        return GameOut(
            id=game.id, name=game.name, description=game.description,
            image=game.image, age=game.age, players=game.players, duration=game.duration
        )

@app.get("/games")
def list_games():
    with SessionLocal() as s:
        return [
            {
                "id": g.id, "name": g.name, "description": g.description,
                "image": g.image, "age": g.age, "players": g.players, "duration": g.duration,
            }
            for g in s.query(Game).order_by(Game.id.asc()).all()
        ]

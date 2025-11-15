from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from prometheus_fastapi_instrumentator import Instrumentator
from database import Base, engine
from routers import context

Base.metadata.create_all(bind=engine)

app = FastAPI(title="TOTEM Context Engine (FastAPI)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(context.router)

Instrumentator().instrument(app).expose(app)

@app.get("/")
def root():
    return {"status":"ok","info":"TOTEM Context Engine Running"}

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app import routes, db

app = FastAPI(title="AI Gold Analyzer Pro")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup_event():
    db.init_db()

app.include_router(routes.router)

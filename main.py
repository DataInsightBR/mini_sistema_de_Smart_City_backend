from fastapi import FastAPI
from routers.problems import router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="SmartCity API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/")
def home():
    return {
        "message": "SmartCity API Online"
    }




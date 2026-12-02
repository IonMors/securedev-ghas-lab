
from fastapi import FastAPI

from app.database import initialize_database
from app.routes.users import router as users_router

app = FastAPI(
    title="SecureDev GHAS Lab",
    description="A hands-on GitHub Advanced Security learning application",
    version="0.1.0",
)


@app.on_event("startup")
def startup_event():
    initialize_database()


@app.get("/")
def health_check():
    return {
        "status": "healthy",
        "application": "SecureDev GHAS Lab",
    }


app.include_router(users_router)

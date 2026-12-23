from fastapi import FastAPI

from app.api.v1.router import router as api_v1_router
from app.core.config import Settings


app = FastAPI(title=Settings().name)
app.include_router(api_v1_router)

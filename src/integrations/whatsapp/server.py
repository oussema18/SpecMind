
from fastapi import FastAPI

from .webhook import router


app = FastAPI(
    title="ChatGIB Webhook",
    version="1.0.0",
    docs_url=None,
    redoc_url=None,
    openapi_url=None
)

app.include_router(router)

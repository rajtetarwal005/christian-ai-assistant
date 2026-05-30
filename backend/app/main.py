from fastapi import FastAPI

from backend.app.routes.chat import (router as chat_router)

from backend.app.routes.image import (router as image_router)
from backend.app.routes.assistant import (router as assistant_router)

app = FastAPI(
    title="Christian AI Assistant"
)

app.include_router(assistant_router)
app.include_router(chat_router)
app.include_router(image_router)
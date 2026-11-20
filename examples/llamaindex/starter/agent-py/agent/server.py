from fastapi import FastAPI
from .agent import agentic_chat_router

import utils.transport
import utils.session
app = FastAPI()
app.include_router(agentic_chat_router)

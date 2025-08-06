
from fastapi import FastAPI
from mcp_server.router import router

app = FastAPI()
app.include_router(router)

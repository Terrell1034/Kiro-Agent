from fastapi import FastAPI
from .routes import router
app=FastAPI(title='MIMO AI Agent V3')
app.include_router(router)

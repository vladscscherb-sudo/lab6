import sys
import subprocess

try:
    import psycopg2
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "psycopg2-binary"])

import uvicorn
from fastapi import FastAPI

from .settings import settings
from .routers.user import router as user_router
from .db.initdb import initdb

app = FastAPI(debug=False)
app.include_router(user_router, prefix="/api/v1/users", tags=["Users"])

if __name__ == "__main__":
    initdb()
    uvicorn.run(
        app=app,
        host=settings.SERVER_ADDR,
        port=settings.SERVER_PORT,
        log_level="info"
    )
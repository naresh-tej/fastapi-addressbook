from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.status import HTTP_422_UNPROCESSABLE_ENTITY
from .config import init_db
from app.routers import addresses
from .logging_config import logger

app = FastAPI(title="Address Book API", version="1.0.0")
app.include_router(addresses.router)

@app.on_event("startup")
def on_startup():
    init_db()
    logger.info("Startup completed. DB initialized.")

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.warning("Validation error: %s", exc.errors())
    return JSONResponse(status_code=HTTP_422_UNPROCESSABLE_ENTITY, content={"detail": exc.errors()})

@app.get("/healthz")
def health():
    return {"status": "ok"}


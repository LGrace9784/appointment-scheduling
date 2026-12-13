import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from .logging_config import configure_logging
from .database import engine, Base
from . import models
from .routes import appointments
from .routes import auth
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from .rate_limit import limiter
from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.exception_handlers import request_validation_exception_handler

configure_logging()
logger = logging.getLogger(__name__)

Base.metadata.create_all(bind=engine)
logger.info("Application started successfully")

app = FastAPI(
    title="Appointment Scheduling System",
    description="API for managing customer appointments",
    version="1.0.0"
)

app.state.limiter = limiter

@app.exception_handler(RateLimitExceeded)
async def rate_limit_exception_handler(
        request: Request,
        exc: RateLimitExceeded
    ):
        logger.warning(
            "Rate limit exceeded: method=%s path=%s",
            request.method,
            request.url.path
        )

        return _rate_limit_exceeded_handler(
            request,
            exc
        )

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PATCH", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"]
)


# Makes database tables
Base.metadata.create_all(bind=engine)


# Register application routes
app.include_router(appointments.router)
app.include_router(auth.router)


@app.get("/")
def home():
    return {
        "message": "Appointment Scheduling API is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    # Record validation details without logging submitted values.
    safe_errors = [
        {
            "type": error.get("type"),
            "location": ".".join(
                str(part) for part in error.get("loc", ())
            )
        }
        for error in exc.errors()
    ]

    logger.warning(
        "Request validation failed: method=%s path=%s errors=%s",
        request.method,
        request.url.path,
        safe_errors
    )

    # Preserve FastAPI's normal validation response.
    return await request_validation_exception_handler(
        request,
        exc
    )

@app.exception_handler(Exception)
async def general_exception_handler(
    request: Request,
    exc: Exception
):
    logger.error(
        "Unexpected application error: method=%s path=%s error_type=%s",
        request.method,
        request.url.path,
        type(exc).__name__
    )

    return JSONResponse(
        status_code=500,
        content={
            "detail": "An unexpected error occurred. Please try again later."
        }
    )
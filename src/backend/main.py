from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from scalar_fastapi import Layout, Theme, add_scalar_reference

from .api import auth, contact, mcq, mock, subject, subtopics, syllabus, topics
from .core.db_config import create_db_and_tables

# Application configuration
API_PREFIX = "/api"


# Application lifespan
@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


# FastAPI application
app = FastAPI(
    title="Er. License Prep App API",
    description="Backend API for Er. License Prep App.",
    version="1.0.0",
    contact={
        "name": "Bibek Chand",
        "url": "https://github.com/bibekchand",
        "email": "bibekchand843@gmail.com",
    },
    docs_url=None,
    redoc_url=None,
    openapi_url=f"{API_PREFIX}/openapi.json",
    lifespan=lifespan,
)


# Frontend
app.frontend(
    "/",
    directory="dist",
    fallback="index.html",
)


# Scalar API documentation
_ = add_scalar_reference(
    app,
    route=f"{API_PREFIX}/docs",
    layout=Layout.MODERN,
    theme=Theme.ALTERNATE,
)


# Root endpoint
@app.get(f"{API_PREFIX}", tags=["Root"])
async def root():
    return {
        "message": "Welcome to NEC Preparation API",
        "status": "running",
        "version": app.version,
        "documentation": "/docs",
    }


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Root endpoint
@app.get("/health", tags=["Health"])
async def health():
    return {"status": "healthy"}


# API routers
app.include_router(auth.router, prefix=API_PREFIX)
app.include_router(syllabus.router, prefix=API_PREFIX)
app.include_router(subject.router, prefix=API_PREFIX)
app.include_router(topics.router, prefix=API_PREFIX)
app.include_router(subtopics.router, prefix=API_PREFIX)
app.include_router(mcq.router, prefix=API_PREFIX)
app.include_router(contact.router, prefix=API_PREFIX)
app.include_router(mock.router, prefix=API_PREFIX)

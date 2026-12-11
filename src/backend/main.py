from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.docs import get_redoc_html, get_swagger_ui_html
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from scalar_fastapi import add_scalar_reference, Layout, Theme
from .api import auth, contact, mcq, subject, subtopics, syllabus, topics
from .core.db_config import create_db_and_tables


# Asset paths
BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"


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
    lifespan=lifespan,
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://nec-frontend-five.vercel.app",
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

add_scalar_reference(app, route="/api", layout=Layout.MODERN, theme=Theme.ALTERNATE)

# Serve static assets
app.mount(
    "/assets",
    StaticFiles(directory=ASSETS_DIR),
    name="assets",
)


# Root endpoint
@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "Welcome to NEC Preparation API",
        "status": "running",
        "version": app.version,
        "documentation": "/docs",
        "redoc": "/redoc",
    }


# Health check
@app.get("/health", tags=["Health"])
async def health():
    return {"status": "healthy"}


# Custom Swagger documentation
@app.get("/docs", include_in_schema=False)
async def overridden_swagger():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} - Swagger UI",
        swagger_favicon_url="/assets/favicon.png",
    )


# Custom ReDoc documentation
@app.get("/redoc", include_in_schema=False)
async def overridden_redoc():
    return get_redoc_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} - ReDoc",
        redoc_favicon_url="/assets/favicon.png",
    )


# Browser favicon
@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return FileResponse(ASSETS_DIR / "favicon.png")


# API routers
app.include_router(auth.router)
app.include_router(syllabus.router)
app.include_router(subject.router)
app.include_router(topics.router)
app.include_router(subtopics.router)
app.include_router(mcq.router)
app.include_router(contact.router)

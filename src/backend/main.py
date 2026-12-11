from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import auth, mcq, subject, subtopics, syllabus, topics
from .core.db_config import create_db_and_tables
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.docs import get_swagger_ui_html, get_redoc_html


app = FastAPI(
    title="NEC Preparation API",
    description="Backend API for Er. License Prep App.",
    version="1.0.0",
    contact={
        "name": "Bibek Chand",
        "url": "https://github.com/bibekchand",
        "email": "bibekchand843@gmail.com"
    },
    docs_url=None,
    redoc_url=None
)

app.mount("/assets", StaticFiles(directory="assets"), name="assets")


@app.get("/docs", include_in_schema=False)
def overridden_swagger():
    return get_swagger_ui_html(openapi_url="/openapi.json", title="FastAPI", swagger_favicon_url="assets/favicon.png")


@app.get("/redoc", include_in_schema=False)
def overridden_redoc():
    return get_redoc_html(openapi_url="/openapi.json", title="FastAPI", redoc_favicon_url="assets/favicon.png")


@app.get('/favicon.ico', include_in_schema=False)
async def favicon():
    return FileResponse("assets/favicon.ico")


@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "Welcome to NEC Preparation API",
        "status": "running",
        "version": "1.0.0",
        "documentation": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health", tags=["Health"])
async def health():
    return {"status": "healthy"}


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


app.include_router(auth.router)
app.include_router(syllabus.router)
app.include_router(subject.router)
app.include_router(topics.router)
app.include_router(subtopics.router)
app.include_router(mcq.router)
app.add_middleware(CORSMiddleware,
                   allow_origins=['*'],
                   allow_credentials=True,
                   allow_methods=['*'],
                   allow_headers=['*'],
                   )

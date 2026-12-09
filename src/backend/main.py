from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import syllabus, subject, topics, subtopics, mcq

app = FastAPI()
app.include_router(syllabus.router)
app.include_router(subject.router)
app.include_router(topics.router)
app.include_router(subtopics.router)
app.include_router(mcq.router)
app.add_middleware(CORSMiddleware,
                   allow_origins=['*'],
                   allow_credentials=['*'],
                   allow_methods=['*'],
                   allow_headers=['*'],
                   )

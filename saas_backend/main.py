from fastapi import FastAPI
from app import url_shortener,image,pdf
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="SaaS Backend")

# include routers
app.include_router(url_shortener.router)
app.include_router(image.router)
app.include_router(pdf.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # frontend URL
    allow_methods=["*"],                       # allow POST, GET, etc.
    allow_headers=["*"],                       # allow all headers
    allow_credentials=True,
)
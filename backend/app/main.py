from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import career

app = FastAPI(title="Career Transition OS API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Include routers
app.include_router(career.router)

@app.get("/")
async def root():
    return {"message": "Career Transition OS API"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

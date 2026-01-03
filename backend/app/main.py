"""FastAPI application entry point"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import quotes

app = FastAPI(
    title="Aquila-X Pricing Engine",
    description="Enterprise-Grade, Claim-Aware, Fault-Weighted Car Insurance Pricing & Underwriting Engine",
    version="1.0.0"
)

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(quotes.router, prefix="/v1", tags=["quotes"])


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "ok"}



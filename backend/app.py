from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
import os
import logging

# Import routers from routes folder
from routes import auth, issues, parties
from logging_config import setup_logging

# Setup logging
setup_logging()
logger = logging.getLogger(__name__)

# Create app instance
app = FastAPI(
    title="Civic Voting Platform API",
    description="API backend for Civic Platform MVP",
    version="1.0.0",
    docs_url="/docs",      # Swagger UI (default: /docs)
    redoc_url="/redoc",    # ReDoc documentation
)

# Environment-based configuration
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

# CORS configuration based on environment (refactored for readability)
base_cors_config = {
    "allow_methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    "allow_headers": ["Content-Type", "Authorization", "Accept", "X-Requested-With"]
}

if ENVIRONMENT == "production":
    cors_config = base_cors_config.copy()
    cors_config["allow_origins"] = ["https://yourdomain.com"]
    cors_config["allow_methods"] = ["GET", "POST", "PUT", "DELETE"]  # restrict methods in production
    cors_config["allow_headers"] = ["Content-Type", "Authorization", "Accept"]  # restrict headers in production
else:
    cors_config = base_cors_config.copy()
    cors_config["allow_origins"] = ["http://localhost:3000", "http://127.0.0.1:3000"]

# Add trusted host middleware for security
app.add_middleware(
    TrustedHostMiddleware, 
    allowed_hosts=["localhost", "127.0.0.1", "*.yourdomain.com"]
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_config["allow_origins"],
    allow_credentials=True,
    allow_methods=cors_config["allow_methods"],
    allow_headers=cors_config["allow_headers"],
)

# Include sub-routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(issues.router, prefix="/issues", tags=["Issues"])
app.include_router(parties.router, prefix="/parties", tags=["Parties"])

# Root endpoint to test server running
@app.get("/", tags=["Health"])
async def root():
    logger.info("Health check endpoint accessed")
    return {
        "message": "✅ Civic Platform Backend API Running",
        "version": "1.0.0",
        "environment": ENVIRONMENT,
        "status": "healthy"
    }

# Health check endpoint
@app.get("/health", tags=["Health"])
async def health_check():
    """Detailed health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": "2024-01-01T00:00:00Z",
        "version": "1.0.0",
        "environment": ENVIRONMENT
    }

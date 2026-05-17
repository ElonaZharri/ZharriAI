# config/production/settings.py
# Production environment configuration

import os
from dotenv import load_dotenv

load_dotenv()

# Environment
ENVIRONMENT = "production"
DEBUG = False

# Database
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable required in production")

# Cache
CACHE_BACKEND = os.getenv("CACHE_BACKEND", "redis")
CACHE_TTL = int(os.getenv("CACHE_TTL", "3600"))

# Logging
LOG_LEVEL = "INFO"
LOG_FORMAT = "json"

# Agent execution
AGENT_TIMEOUT = int(os.getenv("AGENT_TIMEOUT", "60"))
AGENT_MAX_RETRIES = int(os.getenv("AGENT_MAX_RETRIES", "5"))

# API
API_HOST = "0.0.0.0"
API_PORT = int(os.getenv("API_PORT", "8000"))
API_WORKERS = int(os.getenv("API_WORKERS", "4"))

# Security
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "").split(",")

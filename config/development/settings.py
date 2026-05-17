# config/development/settings.py
# Development environment configuration

import os
from dotenv import load_dotenv

load_dotenv()

# Environment
ENVIRONMENT = "development"
DEBUG = True

# Database
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://user:password@localhost:5432/zharri_ai_dev"
)

# Cache
CACHE_BACKEND = "memory"  # "memory", "redis", "memcached"
CACHE_TTL = 300  # seconds

# Logging
LOG_LEVEL = "DEBUG"
LOG_FORMAT = "json"

# Agent execution
AGENT_TIMEOUT = 30  # seconds
AGENT_MAX_RETRIES = 3

# API
API_HOST = "0.0.0.0"
API_PORT = 8000
API_WORKERS = 1

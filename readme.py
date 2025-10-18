# ──────────────────────────────────────────────
# Project Dependencies Overview
# ──────────────────────────────────────────────
# fastapi        → Web framework for building APIs (handles /signup, /login, etc.)
# uvicorn        → ASGI server that runs the FastAPI application
# celery[redis]  → Task queue system for running background jobs (email, push, etc.)
# redis          → Message broker used by Celery to store and manage queued tasks
# python-dotenv  → Loads environment variables from .env file (for secrets/configs)
# firebase-admin → Sends push notifications using Firebase Cloud Messaging (FCM)
# smtplib        → Built-in Python module to send emails through SMTP
# ──────────────────────────────────────────────
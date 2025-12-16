#!/usr/bin/env python3
"""
Hugging Face Spaces entry point for the FastAPI application.
"""
import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "src.app.main:app",
        host="0.0.0.0",
        port=7860,  # Hugging Face Spaces default port
        log_level="info"
    )


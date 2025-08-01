"""
Entry point for running the FastAPI server with uvicorn.
"""

import logging

logging.basicConfig(level=logging.INFO)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("server.api:app", host="0.0.0.0", port=8000, reload=True)

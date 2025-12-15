# backend/main_server.py
import uvicorn

if __name__ == "__main__":
    # Runs the FastAPI application using Uvicorn server on port 8000
    # reload=True is great for development as it restarts the server on file change
    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)


# backend/main.py
# Simple backend for the ECG classifier prototype.
# This file receives ECG image uploads, saves them, and returns a JSON response.
# The real ECG analysis logic will be added later.
#
# Last edited: 2026-05-12
# Updated by: user request to make the syntax easier to understand.
#
# Inputs:
#   - POST /analyze: a form upload with field name `image`
#   - GET /health: no input required
#
# Outputs:
#   - GET /health: JSON {"status": "ok"}
#   - POST /analyze: JSON with filename, message, prediction, and confidence

#---------------------------------------------------------------------------------

# Import the web framework and file upload helpers from FastAPI.
from fastapi import FastAPI, File, UploadFile, Form

# Import a helper to send JSON responses back to the frontend.
from fastapi.responses import JSONResponse

# Import a path helper so we can manage folders and file locations.
from pathlib import Path

# Import a helper to copy the uploaded file contents into a saved file.
import shutil

# Create the FastAPI application object.
app = FastAPI(title="ECG Classifier Backend")

# Build the upload folder path next to this file.
UPLOAD_DIR = Path(__file__).resolve().parent / "uploads"

# Create the upload folder if it does not already exist.
UPLOAD_DIR.mkdir(exist_ok=True)


@app.get("/health")
def health_check():
    # This function runs when someone sends a GET request to /health.
    # the server is alive.
    return {"status": "ok"}


@app.post("/analyze")
async def analyze_ecg_image(
    image: UploadFile = File(...),
    species: str = Form(...)
):  
    # --- CLEANUP: keep only 2 files in uploads folder ---
    files = sorted(UPLOAD_DIR.glob("*"), key=lambda f: f.stat().st_mtime)

    if len(files) >= 2:
        files[0].unlink()   # delete the oldest file

    # Save file
    file_path = UPLOAD_DIR / image.filename
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    # Dummy prediction (for now)
    prediction = "pending"
    confidence = None
    abnormality = None

    result = {
        "filename": image.filename,
        "species": species,
        "message": "Image received successfully.",
        "prediction": prediction,
        "abnormality": abnormality,
        "confidence": confidence
    }

    return JSONResponse(content=result)


from fastapi import FastAPI, UploadFile, File, HTTPException
import json

app = FastAPI(title="JSON Ingestion Service")


@app.post("/upload")
async def upload_json(file: UploadFile = File(...)):
    if file.content_type not in ("application/json", "text/plain"):
        raise HTTPException(
            status_code=415,
            detail="Only JSON files are accepted (content-type: application/json)",
        )

    contents = await file.read()

    try:
        data = json.loads(contents)
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=f"Invalid JSON: {e}")

    return {"filename": file.name, "data": data}

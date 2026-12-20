from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile, status

from support_agent.config import KNOWLEDGE_BASE_DIR

router = APIRouter(prefix="/upload", tags=["upload"])
MAX_BYTES = 10 * 1024 * 1024


@router.post("/")
def upload_file(file: UploadFile = File(...)):
    filename = Path(file.filename or "").name
    if not filename or Path(filename).suffix.lower() not in {".pdf", ".txt"}:
        raise HTTPException(status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
                            detail="Only PDF and TXT files are supported")
    content = file.file.read(MAX_BYTES + 1)
    if not content:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Uploaded file is empty")
    if len(content) > MAX_BYTES:
        raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                            detail="File is larger than 10 MB")
    KNOWLEDGE_BASE_DIR.mkdir(parents=True, exist_ok=True)
    destination = KNOWLEDGE_BASE_DIR / filename
    if destination.exists():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="A file with this name already exists")
    destination.write_bytes(content)
    return {"message": "File uploaded. Run scripts/ingest_knowledge_base.py to index it.",
            "filename": filename, "success": True}

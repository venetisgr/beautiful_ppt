from fastapi import APIRouter, HTTPException, UploadFile, File

from app.services.pptx_parser import extract_content_from_pptx

router = APIRouter()


@router.post("/pptx")
async def upload_pptx(file: UploadFile = File(...)):
    """Upload a .pptx file and extract its content."""
    if not file.filename or not file.filename.endswith(".pptx"):
        raise HTTPException(status_code=400, detail="File must be a .pptx file")

    try:
        contents = await file.read()
        result = extract_content_from_pptx(contents)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to parse .pptx: {str(e)}")

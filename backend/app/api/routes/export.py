from fastapi import APIRouter, HTTPException
from fastapi.responses import Response

from app.schemas.presentation import ExportRequest
from app.services.pptx_generator import generate_pptx
from app.services.html_generator import generate_html_presentation

router = APIRouter()


@router.post("/pptx")
async def export_pptx(request: ExportRequest):
    """Generate and return a .pptx file."""
    try:
        slides = [s.model_dump() for s in request.slides]
        pptx_bytes = generate_pptx(slides, request.title, request.theme_id)
        filename = request.title.replace(" ", "_").lower()[:50] + ".pptx"
        return Response(
            content=pptx_bytes,
            media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation",
            headers={"Content-Disposition": f'attachment; filename="{filename}"'},
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/html")
async def export_html(request: ExportRequest):
    """Generate and return a self-contained HTML presentation."""
    try:
        slides = [s.model_dump() for s in request.slides]
        html_content = generate_html_presentation(slides, request.title, request.theme_id)
        filename = request.title.replace(" ", "_").lower()[:50] + ".html"
        return Response(
            content=html_content,
            media_type="text/html",
            headers={"Content-Disposition": f'attachment; filename="{filename}"'},
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

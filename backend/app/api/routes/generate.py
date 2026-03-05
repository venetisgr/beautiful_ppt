from fastapi import APIRouter, HTTPException

from app.schemas.presentation import (
    ClarifyRequest,
    ClarifyResponse,
    GenerateOutlineRequest,
    PresentationOutline,
    RefineSlideRequest,
)
from app.services import claude_service

router = APIRouter()


@router.post("/clarify", response_model=ClarifyResponse)
async def clarify(request: ClarifyRequest):
    """Generate clarifying questions based on raw user input."""
    try:
        questions = claude_service.generate_clarifying_questions(request.raw_input)
        return ClarifyResponse(questions=questions)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/outline")
async def outline(request: GenerateOutlineRequest):
    """Generate a structured slide outline from user input."""
    try:
        result = claude_service.generate_slide_outline(
            raw_input=request.raw_input,
            tone=request.tone,
            max_slides=request.max_slides,
            audience=request.audience,
            additional_context=request.additional_context,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/refine")
async def refine(request: RefineSlideRequest):
    """Refine a single slide's content."""
    try:
        result = claude_service.refine_slide_content(
            slide=request.slide.model_dump(),
            instruction=request.instruction,
            tone=request.tone,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/speaker-notes")
async def speaker_notes(request: dict):
    """Generate speaker notes for slides."""
    try:
        slides = request.get("slides", [])
        tone = request.get("tone", "professional")
        result = claude_service.generate_speaker_notes(slides, tone)
        return {"slides": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

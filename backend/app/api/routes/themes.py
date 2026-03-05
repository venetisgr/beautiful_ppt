from fastapi import APIRouter

from app.schemas.presentation import ThemeInfo

router = APIRouter()

AVAILABLE_THEMES = [
    ThemeInfo(
        id="corporate-blue",
        name="Corporate Blue",
        description="Clean, professional design with blue tones. Perfect for business presentations.",
        category="professional",
    ),
]


@router.get("/", response_model=list[ThemeInfo])
async def list_themes():
    """List all available presentation themes."""
    return AVAILABLE_THEMES

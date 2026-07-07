from fastapi import APIRouter

router = APIRouter(tags=["News"])


@router.get("/news")
def news():
    return {
        "headline": [
            "IHSG menguat",
            "BBCA naik 2%"
        ]
    }

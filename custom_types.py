import pydantic


class OCRResult(pydantic.BaseModel):
    text: str
    confidence: float

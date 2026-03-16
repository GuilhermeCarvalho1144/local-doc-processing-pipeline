import os
import uuid
import datetime
import logging
import inngest
import inngest.fast_api
from custom_types import OCRResult
from ocr import OcrProcessor
from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

ocr = OcrProcessor()

ingest_client = inngest.Inngest(
    app_id="local-doc-processing",
    logger=logging.getLogger("uvicorn"),
    is_production=False,
    serializer=inngest.PydanticSerializer(),
)


@ingest_client.create_function(
    fn_id="local_doc_processing/ocr",
    trigger=inngest.TriggerEvent(event="local_doc_processing/ocr_request"),
)
async def apply_ocr(ctx: inngest.Context):
    def _apply_ocr(pdf_path: str) -> str:
        result, confidence = ocr.apply_ocr(pdf_path)
        return OCRResult(text=result, confidence=confidence)

    pdf_path = ctx.event.data["pdf_path"]
    result = await ctx.step.run(
        "ocr-request", lambda: _apply_ocr(pdf_path), output_type=OCRResult
    )
    return {"text": result.text, "confidence": result.confidence}


app = FastAPI()
inngest.fast_api.serve(app, ingest_client, [apply_ocr])

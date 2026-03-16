import os
import uuid
import datetime
import logging
import inngest
import inngest.fast_api
from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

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
    return {"text": "This is the extracted text from the document."}


app = FastAPI()
inngest.fast_api.serve(app, ingest_client, [])

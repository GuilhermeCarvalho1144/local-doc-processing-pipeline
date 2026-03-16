import os
import numpy as np
from pathlib import Path
from dotenv import load_dotenv
from custom_types import OCRResult
from docling.datamodel.base_models import InputFormat
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.pipeline_options import (
    PdfPipelineOptions,
    RapidOcrOptions,
    smolvlm_picture_description,
)

load_dotenv()


class OcrProcessor:
    def __init__(self):
        self.pipeline_options = PdfPipelineOptions(
            generate_page_images=True,
            images_scale=1.0,
            do_ocr=True,
            do_picture_description=True,
            ocr_options=RapidOcrOptions(),
            picture_description_options=smolvlm_picture_description,
        )

        self.converter = DocumentConverter(
            format_options={
                InputFormat.PDF: PdfFormatOption(
                    pipeline_options=self.pipeline_options
                )
            }
        )

    def apply_ocr(self, pdf_path: str) -> OCRResult:
        pdf = Path(pdf_path)
        if not pdf.is_file():
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")
        result = self.converter.convert(pdf_path)
        document = result.document
        confidence = result.confidence.ocr_score
        if confidence is None or np.isnan(confidence):
            confidence = 0.0
        return document.export_to_markdown(), confidence

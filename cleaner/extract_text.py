import trafilatura
from config.logger import logger

def extract_main_text(html: str) -> str:
    logger.info("Extracting main article text")

    text = trafilatura.extract(
        html,
        include_comments=False,
        include_tables=False
    )

    if not text:
        raise Exception("Text extraction failed")

    logger.info(f"Extracted text length: {len(text)} characters")
    logger.info(f"Text preview:\n{text[:400]}")

    return text.strip()

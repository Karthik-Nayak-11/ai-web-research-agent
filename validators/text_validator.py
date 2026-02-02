from config.logger import logger

def validate_text(text: str) -> bool:
    words = text.split()
    symbol_ratio = sum(not c.isalnum() for c in text) / len(text)

    logger.info(f"Word count: {len(words)}")
    logger.info(f"Symbol ratio: {round(symbol_ratio,3)}")

    if len(words) < 150:
        logger.warning("Validation failed: too short")
        return False

    if symbol_ratio > 0.4:
        logger.warning("Validation failed: too many symbols")
        return False

    logger.info("Text validation passed")
    return True

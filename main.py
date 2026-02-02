from fetcher.fetch_url import fetch_url
from cleaner.extract_text import extract_main_text
from validators.text_validator import validate_text
from chains.summarize_chain import build_chain
from config.logger import logger

def run_pipeline(url: str):

    logger.info("PIPELINE STARTED")

    html = fetch_url(url)
    logger.info(f"HTML size: {len(html)} characters")

    text = extract_main_text(html)
    text = text[:12000]

    if not validate_text(text):
        raise Exception("Text validation failed")

    logger.info("Sending text to LLM")

    chain = build_chain()
    result = chain.invoke({"text": text})

    logger.info("LLM returned structured output")

    return result


if __name__ == "__main__":
    url = input("Enter URL: ")

    try:
        output = run_pipeline(url)

        logger.info("PIPELINE COMPLETED SUCCESSFULLY")
        print("\n====== FINAL RESULT ======\n")
        print(output.model_dump_json(indent=2))

    except Exception as e:
        logger.error("PIPELINE FAILED")
        print("Pipeline failed:", str(e))

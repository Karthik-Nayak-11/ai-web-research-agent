from langchain_openai import AzureChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.output_parsers import PydanticOutputParser
from schemas.summary_schema import AgentResponse
from config.settings import *
from config.logger import logger

def build_chain():

    logger.info("Building LLM chain")

    llm = AzureChatOpenAI(
        api_key=AZURE_OPENAI_API_KEY,
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_version=AZURE_OPENAI_API_VERSION,
        deployment_name=AZURE_OPENAI_DEPLOYMENT_NAME,
        temperature=0
    )

    parser = PydanticOutputParser(pydantic_object=AgentResponse)

    prompt = PromptTemplate(
        template="""
You are a neutral information extraction system analyzing historical and factual content.

Using ONLY the text below, produce a JSON object in this format:

{format_instructions}

Text:
{text}
""",
        input_variables=["text"],
        partial_variables={
            "format_instructions": parser.get_format_instructions()
        }
    )

    logger.info("Prompt template ready")

    return prompt | llm | parser

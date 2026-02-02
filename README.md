# AI Web Research Agent

A resilient AI-powered web scraping and summarization pipeline that fetches webpage content, extracts meaningful text, validates input quality, and generates structured summaries using Azure OpenAI and LangChain. The project includes a Streamlit UI for interactive usage and TXT export.

This project mirrors real-world enterprise research agents used for competitive intelligence, market research, and knowledge management.

---

## Features

- Fetches webpage content using HTTP
- Extracts main article text using Trafilatura
- Validates extracted content quality
- Summarizes content using Azure OpenAI via LangChain
- Enforces structured output using Pydantic
- Step-by-step logging for observability
- Streamlit web UI
- Download summary as TXT file

---

## Tech Stack

- Python
- requests
- trafilatura
- LangChain
- Azure OpenAI
- Pydantic
- Streamlit
- python-dotenv

---

## Project Structure

```
ai-web-research-agent/
│
├── fetcher/
│ └── fetch_url.py
│
├── cleaner/
│ └── extract_text.py
│
├── validators/
│ └── text_validator.py
│
├── schemas/
│ └── summary_schema.py
│
├── chains/
│ └── summarize_chain.py
│
├── config/
│ ├── settings.py
│ └── logger.py
│
├── main.py
├── app.py
├── .env
└── requirements.txt
```

---

## Setup

### 1. Clone Repository


```
git clone <your-repo-url>
cd ai-web-research-agent
```




### 2. Install Dependencies


```
pip install -r requirements.txt
```

---

## Azure OpenAI Configuration

Create a `.env` file in project root:


```
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your_api_key
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT_NAME=your_deployment_name
```

---

## Run Backend (CLI)


```
python main.py
```

Enter a URL when prompted.

---

## Run Streamlit UI


```
streamlit run app.py
```

Open browser and paste a webpage URL.

---

## Output Format

- TLDR  
- Key Points  
- Entities  
- Claims  
- Risks  

Downloadable as TXT.

---

## Why This Project

This system demonstrates:

- Handling unreliable web sources  
- Signal extraction from noisy HTML  
- LLM prompt control  
- Structured output validation  
- Production-style architecture  

---

## Future Improvements

- Retry on LLM parsing failure  
- Chunking for long articles  
- Caching results  
- JSON download option  
- Docker support  

---
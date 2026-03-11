# Fast FAQ Agent (FastAPI + LangChain + MongoDB)

Overview
- Small FAQ agent that answers user questions by querying a MongoDB collection and using a LangChain-driven agent for nicer responses.
- Supports English and Thai: Thai questions are translated to English for internal reasoning/tool calls, then the final reply is translated back to Thai.

Requirements
- Python 3.10+ and a virtual environment
- MongoDB (local or remote)
- A Google GenAI (Gemini) API key

Environment
Create a `.env` with the following variables:

- `GEMINI_API_KEY` — your Google GenAI API key
- `GEMINI_MODEL_NAME` — optional model name (defaults in code)
- `MONGO_URI` — MongoDB connection URI
- `DB_NAME` — database name used for FAQs
- `COLLECTION_NAME` — collection name used for FAQs

Populate FAQ data
- To load the example FAQs in `data/faq.json` into MongoDB run:

```bash
python app/import.py
```

Run the API
- Install dependencies and run the FastAPI server:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

HTTP API
- `GET /` — health / info
- `POST /ask` — body JSON `{ "question": "..." }` returns `{ "question": "...", "answer": "..." }`

Behavior notes
- The agent will attempt to find a matching FAQ using the `search_faq` tool (queries the configured MongoDB collection).
- If the user asks in Thai, the system will translate the question to English for reasoning and tool calls, then translate the final answer back to Thai.
- The API returns the final assistant text as a plain string in `answer`.

Examples
- English:

```bash
curl -s -X POST http://127.0.0.1:8000/ask -H "Content-Type: application/json" \
	-d '{"question":"What are your shop opening hours?"}'
```

- Thai:

```bash
curl -s -X POST http://127.0.0.1:8000/ask -H "Content-Type: application/json" \
	-d '{"question":"ร้านเปิดกี่โมง"}'
```

If you want, I can also add a small examples/ tests script to exercise both Thai and English flows.

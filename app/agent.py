import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from app.tool import search_faq
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model= os.getenv("GEMINI_MODEL_NAME", "gemini-3-flash-preview"),
    google_api_key=os.getenv("GEMINI_API_KEY")
)


# Instruct the assistant to reply in the same language as the user (Thai or English),
# use a friendly and concise tone, and consult the `search_faq` tool when appropriate.
system_prompt = (
    "You are a helpful assistant. Detect the user's language. If the user asks in Thai, first translate the question into English and perform all internal reasoning and tool calls in English. "
    "After producing the answer in English, translate the final answer back into Thai, keeping the translation natural and polite. If the user asks in English, proceed normally in English. "
    "Use a friendly, concise, and polite tone. When you need factual information, use the provided tool `search_faq` (call it using the English version of the question when you translated). "
    "If the tool reports it cannot find an answer, apologize in the user's language and offer to rephrase or ask a clarifying question. "
    "Always return the final answer in the user's original language and include short, actionable suggestions if appropriate."
)

agent = create_agent(llm, tools=[search_faq], system_prompt=system_prompt)


def ask_agent(question: str):
    # The agent expects messages formatted like a chat; invoke and extract the final reply text.
    return agent.invoke({"messages": [{"role": "user", "content": question}]})
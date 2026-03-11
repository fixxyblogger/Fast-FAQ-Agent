from app.db import faq_collection
from langchain.tools import tool
import re


def _contains_thai(text: str) -> bool:
    return bool(re.search(r"[\u0E00-\u0E7F]", text))


@tool
def search_faq(question: str) -> str:
    """Search for information for Answers. Returns answer in same language as question when possible."""
    # Try exact-phrase match first (escape regex special chars)
    try:
        escaped = re.escape(question.strip())
        result = faq_collection.find_one({"question": {"$regex": escaped, "$options": "i"}})
    except Exception:
        result = None

    # Fallback: try splitting into tokens (helps when stored questions are shorter)
    if not result:
        tokens = [t for t in re.split(r"\s+", question.strip()) if t]
        if tokens:
            pattern = "|".join(re.escape(t) for t in tokens[:10])
            try:
                result = faq_collection.find_one({"question": {"$regex": pattern, "$options": "i"}})
            except Exception:
                result = None

    if result:
        return result.get("answer", "")

    # Localized fallback message
    if _contains_thai(question):
        return "ขอโทษ ฉันหาไม่พบคำตอบสำหรับคำถามนี้ คุณต้องการให้ฉันช่วยค้นหาวิธีถามใหม่หรือไม่"

    return "Sorry, I couldn't find an answer for that question. Would you like me to rephrase or try a different query?"
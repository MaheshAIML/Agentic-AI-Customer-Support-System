# agent.py
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from tools import (
    search_company_policy,
    check_order_status,
    create_support_ticket,
)

# Force load .env from the exact same folder as agent.py
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file.")

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    temperature=0,
)

tools = [
    search_company_policy,
    check_order_status,
    create_support_ticket,
]

SYSTEM_PROMPT = (
    "You are a helpful customer support assistant. "
    "Use search_company_policy for policy questions (refunds, delivery, warranty). "
    "Use check_order_status for order ID lookups. "
    "Use create_support_ticket for complaints or damaged items—ask for the customer's name first if missing."
)

agent = create_react_agent(llm, tools, prompt=SYSTEM_PROMPT)

def ask_agent(question: str, history=None) -> str:
    messages = []
    if history:
        for msg in history:
            messages.append((msg["role"], msg["content"]))
    messages.append(("user", question))

    result = agent.invoke({"messages": messages})
    content = result["messages"][-1].content
    if isinstance(content, list):
        return "".join(part.get("text", "") for part in content if isinstance(part, dict))
    return str(content)



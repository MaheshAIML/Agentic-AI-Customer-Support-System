# tools.py
from langchain.tools import tool
from rag_pipeline import search_knowledge_base
from database import create_ticket

# Sample order database
ORDERS = {
    "ORD101": "Shipped",
    "ORD102": "Delivered",
    "ORD103": "Processing"
}

@tool
def search_company_policy(question: str) -> str:
    """Search company PDFs for refund, delivery, warranty, and product policies."""
    return search_knowledge_base(question)

@tool
def check_order_status(order_id: str) -> str:
    """Check customer order status using order ID (e.g., ORD101)."""
    status = ORDERS.get(order_id.upper())
    if status:
        return f"Order {order_id.upper()}: {status}"
    return "Order ID not found. Please verify your order ID."

@tool
def create_support_ticket(customer_name: str, issue: str) -> str:
    """Create a support ticket for customer complaints, damaged items, or unresolved issues."""
    return create_ticket(customer_name, issue)


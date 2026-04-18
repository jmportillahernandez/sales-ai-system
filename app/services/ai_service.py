from sqlalchemy.orm import Session
from openai import OpenAI
from app.config import settings
from app.services.sales_service import get_sales_summary

client = OpenAI(api_key=settings.OPENAI_API_KEY)


def generate_sales_insight(
    db: Session,
    seller_name: str | None = None,
    branch_name: str | None = None,
):
    summary = get_sales_summary(db, seller_name=seller_name, branch_name=branch_name)

    prompt = f"""
You are a senior retail sales analyst specialized in the Friedman methodology.
Analyze the following sales KPIs and provide:

1. A concise executive summary
2. 3 strengths
3. 3 risks or improvement opportunities
4. 3 practical actions to improve sales performance

Data:
- Seller: {seller_name or "All"}
- Branch: {branch_name or "All"}
- Total Revenue: {summary['total_revenue']}
- Total Tickets: {summary['total_tickets']}
- Total Units: {summary['total_units']}
- Average Conversion Rate: {summary['avg_conversion_rate']}
- Average Ticket: {summary['avg_ticket']}
- Average Items per Ticket: {summary['avg_items_per_ticket']}

Respond in professional Spanish.
"""

    response = client.responses.create(
        model=settings.OPENAI_MODEL,
        input=prompt,
    )

    return {
        "filters": {
            "seller_name": seller_name,
            "branch_name": branch_name,
        },
        "summary": summary,
        "analysis": response.output_text,
    }
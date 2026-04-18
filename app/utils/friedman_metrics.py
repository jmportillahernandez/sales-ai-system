def calculate_avg_ticket(revenue: float, tickets: int) -> float:
    if tickets <= 0:
        return 0.0
    return round(revenue / tickets, 2)


def calculate_items_per_ticket(units: int, tickets: int) -> float:
    if tickets <= 0:
        return 0.0
    return round(units / tickets, 2)


def build_kpi_summary(record) -> dict:
    return {
        "seller_name": record.seller_name,
        "branch_name": record.branch_name,
        "sale_date": str(record.sale_date),
        "tickets": record.tickets,
        "units": record.units,
        "revenue": record.revenue,
        "conversion_rate": record.conversion_rate,
        "avg_ticket": record.avg_ticket,
        "items_per_ticket": record.items_per_ticket,
    }
def classify_email(text):
    text = text.lower()

    sales_keywords = [
        "price", "pricing", "plan", "plans", "cost", "quote",
        "purchase", "buy", "subscription", "product", "demo"
    ]

    hr_keywords = [
        "leave", "salary", "job", "career", "hr",
        "working hours", "interview", "vacancy"
    ]

    support_keywords = [
        "issue", "problem", "complaint", "error",
        "not working", "support", "help", "bug", "crash"
    ]

    for word in sales_keywords:
        if word in text:
            return "Sales"

    for word in hr_keywords:
        if word in text:
            return "HR"

    for word in support_keywords:
        if word in text:
            return "Support"

    return "General"


def detect_priority(text):
    text = text.lower()

    if any(word in text for word in ["urgent", "immediately", "asap", "critical"]):
        return "High"

    if any(word in text for word in ["soon", "early", "priority"]):
        return "Medium"

    return "Low"
    
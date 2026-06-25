# reply_generator.py

def generate_reply(text, category, tone, priority):
    category = category.strip().lower()
    tone = tone.strip().lower()

    if category == "support":
        if tone == "negative":
            return "We sincerely apologize for the inconvenience. Your issue has been marked as high priority and our support team will contact you shortly."
        return "Thank you for reaching out. Our support team will assist you soon."

    if category == "sales":
        return "Thank you for your interest in our products. Our sales team will share pricing and plan details with you shortly."

    if category == "hr":
        return "Thank you for contacting HR. We will review your request and respond at the earliest."

    return "Thank you for your message. We will get back to you shortly."


# ✅ Test only when this file is run directly
if __name__ == "__main__":
    print(generate_reply(
        text="The app keeps crashing and I am very frustrated",
        category="Support",
        tone="Negative",
        priority="High"
    ))

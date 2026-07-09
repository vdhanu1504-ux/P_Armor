def build_notification(title: str, message: str, severity: str = "info"):
    return {"title": title, "message": message, "severity": severity}
def build_dashboard_payload(assets, telemetry, anomalies):
    return {
        "assets": len(assets),
        "telemetry": len(telemetry),
        "anomalies": len(anomalies),
        "status": "online",
    }
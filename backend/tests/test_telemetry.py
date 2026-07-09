from app.services.analytics_service import summary_metrics

class Row:
    def __init__(self, value):
        self.value = value

def test_summary_metrics():
    result = summary_metrics([Row(10), Row(20), Row(30)])
    assert result["count"] == 3
    assert result["avg"] == 20
from app.services.simulator_service import build_sample

def test_build_sample():
    row = build_sample(1, 10)
    assert row["asset_id"] == 1
    assert "sensor_name" in row
    assert "value" in row
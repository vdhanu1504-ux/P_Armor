from random import choice
from app.utils.generator import generate_sensor_value, generate_status, sine_drift

SENSORS = [
    ("vibration", "mm/s", 10, 0, 25),
    ("temperature", "C", 70, 40, 110),
    ("pressure", "bar", 120, 80, 180),
    ("current", "A", 18, 10, 30),
    ("flow", "L/min", 250, 100, 400),
    ("acoustic", "dB", 60, 30, 90),
]

def build_sample(asset_id: int, step: int):
    sensor_name, unit, base, min_v, max_v = choice(SENSORS)
    drift = sine_drift(step, amplitude=4.0, period=50)
    value = generate_sensor_value(base, drift=drift, noise=2.0)
    status = generate_status(value, min_v, max_v)
    return {
        "asset_id": asset_id,
        "sensor_name": sensor_name,
        "unit": unit,
        "value": value,
        "status": status,
    }
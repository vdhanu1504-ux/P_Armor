import random
import math

def generate_sensor_value(base: float, drift: float = 0.0, noise: float = 1.5):
    return round(base + drift + random.uniform(-noise, noise), 2)

def generate_status(value: float, min_v: float, max_v: float):
    if value < min_v or value > max_v:
        return "alarm"
    if value < min_v + 5 or value > max_v - 5:
        return "warning"
    return "normal"

def sine_drift(step: int, amplitude: float = 3.0, period: int = 60):
    return amplitude * math.sin(2 * math.pi * step / period)
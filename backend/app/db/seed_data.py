from sqlalchemy.orm import Session
from app.models.asset import Asset
from app.models.sensor import Sensor

def seed_demo_data(db: Session):
    if db.query(Asset).first():
        return

    assets = [
        Asset(name="Pump-01", asset_type="Pump", location="Line A", health_score=97.5),
        Asset(name="Motor-01", asset_type="Motor", location="Line B", health_score=91.2),
        Asset(name="Compressor-01", asset_type="Compressor", location="Line C", health_score=88.9),
    ]
    db.add_all(assets)
    db.commit()
    db.flush()

    all_assets = db.query(Asset).all()
    sensors = []
    for asset in all_assets:
        sensors.extend([
            Sensor(asset_id=asset.id, name="vibration", unit="mm/s", baseline=10, min_value=0, max_value=25),
            Sensor(asset_id=asset.id, name="temperature", unit="C", baseline=70, min_value=40, max_value=110),
            Sensor(asset_id=asset.id, name="pressure", unit="bar", baseline=120, min_value=80, max_value=180),
            Sensor(asset_id=asset.id, name="current", unit="A", baseline=18, min_value=10, max_value=30),
        ])
    db.add_all(sensors)
    db.commit()
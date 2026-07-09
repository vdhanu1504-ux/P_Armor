from sqlalchemy.orm import Session
from app.models.sensor import Sensor
from app.schemas.sensor import SensorCreate

def create_sensor(db: Session, obj: SensorCreate):
    sensor = Sensor(**obj.model_dump())
    db.add(sensor)
    db.commit()
    db.refresh(sensor)
    return sensor

def list_sensors(db: Session):
    return db.query(Sensor).all()
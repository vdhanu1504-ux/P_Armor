from app.db.session import engine
from app.db.base import Base

from app.models.asset import Asset
from app.models.sensor import Sensor
from app.models.telemetry import Telemetry
from app.models.anomaly import Anomaly
from app.models.maintenance import Maintenance
from app.models.user import User

def init_db():
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    init_db()
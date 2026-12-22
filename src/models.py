from dataclasses import dataclass
from datetime import datetime
@dataclass
class FaultRecord:
    device_model: str
    fault_time: datetime
    description: str
    repair_person: str
    duration_hours: float
    resolved: bool

from datetime import datetime, timezone
from . import db

def utcnow():
    return datetime.now(timezone.utc).replace(tzinfo=None)

class Settings(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    preferred_temperature = db.Column(db.Float, default=24.0)
    anticipation_minutes = db.Column(db.Integer, default=60)
    hot_threshold = db.Column(db.Float, default=2.0)
    ema_alpha = db.Column(db.Float, default=0.3)
    automatic_mode = db.Column(db.Boolean, default=True)

class SensorState(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    indoor_temperature = db.Column(db.Float, default=30.0)
    outdoor_temperature = db.Column(db.Float, default=35.0)
    presence = db.Column(db.Boolean, default=False)
    window_open = db.Column(db.Boolean, default=False)
    simulation_time = db.Column(db.String(5), default="17:00")
    expected_arrival = db.Column(db.String(5), default="18:00")
    updated_at = db.Column(db.DateTime, default=utcnow)

class ACState(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    status = db.Column(db.String(5), default="OFF")
    target_temperature = db.Column(db.Float, default=24.0)
    updated_at = db.Column(db.DateTime, default=utcnow)

class Arrival(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    arrival_time = db.Column(db.String(5), nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow)

class DecisionLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, default=utcnow)
    simulation_time = db.Column(db.String(5))
    context_json = db.Column(db.Text)
    reasoning_json = db.Column(db.Text)
    action = db.Column(db.String(5))
    reason = db.Column(db.String(500))
    rule_name = db.Column(db.String(100))
    execution_status = db.Column(db.String(30))

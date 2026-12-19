from flask import Blueprint, jsonify, request
from . import db
from .models import Settings, SensorState, ACState, Arrival, DecisionLog
from .services import evaluate, predicted_arrival

api = Blueprint("api", __name__)

@api.get("/health")
def health():
    return jsonify(status="ok", application="SmartHome-Aura")

@api.get("/state")
def state():
    s, cfg, ac = SensorState.query.first(), Settings.query.first(), ACState.query.first()
    return jsonify(sensors={
        "indoor_temperature": s.indoor_temperature, "outdoor_temperature": s.outdoor_temperature,
        "presence": s.presence, "window_open": s.window_open,
        "simulation_time": s.simulation_time, "expected_arrival": s.expected_arrival
    }, settings={
        "preferred_temperature": cfg.preferred_temperature,
        "anticipation_minutes": cfg.anticipation_minutes, "hot_threshold": cfg.hot_threshold,
        "ema_alpha": cfg.ema_alpha, "automatic_mode": cfg.automatic_mode
    }, ac={"status": ac.status, "target_temperature": ac.target_temperature},
       predicted_arrival=predicted_arrival(cfg.ema_alpha))

@api.post("/sensors")
def update_sensors():
    data = request.get_json(silent=True) or {}
    s = SensorState.query.first()
    try:
        for key, low, high in [
            ("indoor_temperature", -10, 60), ("outdoor_temperature", -30, 60)
        ]:
            if key in data:
                value = float(data[key])
                if not low <= value <= high: raise ValueError(f"{key} hors limites")
                setattr(s, key, value)
        for key in ("presence", "window_open"):
            if key in data:
                if not isinstance(data[key], bool): raise ValueError(f"{key} doit être booléen")
                setattr(s, key, data[key])
        for key in ("simulation_time", "expected_arrival"):
            if key in data:
                import re
                if data[key] and not re.fullmatch(r"[0-2]\d:[0-5]\d", data[key]):
                    raise ValueError(f"{key} doit être au format HH:MM")
                setattr(s, key, data[key])
        db.session.commit()
        return jsonify(ok=True)
    except (ValueError, TypeError) as e:
        db.session.rollback()
        return jsonify(error=str(e)), 400

@api.post("/evaluate")
def run_evaluation():
    return jsonify(evaluate())

@api.post("/settings")
def update_settings():
    data = request.get_json(silent=True) or {}
    cfg = Settings.query.first()
    try:
        if "preferred_temperature" in data:
            v=float(data["preferred_temperature"])
            if not 16 <= v <= 30: raise ValueError("Température cible : 16 à 30°C")
            cfg.preferred_temperature=v
        if "anticipation_minutes" in data:
            v=int(data["anticipation_minutes"])
            if not 5 <= v <= 180: raise ValueError("Anticipation : 5 à 180 minutes")
            cfg.anticipation_minutes=v
        if "ema_alpha" in data:
            v=float(data["ema_alpha"])
            if not 0.05 <= v <= 1: raise ValueError("Alpha doit être entre 0.05 et 1")
            cfg.ema_alpha=v
        if "automatic_mode" in data:
            cfg.automatic_mode=bool(data["automatic_mode"])
        db.session.commit()
        return jsonify(ok=True)
    except (ValueError, TypeError) as e:
        db.session.rollback()
        return jsonify(error=str(e)), 400

@api.get("/arrivals")
def list_arrivals():
    rows = Arrival.query.order_by(Arrival.id.desc()).limit(30).all()
    return jsonify([{"id": r.id, "arrival_time": r.arrival_time,
                     "created_at": r.created_at.isoformat()+"Z"} for r in rows])

@api.post("/arrivals")
def add_arrival():
    data=request.get_json(silent=True) or {}
    t=data.get("arrival_time","")
    import re
    if not isinstance(t,str) or not re.fullmatch(r"[0-2]\d:[0-5]\d",t):
        return jsonify(error="Heure invalide, format HH:MM"),400
    h,m=map(int,t.split(":"))
    if h>23: return jsonify(error="Heure invalide"),400
    db.session.add(Arrival(arrival_time=t))
    db.session.commit()
    return jsonify(ok=True, predicted_arrival=predicted_arrival(Settings.query.first().ema_alpha))

@api.get("/history")
def history():
    rows=DecisionLog.query.order_by(DecisionLog.id.desc()).limit(100).all()
    return jsonify([{
        "id":r.id,"created_at":r.created_at.isoformat()+"Z",
        "simulation_time":r.simulation_time,"action":r.action,
        "reason":r.reason,"rule":r.rule_name,"execution_status":r.execution_status
    } for r in rows])

@api.post("/manual")
def manual():
    data=request.get_json(silent=True) or {}
    action=data.get("action")
    if action not in ("ON","OFF"): return jsonify(error="Action doit être ON ou OFF"),400
    ac=ACState.query.first()
    ac.status=action
    db.session.commit()
    return jsonify(ok=True,status=ac.status)

@api.post("/reset")
def reset():
    from .models import DecisionLog, Arrival
    DecisionLog.query.delete()
    Arrival.query.delete()
    s=SensorState.query.first()
    s.indoor_temperature=30; s.outdoor_temperature=35
    s.presence=False; s.window_open=False
    s.simulation_time="17:00"; s.expected_arrival="18:00"
    ac=ACState.query.first(); ac.status="OFF"; ac.target_temperature=24
    db.session.commit()
    return jsonify(ok=True)

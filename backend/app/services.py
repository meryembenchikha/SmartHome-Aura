import json
from datetime import datetime
from . import db
from .models import Settings, SensorState, ACState, Arrival, DecisionLog

def initialize_defaults():
    if not Settings.query.first():
        db.session.add(Settings())
    if not SensorState.query.first():
        db.session.add(SensorState())
    if not ACState.query.first():
        db.session.add(ACState())
    db.session.commit()

def minutes_between(now, target):
    if not target:
        return None
    try:
        n = datetime.strptime(now, "%H:%M")
        t = datetime.strptime(target, "%H:%M")
        return (int((t-n).total_seconds() // 60)) % 1440
    except ValueError:
        return None

def predicted_arrival(alpha=0.3):
    rows = Arrival.query.order_by(Arrival.id.asc()).all()
    if not rows:
        return None
    values = []
    for row in rows:
        h, m = map(int, row.arrival_time.split(":"))
        values.append(h*60+m)
    estimate = float(values[0])
    for value in values[1:]:
        # Circular clock arithmetic: use shortest signed difference.
        delta = ((value - estimate + 720) % 1440) - 720
        estimate = (estimate + alpha*delta) % 1440
    mins = int(round(estimate)) % 1440
    return f"{mins//60:02d}:{mins%60:02d}"

def evaluate():
    sensor = SensorState.query.first()
    settings = Settings.query.first()
    ac = ACState.query.first()
    predicted = predicted_arrival(settings.ema_alpha)
    arrival = predicted or sensor.expected_arrival
    mins = minutes_between(sensor.simulation_time, arrival)
    hot = sensor.indoor_temperature > settings.preferred_temperature + settings.hot_threshold
    soon = mins is not None and mins <= settings.anticipation_minutes
    reasoning = {
        "is_hot": hot,
        "user_present": sensor.presence,
        "return_soon": (not sensor.presence and soon),
        "minutes_until_arrival": mins,
        "predicted_arrival": arrival,
        "window_open": sensor.window_open
    }

    if sensor.window_open:
        action, reason, rule = "OFF", "Fenêtre ouverte : priorité à la sécurité et à l'économie d'énergie.", "WINDOW_OPEN"
    elif sensor.presence and hot:
        action, reason, rule = "ON", "Utilisateur présent et température supérieure au seuil de confort.", "PRESENT_AND_HOT"
    elif not sensor.presence and soon and hot:
        action, reason, rule = "ON", f"Retour prévu à {arrival} et température élevée : pré-refroidissement.", "PRE_COOLING"
    elif not sensor.presence and not soon:
        action, reason, rule = "OFF", "Aucun retour prévu dans la fenêtre d'anticipation.", "NO_RETURN_SOON"
    elif sensor.indoor_temperature <= settings.preferred_temperature:
        action, reason, rule = "OFF", "Température de confort atteinte.", "COMFORT_REACHED"
    else:
        action, reason, rule = ac.status, "Maintien de l'état actuel : aucune condition de changement.", "MAINTAIN_STATE"

    if not settings.automatic_mode:
        action, reason, rule = ac.status, "Mode manuel actif : aucune commande automatique exécutée.", "MANUAL_MODE"

    ac.status = action
    ac.target_temperature = settings.preferred_temperature
    db.session.add(DecisionLog(
        simulation_time=sensor.simulation_time,
        context_json=json.dumps({
            "indoor_temperature": sensor.indoor_temperature,
            "outdoor_temperature": sensor.outdoor_temperature,
            "presence": sensor.presence,
            "window_open": sensor.window_open,
            "expected_arrival": arrival
        }),
        reasoning_json=json.dumps(reasoning),
        action=action, reason=reason, rule_name=rule,
        execution_status="SIMULATED"
    ))
    db.session.commit()
    return {"context": {
        "indoor_temperature": sensor.indoor_temperature,
        "outdoor_temperature": sensor.outdoor_temperature,
        "presence": sensor.presence,
        "window_open": sensor.window_open,
        "simulation_time": sensor.simulation_time,
        "expected_arrival": arrival
    }, "reasoning": reasoning,
        "decision": {"action": action, "reason": reason, "rule": rule},
        "actuator": {"status": ac.status, "target_temperature": ac.target_temperature}}

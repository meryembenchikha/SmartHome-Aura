import os, sys, tempfile
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app import create_app, db
from app.models import SensorState, Settings, ACState, Arrival
from app.services import evaluate, predicted_arrival

def setup_app():
    tmp=tempfile.NamedTemporaryFile(suffix=".db", delete=False); tmp.close()
    app=create_app()
    app.config.update(TESTING=True, SQLALCHEMY_DATABASE_URI="sqlite:///"+tmp.name)
    # Recreate app with test database for isolated tests.
    db.session.remove()
    return app

def test_core_scenarios():
    app=create_app()
    with app.app_context():
        s=SensorState.query.first(); cfg=Settings.query.first()
        s.presence=False; s.window_open=False; s.indoor_temperature=30
        s.simulation_time="17:00"; s.expected_arrival="18:00"
        cfg.automatic_mode=True; cfg.preferred_temperature=24; cfg.hot_threshold=2
        db.session.commit()
        assert evaluate()["decision"]["action"]=="ON"
        s.presence=True; db.session.commit()
        assert evaluate()["decision"]["action"]=="ON"
        s.presence=False; s.expected_arrival="20:00"; db.session.commit()
        assert evaluate()["decision"]["action"]=="OFF"
        s.expected_arrival="18:00"; s.window_open=True; db.session.commit()
        assert evaluate()["decision"]["action"]=="OFF"
        s.window_open=False; s.presence=True; s.indoor_temperature=24; db.session.commit()
        assert evaluate()["decision"]["action"]=="OFF"

def test_ema_prediction():
    app=create_app()
    with app.app_context():
        Arrival.query.delete()
        db.session.add_all([Arrival(arrival_time="18:00"),Arrival(arrival_time="19:00")])
        db.session.commit()
        assert predicted_arrival(0.3) == "18:18"

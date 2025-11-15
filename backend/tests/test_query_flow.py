from fastapi.testclient import TestClient
from backend.main import app
from backend.database import Base, engine
Base.metadata.create_all(bind=engine)
client = TestClient(app)

def test_root():
    r = client.get('/')
    assert r.status_code == 200

def test_query_no_query():
    r = client.get('/api/query?query=&user_id=guest')
    assert r.status_code == 400 or r.status_code == 422

def test_query_sample():
    r = client.get('/api/query?query=shipment&user_id=ee')
    assert r.status_code == 200
    j = r.json()
    assert 'context' in j and 'log_id' in j

import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index_route(client):
    rv = client.get('/')
    assert rv.status_code == 200
    assert b'Event Buddy AI' in rv.data

def test_data_route(client):
    rv = client.get('/api/data')
    assert rv.status_code == 200
    assert b'halls' in rv.data

def test_chat_route_hall(client):
    # Tests the fallback keyword logic since no GOOGLE_API_KEY is set in the test env
    rv = client.post('/api/chat', json={'query': 'Where is Hall A?'})
    assert rv.status_code == 200
    assert b'Hall A is for' in rv.data

def test_chat_route_food(client):
    rv = client.post('/api/chat', json={'query': 'Where can I get food?'})
    assert rv.status_code == 200
    assert b'Food Court East' in rv.data

def test_chat_route_recommendation(client):
    rv = client.post('/api/chat', json={'query': 'Recommend an AI session'})
    assert rv.status_code == 200
    assert b'For AI, I recommend' in rv.data

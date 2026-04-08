from app import app

def test_home_page():
    client = app.test_client()
    response = client.get('/')
    assert response.status_code == 200

def test_add_task():
    client = app.test_client()
    response = client.post('/add', data={'title': 'Test Task'})
    assert response.status_code in [200, 302]
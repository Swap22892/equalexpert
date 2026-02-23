import app

def test_get_gists_for_octocat():
    client = app.app.test_client()
    response = client.get('/octocat')

    assert response.status_code == 200
    assert isinstance(response.json, list)

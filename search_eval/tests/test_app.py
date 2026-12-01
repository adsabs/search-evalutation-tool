"""The service starts, reports its health and answers on /api."""


def test_ready_and_alive_report_the_database(client):
    # The Kubernetes readiness and liveness probes call these (adsmutils).
    for path in ("/ready", "/alive"):
        resp = client.get(path)
        assert resp.status_code == 200
        assert resp.get_json() == {path.strip("/"): True}


def test_ready_fails_when_the_database_is_unreachable(tmp_path):
    from search_eval.app import create_app

    app = create_app(
        SQLALCHEMY_DATABASE_URI=f"sqlite:///{tmp_path / 'missing' / 'no.db'}",
        LOG_STDOUT=False,
    )
    resp = app.test_client().get("/ready")
    assert resp.status_code == 503
    assert resp.get_json() == {"ready": False}


def test_config_names_the_service(client):
    resp = client.get("/api/config")
    assert resp.status_code == 200
    body = resp.get_json()
    assert body["service"] == "search-eval"
    assert body["version"]


def test_unknown_paths_answer_in_json(client):
    for path in ("/api/nope", "/nope"):
        resp = client.get(path)
        assert resp.status_code == 404
        assert resp.get_json() == {"error": "No such endpoint."}

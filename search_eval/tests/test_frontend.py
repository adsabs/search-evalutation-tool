"""Flask serves the built frontend, under the ingress prefix or at the root."""

import pytest

from search_eval.app import create_app


@pytest.fixture
def dist(tmp_path):
    (tmp_path / "assets").mkdir()
    (tmp_path / "index.html").write_text("<div id=root></div>")
    (tmp_path / "assets" / "app.js").write_text("console.log(1)")
    return tmp_path


def _get(client, path):
    """Status and body, closing the response: file responses stream from disk."""
    with client.get(path) as resp:
        return resp.status_code, resp.data


def _client(tmp_path, **config):
    app = create_app(
        SQLALCHEMY_DATABASE_URI=f"sqlite:///{tmp_path / 'test.db'}", LOG_STDOUT=False, **config
    )
    return app.test_client()


def test_client_side_routes_get_the_page(tmp_path, dist):
    client = _client(tmp_path, FRONTEND_DIST=str(dist))
    for path in ("/", "/sessions/1"):
        assert _get(client, path) == (200, b"<div id=root></div>")
    assert _get(client, "/assets/app.js") == (200, b"console.log(1)")


def test_unknown_api_paths_never_get_the_page(tmp_path, dist):
    client = _client(tmp_path, FRONTEND_DIST=str(dist))
    resp = client.get("/api/nope")
    assert resp.status_code == 404
    assert resp.get_json() == {"error": "No such endpoint."}


def test_an_unbuilt_frontend_says_how_to_build_it(tmp_path):
    client = _client(tmp_path, FRONTEND_DIST=str(tmp_path / "missing"))
    resp = client.get("/")
    assert resp.status_code == 503
    assert b"npm run build" in resp.data


def test_the_prefix_works_and_probes_still_answer_at_the_root(tmp_path, dist):
    client = _client(tmp_path, FRONTEND_DIST=str(dist), URL_PREFIX="/search-eval")
    assert client.get("/search-eval/api/config").get_json()["service"] == "search-eval"
    assert _get(client, "/search-eval/assets/app.js") == (200, b"console.log(1)")
    assert _get(client, "/search-eval/sessions/1") == (200, b"<div id=root></div>")
    assert client.get("/search-eval/ready").status_code == 200
    assert client.get("/ready").status_code == 200
    # A path that only starts with the same letters is not under the prefix, so
    # it is a client-side route and gets the page, not the API.
    assert _get(client, "/search-evaluation/api/config") == (200, b"<div id=root></div>")

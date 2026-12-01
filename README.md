# search-evalutation-tool

Tool to evaluate any changes made to search results and compare, rate, rank result sets.

Run one query in two configurations, rate the records they return, and see how each
ranking measures up. Design: the RFC *Design and Plan for new Search Evaluation Tool*
(Jira PT-23).

## Status

This is the service skeleton: a Flask app on
[adsmutils](https://github.com/adsabs/ADSMicroserviceUtils), laid out after
adsabs/template-microservices and ADSScanExplorerService, with Postgres, Alembic, tests
and CI, and a React frontend on SciX's own Chakra UI theme that Flask serves from the same
process. It answers health checks and `GET /api/config`, and the start page shows that it
reached the service. The evaluation features arrive in follow-up pull requests.

## Running it locally

Needs Python 3.12, Node 22 and Postgres.

```bash
docker compose up -d db            # or any Postgres you already run
python3.12 -m venv .venv && source .venv/bin/activate
pip install -e '.[dev]'
pre-commit install
export SQLALCHEMY_DATABASE_URI=postgresql+psycopg2://search_eval:search_eval@localhost:5432/search_eval
alembic upgrade head
python wsgi.py                     # the API, on http://localhost:8181

cd frontend && npm ci
npm run dev                        # the page, on http://localhost:5173 (proxies /api to 8181)
```

`npm run build` writes the frontend into `search_eval/frontend_dist/`, after which Flask
serves the page and the API together on port 8181, as the deployed image does.

Configuration comes from `config.py`, and any key can be overridden by an environment
variable of the same name. Secrets belong in the environment only; `local_config.py` and
`.env` files are git-ignored.

## Tests

```bash
pytest                                               # SQLite, no setup
TEST_DATABASE_URI=postgresql+psycopg2://... pytest   # against Postgres, as CI does
cd frontend && npm test                              # the page
```

CI also applies the migrations to an empty Postgres and runs `alembic check`, so a model
change without a migration fails the build.

## Deployment

The image is built in [BeeHive](https://github.com/adsabs/BeeHive) from
`base-microimage`, which runs `gunicorn3.12 wsgi:application` on port 80 and applies
Alembic migrations on start. Kubernetes probes `/ready` and `/alive`, which adsmutils
provides and which fail when the database is unreachable.

The image builds the frontend in a Node stage. Behind the SciX ingress the service lives
under a path, so the image builds with `BASE_PATH=/search-eval/` and the deployment sets
`URL_PREFIX=/search-eval`; both must match. The probes still call `/ready` and `/alive`
without the prefix.

`alembic/versions/0000_baseline.py` is empty on purpose: base-microimage refuses to start
when there is no revision to migrate to.

## Layout

```
config.py                 defaults; overridden by environment variables
wsgi.py                   gunicorn entry point (wsgi:application)
alembic/                  migrations
search_eval/
  app.py                  ADSFlask app factory; serves the built frontend
  api.py                  JSON API under /api
  models.py               SQLAlchemy metadata
  tests/
frontend/
  src/scix/               SciX's theme and logo, copied from nectar
  src/components/         nav bar
  src/pages/              start page
```

adsmutils pins SQLAlchemy below 2.0. Write queries in the 2.0 style so moving to
SQLAlchemy 2.x stays a version bump.

import os

from adsmutils import ADSFlask
from flask import send_from_directory

from .api import bp as api_bp

# config.py lives at the repository root, as in other ADS services. Passing it
# explicitly keeps discovery independent of where the app is imported from.
PROJ_HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# The React frontend is built into this folder (frontend/vite.config.ts), so one
# process serves both the API and the page.
FRONTEND_DIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontend_dist")


class StripPrefix:
    """Serve the app under URL_PREFIX as well as at the root.

    The ingress forwards /search-eval/... unchanged, while the Kubernetes probes
    call /ready directly, so both forms have to work.
    """

    def __init__(self, wsgi_app, prefix):
        self.wsgi_app = wsgi_app
        self.prefix = prefix.rstrip("/")

    def __call__(self, environ, start_response):
        path = environ.get("PATH_INFO", "")
        if self.prefix and (path == self.prefix or path.startswith(self.prefix + "/")):
            environ["SCRIPT_NAME"] = environ.get("SCRIPT_NAME", "") + self.prefix
            environ["PATH_INFO"] = path[len(self.prefix) :] or "/"
        return self.wsgi_app(environ, start_response)


def create_app(**config):
    """Build the application.

    `config` overrides config.py and the environment, for tests. ADSFlask adds
    /ready and /alive, which the Kubernetes probes call.
    """
    app = ADSFlask(
        __name__,
        proj_home=PROJ_HOME,
        local_config=config or None,
        static_folder=None,
    )
    app.url_map.strict_slashes = False
    app.register_blueprint(api_bp)
    app.wsgi_app = StripPrefix(app.wsgi_app, app.config.get("URL_PREFIX", ""))

    @app.errorhandler(404)
    def _not_found(_exc):
        return {"error": "No such endpoint."}, 404

    @app.get("/", defaults={"path": ""})
    @app.get("/<path:path>")
    def frontend(path):
        """Serve the built frontend; any unknown path is a client-side route."""
        if path == "api" or path.startswith("api/"):
            return {"error": "No such endpoint."}, 404
        dist = app.config.get("FRONTEND_DIST", FRONTEND_DIST)
        if path and os.path.isfile(os.path.join(dist, path)):
            return send_from_directory(dist, path)
        if not os.path.isfile(os.path.join(dist, "index.html")):
            return (
                "The frontend isn't built. Run `npm run build` in frontend/, or use "
                "`npm run dev` there and open http://localhost:5173.",
                503,
            )
        return send_from_directory(dist, "index.html")

    return app

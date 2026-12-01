import os

from adsmutils import ADSFlask

from .api import bp as api_bp

# config.py lives at the repository root, as in other ADS services. Passing it
# explicitly keeps discovery independent of where the app is imported from.
PROJ_HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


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

    @app.errorhandler(404)
    def _not_found(_exc):
        return {"error": "No such endpoint."}, 404

    return app

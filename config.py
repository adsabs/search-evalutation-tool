# Defaults for the search evaluation service.
#
# ADSFlask reads this file, then local_config.py, then overrides any key that is
# also set as an environment variable (plain, or prefixed with the app name).
# Secrets therefore stay out of the tree: set SQLALCHEMY_DATABASE_URI (and, later,
# API tokens) in the environment, never here.

LOG_STDOUT = True
LOGGING_LEVEL = "INFO"
ENV = "production"

SQLALCHEMY_DATABASE_URI = (
    "postgresql+psycopg2://search_eval:search_eval@localhost:5432/search_eval"
)
SQLALCHEMY_TRACK_MODIFICATIONS = False

# The path the service is served under behind the ingress, e.g. "/search-eval".
# Requests arrive with it; /ready and /alive also answer without it. The
# frontend must be built with the same BASE_PATH.
URL_PREFIX = ""

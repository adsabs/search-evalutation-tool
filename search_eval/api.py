"""JSON API under /api.

Errors come back as {"error": message}, with a message written for the person
using the page, never a stack trace.
"""

from importlib.metadata import PackageNotFoundError, version

from flask import Blueprint, jsonify

bp = Blueprint("api", __name__, url_prefix="/api")


def _version():
    try:
        return version("search_eval")
    except PackageNotFoundError:  # running from a checkout without `pip install`
        return "unknown"


@bp.get("/config")
def get_config():
    """What the frontend needs before it draws anything."""
    return jsonify({"service": "search-eval", "version": _version()})

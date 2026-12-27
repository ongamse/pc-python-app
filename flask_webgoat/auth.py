from urllib.parse import urlparse

from flask import Blueprint, request, jsonify, session, redirect
from . import query_db

bp = Blueprint("auth", __name__)


def _safe_redirect_target(url):
    """Return a same-site relative path for url, or None if it is not safe."""
    if any(c in url for c in ("\\", "\r", "\n", "\t")):
        return None
    parsed = urlparse(url)
    # Absolute URL pointing at this very host: reduce it to its path.
    if parsed.scheme in ("http", "https") and parsed.netloc == request.host:
        path = parsed.path or "/"
        if parsed.query:
            path += "?" + parsed.query
        url = path
        parsed = urlparse(url)
    if parsed.scheme or parsed.netloc:
        return None
    # Must be an absolute path on this site and not protocol-relative ("//host").
    if not url.startswith("/") or url.startswith("//"):
        return None
    return url


@bp.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")
    if username is None or password is None:
        return (
            jsonify({"error": "username and password parameter have to be provided"}),
            400,
        )

    query = "SELECT id, username, access_level FROM user WHERE username = ? AND password = ?"
    result = query_db(query, (username, password), True)
    if result is None:
        return jsonify({"bad_login": True}), 400
    session["user_info"] = (result[0], result[1], result[2])
    return jsonify({"success": True})


@bp.route("/login_and_redirect")
def login_and_redirect():
    username = request.args.get("username")
    password = request.args.get("password")
    url = request.args.get("url")
    if username is None or password is None or url is None:
        return (
            jsonify(
                {"error": "username, password, and url parameters have to be provided"}
            ),
            400,
        )

    query = "SELECT id, username, access_level FROM user WHERE username = ? AND password = ?"
    result = query_db(query, (username, password), True)
    if result is None:
        safe_url = _safe_redirect_target(url)
        if safe_url is None:
            return jsonify({"error": "url parameter must be a same-site URL"}), 400
        return redirect(safe_url)
    session["user_info"] = (result[0], result[1], result[2])
    return jsonify({"success": True})

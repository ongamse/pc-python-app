from urllib.parse import urlparse

from flask import Blueprint, request, jsonify, session, redirect
from . import query_db

bp = Blueprint("auth", __name__)

_DEFAULT_REDIRECT = "/status"


def _safe_local_url(url):
    """Return url only if it is a local absolute path, else a safe default."""
    if not url or not url.startswith("/") or url.startswith("//"):
        return _DEFAULT_REDIRECT
    if "\\" in url or any(ord(c) < 0x20 or ord(c) == 0x7F for c in url):
        return _DEFAULT_REDIRECT
    parsed = urlparse(url)
    if parsed.scheme or parsed.netloc:
        return _DEFAULT_REDIRECT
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
        return redirect(_safe_local_url(url))
    session["user_info"] = (result[0], result[1], result[2])
    return jsonify({"success": True})

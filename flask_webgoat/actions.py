import base64
import json
from pathlib import Path
import re
import subprocess

from flask import Blueprint, request, jsonify, session

bp = Blueprint("actions", __name__)

PROCESS_NAME_PATTERN = re.compile(r"[A-Za-z0-9._-]{1,64}")


@bp.route("/message", methods=["POST"])
def log_entry():
    user_info = session.get("user_info", None)
    if user_info is None:
        return jsonify({"error": "no user_info found in session"})
    access_level = user_info[2]
    if access_level > 2:
        return jsonify({"error": "access level < 2 is required for this action"})
    filename_param = request.form.get("filename")
    if filename_param is None:
        return jsonify({"error": "filename parameter is required"})
    text_param = request.form.get("text")
    if text_param is None:
        return jsonify({"error": "text parameter is required"})

    user_id = user_info[0]
    user_dir = "data/" + str(user_id)
    user_dir_path = Path(user_dir)
    if not user_dir_path.exists():
        user_dir_path.mkdir()

    filename = filename_param + ".txt"
    base_path = user_dir_path.resolve()
    path = (base_path / filename).resolve()
    try:
        path.relative_to(base_path)
    except ValueError:
        return jsonify({"error": "invalid filename"})
    if path.parent != base_path:
        return jsonify({"error": "invalid filename"})
    with path.open("w", encoding="utf-8") as open_file:
        # vulnerability: Directory Traversal
        open_file.write(text_param)
    return jsonify({"success": True})


@bp.route("/grep_processes")
def grep_processes():
    name = request.args.get("name")
    if name is None or not PROCESS_NAME_PATTERN.fullmatch(name):
        return jsonify({"error": "invalid name parameter"})
    # No shell: run ps with a fixed argv and filter/extract in Python.
    res = subprocess.run(
        ["ps", "aux"],
        shell=False,
        capture_output=True,
        check=False,
    )
    if res.stdout is None:
        return jsonify({"error": "no stdout returned"})
    out = res.stdout.decode("utf-8")
    names = []
    for line in out.splitlines():
        if name in line:
            fields = line.split()
            names.append(fields[10] if len(fields) > 10 else "")
    names.append("")
    return jsonify({"success": True, "names": names})


@bp.route("/deserialized_descr", methods=["POST"])
def deserialized_descr():
    # The payload is base64url-encoded JSON (never pickle).
    encoded = request.form.get("pickled")
    if encoded is None:
        return jsonify({"error": "pickled parameter is required"}), 400
    try:
        data = base64.urlsafe_b64decode(encoded.encode("ascii"))
        deserialized = json.loads(data.decode("utf-8"))
    except (ValueError, UnicodeError):
        return jsonify({"error": "invalid payload"}), 400
    return jsonify({"success": True, "description": str(deserialized)})

import json
import base64
from pathlib import Path
import subprocess

from flask import Blueprint, request, jsonify, session

bp = Blueprint("actions", __name__)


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
    base_dir = user_dir_path.resolve()
    try:
        path = (base_dir / filename).resolve()
        path.relative_to(base_dir)
    except (ValueError, OSError):
        return jsonify({"error": "invalid filename"})
    with path.open("w", encoding="utf-8") as open_file:
        # vulnerability: Directory Traversal
        open_file.write(text_param)
    return jsonify({"success": True})


@bp.route("/grep_processes")
def grep_processes():
    name = request.args.get("name")
    if name is None:
        return jsonify({"error": "name parameter is required"})
    # No shell: run ps with a fixed argv and filter its output in-process.
    res = subprocess.run(
        ["ps", "aux"],
        shell=False,
        capture_output=True,
    )
    if res.stdout is None:
        return jsonify({"error": "no stdout returned"})
    lines = res.stdout.decode("utf-8", errors="replace").split("\n")
    command_column = 10  # equivalent of awk's $11
    out = ""
    for line in lines:
        if not line or name not in line:
            continue
        fields = line.split()
        out += (fields[command_column] if len(fields) > command_column else "") + "\n"
    names = out.split("\n")
    return jsonify({"success": True, "names": names})


@bp.route("/deserialized_descr", methods=["POST"])
def deserialized_descr():
    # The payload is a urlsafe-base64 encoded JSON document. JSON parsing only
    # yields plain data types, so it cannot execute code like pickle could.
    encoded = request.form.get("pickled")
    if encoded is None:
        return jsonify({"error": "pickled parameter is required"}), 400
    try:
        data = base64.urlsafe_b64decode(encoded)
        deserialized = json.loads(data.decode("utf-8"))
    except (ValueError, TypeError):
        # binascii.Error and UnicodeDecodeError / JSONDecodeError are ValueErrors
        return jsonify({"error": "invalid payload: expected base64-encoded JSON"}), 400
    return jsonify({"success": True, "description": str(deserialized)})

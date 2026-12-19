import os

from flask import request
from flask_webgoat import create_app

app = create_app()

ALLOWED_ORIGINS = frozenset(
    o.strip()
    for o in os.environ.get('CORS_ALLOWED_ORIGINS', '').split(',')
    if o.strip() and o.strip() != '*'
)

@app.after_request
def add_csp_headers(response):
    # CORS: same-origin by default; only explicitly allowlisted origins
    # (comma-separated CORS_ALLOWED_ORIGINS env var) get CORS headers.
    origin = request.headers.get('Origin')
    if origin and origin in ALLOWED_ORIGINS:
        response.headers['Access-Control-Allow-Origin'] = origin
    response.headers.add('Vary', 'Origin')
    # Scripts only from same origin; no inline scripts / event handlers.
    response.headers['Content-Security-Policy'] = "script-src 'self'"
    return response

if __name__ == '__main__':
    app.run()

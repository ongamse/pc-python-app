import os

from flask import request
from flask_webgoat import create_app

app = create_app()

# Comma-separated list of trusted origins, e.g. "https://app.example.com".
ALLOWED_ORIGINS = frozenset(
    o.strip() for o in os.environ.get('CORS_ALLOWED_ORIGINS', '').split(',') if o.strip()
)

@app.after_request
def add_csp_headers(response):
    # Only reflect an explicitly allowlisted origin; default is same-origin (no CORS header).
    origin = request.headers.get('Origin')
    if origin and origin in ALLOWED_ORIGINS:
        response.headers['Access-Control-Allow-Origin'] = origin
    response.headers.add('Vary', 'Origin')
    # Scripts only from same origin; no inline scripts or handlers (none exist in templates).
    response.headers['Content-Security-Policy'] = "script-src 'self'"
    return response

if __name__ == '__main__':
    app.run()

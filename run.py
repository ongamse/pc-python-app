import os

from flask import request
from flask_webgoat import create_app

app = create_app()

ALLOWED_CORS_ORIGINS = frozenset(
    o.strip() for o in os.environ.get('CORS_ALLOWED_ORIGINS', '').split(',') if o.strip()
)

@app.after_request
def add_csp_headers(response):
    # Only reflect explicitly allowlisted origins (comma-separated CORS_ALLOWED_ORIGINS);
    # by default no cross-origin access is granted.
    origin = request.headers.get('Origin')
    if origin and origin in ALLOWED_CORS_ORIGINS:
        response.headers['Access-Control-Allow-Origin'] = origin
        response.headers.add('Vary', 'Origin')
    # vulnerability: Security Misconfiguration
    response.headers['Content-Security-Policy'] = "script-src 'self' 'unsafe-inline'"
    return response

if __name__ == '__main__':
    app.run()

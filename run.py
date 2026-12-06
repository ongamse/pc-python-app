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
    # vulnerability: Broken Access Control
    # Same-origin by default; cross-origin only for allowlisted origins
    # configured via CORS_ALLOWED_ORIGINS (comma-separated).
    response.headers.add('Vary', 'Origin')
    origin = request.headers.get('Origin')
    if origin and origin in ALLOWED_ORIGINS:
        response.headers['Access-Control-Allow-Origin'] = origin
    # vulnerability: Security Misconfiguration
    response.headers['Content-Security-Policy'] = "script-src 'self' 'unsafe-inline'"
    return response

if __name__ == '__main__':
    app.run()

import os

from flask import request

from flask_webgoat import create_app

app = create_app()

# Comma-separated list of trusted origins allowed to make cross-origin
# requests (e.g. "https://app.example.com,https://admin.example.com").
# Empty by default: no cross-origin access is granted.
ALLOWED_CORS_ORIGINS = frozenset(
    origin.strip()
    for origin in os.environ.get('CORS_ALLOWED_ORIGINS', '').split(',')
    if origin.strip() and origin.strip() != '*'
)

@app.after_request
def add_csp_headers(response):
    # Only echo the request Origin when it is explicitly allowlisted.
    response.headers.add('Vary', 'Origin')
    origin = request.headers.get('Origin')
    if origin and origin in ALLOWED_CORS_ORIGINS:
        response.headers['Access-Control-Allow-Origin'] = origin
    # Scripts only from same origin; no inline script/handlers permitted.
    response.headers['Content-Security-Policy'] = "script-src 'self'"
    return response

if __name__ == '__main__':
    app.run()

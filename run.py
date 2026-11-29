import os

from flask import request
from flask_webgoat import create_app

app = create_app()

# Comma-separated list of exact origins allowed for cross-origin requests.
# Empty by default: only same-origin requests are permitted.
ALLOWED_ORIGINS = frozenset(
    origin.strip()
    for origin in os.environ.get("CORS_ALLOWED_ORIGINS", "").split(",")
    if origin.strip() and origin.strip() != "*"
)

@app.after_request
def add_csp_headers(response):
    origin = request.headers.get('Origin')
    response.headers.add('Vary', 'Origin')
    if origin and origin in ALLOWED_ORIGINS:
        response.headers['Access-Control-Allow-Origin'] = origin
    response.headers['Content-Security-Policy'] = (
        "default-src 'self'; script-src 'self'; object-src 'none'; "
        "base-uri 'self'; frame-ancestors 'none'"
    )
    return response

if __name__ == '__main__':
    app.run()

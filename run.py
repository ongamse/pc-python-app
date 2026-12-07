import os

from flask import request
from flask_webgoat import create_app

app = create_app()

# Comma-separated list of exact origins allowed for cross-origin requests.
# Empty (default) means no cross-origin access.
ALLOWED_CORS_ORIGINS = frozenset(
    o.strip() for o in os.environ.get('CORS_ALLOWED_ORIGINS', '').split(',')
    if o.strip() and o.strip() != '*'
)

@app.after_request
def add_csp_headers(response):
    # Same-origin by default; only explicitly allowlisted origins get CORS access.
    origin = request.headers.get('Origin')
    if origin and origin in ALLOWED_CORS_ORIGINS:
        response.headers['Access-Control-Allow-Origin'] = origin
        response.headers.add('Vary', 'Origin')
    # No inline scripts: templates contain none, so only same-origin scripts are allowed.
    response.headers['Content-Security-Policy'] = "script-src 'self'; object-src 'none'"
    return response

if __name__ == '__main__':
    app.run()

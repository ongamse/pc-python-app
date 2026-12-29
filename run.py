import os

from flask import request

from flask_webgoat import create_app

app = create_app()

ALLOWED_ORIGINS = {
    o.strip()
    for o in os.environ.get('CORS_ALLOWED_ORIGINS', '').split(',')
    if o.strip() and o.strip() != '*'
}

@app.after_request
def add_csp_headers(response):
    # CORS: only echo back origins explicitly allowlisted via CORS_ALLOWED_ORIGINS
    # (comma-separated). With no allowlist, no CORS header is sent (same-origin only).
    origin = request.headers.get('Origin')
    if origin and origin in ALLOWED_ORIGINS:
        response.headers['Access-Control-Allow-Origin'] = origin
        response.headers.add('Vary', 'Origin')
    # No inline scripts: templates contain none, so 'unsafe-inline' is not needed.
    response.headers['Content-Security-Policy'] = "script-src 'self'; object-src 'none'"
    return response

if __name__ == '__main__':
    app.run()

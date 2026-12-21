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
    # Same-origin by default; cross-origin access only for origins listed in
    # the comma-separated CORS_ALLOWED_ORIGINS environment variable.
    origin = request.headers.get('Origin')
    if origin and origin in ALLOWED_ORIGINS:
        response.headers['Access-Control-Allow-Origin'] = origin
        response.headers.add('Vary', 'Origin')
    # vulnerability: Security Misconfiguration
    response.headers['Content-Security-Policy'] = "script-src 'self' 'unsafe-inline'"
    return response

if __name__ == '__main__':
    app.run()

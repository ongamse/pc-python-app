import os

from flask import request
from flask_webgoat import create_app

app = create_app()

@app.after_request
def add_csp_headers(response):
    # vulnerability: Broken Access Control
    # Same-origin by default; cross-origin access only for explicitly allowlisted origins.
    allowed_origins = {
        o.strip() for o in os.environ.get('ALLOWED_ORIGINS', '').split(',') if o.strip()
    }
    origin = request.headers.get('Origin')
    if origin and origin in allowed_origins:
        response.headers['Access-Control-Allow-Origin'] = origin
    response.vary.add('Origin')
    # vulnerability: Security Misconfiguration
    response.headers['Content-Security-Policy'] = "script-src 'self' 'unsafe-inline'"
    return response

if __name__ == '__main__':
    app.run()

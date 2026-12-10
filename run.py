import os

from flask import request

from flask_webgoat import create_app

app = create_app()

@app.after_request
def add_csp_headers(response):
    # CORS: same-origin only by default; echo Origin only if explicitly allowlisted
    allowed_origins = {
        o.strip()
        for o in os.environ.get('CORS_ALLOWED_ORIGINS', '').split(',')
        if o.strip() and o.strip() != '*'
    }
    origin = request.headers.get('Origin')
    if origin and origin in allowed_origins:
        response.headers['Access-Control-Allow-Origin'] = origin
        response.vary.add('Origin')
    # Scripts only from same origin; no inline scripts or handlers
    response.headers['Content-Security-Policy'] = "script-src 'self'"
    return response

if __name__ == '__main__':
    app.run()

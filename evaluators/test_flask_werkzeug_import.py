"""Werkzeug #2789 public Flask import failure, then local WSGI request."""
def test_flask_import_and_request():
    from flask import Flask
    app = Flask(__name__)

    @app.route("/")
    def index():
        return {"ok": True}

    result = app.test_client().get("/")
    assert result.status_code == 200
    assert result.json == {"ok": True}

def test_werkzeug_control():
    from werkzeug.wrappers import Response
    assert Response("ok").get_data(as_text=True) == "ok"

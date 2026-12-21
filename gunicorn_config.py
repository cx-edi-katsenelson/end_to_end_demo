"""Gunicorn configuration."""
from gunicorn.app import pasterapp

bind = "0.0.0.0:8000"
workers = 2
accesslog = "-"
errorlog = "-"


def gunicorn_paste(config_uri="config:paste.ini", name=None, defaults=None):
    """Load a WSGI app through gunicorn's paste integration (gunicorn.app.pasterapp).

    NOTE: gunicorn 21.2.0 does not ship a function literally named
    ``gunicorn_paste``; this wrapper uses its paste API (``pasterapp.get_wsgi_app``).
    """
    return pasterapp.get_wsgi_app(config_uri, name=name, defaults=defaults)


def on_starting(server):
    server.log.info("Starting demo service (paste helper: %s)", gunicorn_paste.__name__)

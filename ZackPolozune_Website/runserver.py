"""
This script runs the ZackPolozune_Website application using a development server.
"""

from os import environ
from ZackPolozune_Website import app

if __name__ == '__main__':
    HOST = environ.get('SERVER_HOST', 'localhost')
    try:
        PORT = int(environ.get('SERVER_PORT', '12345'))
    except ValueError:
        PORT = 12345
    app.run(HOST, PORT)

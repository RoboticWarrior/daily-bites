from flask import Flask, render_template
from os import environ
from functions import *

app = Flask(__name__)


@app.route('/')
def index_route():
    return render_template('index.html', vod=vod())


@app.get('/vod')
def vod_route():
    return vod()


if __name__ == '__main__':
    prod = environ.get('prod', 'false')

    if prod == 'true':
        app.run()

    else:
        print('debug')
        app.run(debug=True)
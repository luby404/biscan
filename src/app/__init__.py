import os
import uuid
from flask import Flask, render_template


from .routes.api import api
from .routes import config_app


app = Flask(__name__)
app.secret_key = uuid.uuid4()
config_app(app)

app.register_blueprint(api)

@app.get("/")
def index():
    return render_template("doc.html")
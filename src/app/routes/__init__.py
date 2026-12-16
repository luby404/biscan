from flask import Flask, render_template
from PIL import Image

from .routes.api import api


# Recusa imagens gigantes em vez de as tentar abrir.
Image.MAX_IMAGE_PIXELS = 40_000_000

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

app.register_blueprint(api)


@app.errorhandler(413)
def ficheiro_grande(_erro):
    return {"msg": "A imagem pode ter no máximo 10 MB.", "status": False, "data": {}}, 413


@app.after_request
def cabecalhos(resposta):
    resposta.headers["Cache-Control"] = "no-store"
    resposta.headers["X-Content-Type-Options"] = "nosniff"
    return resposta


@app.get("/")
def index():
    return render_template("doc.html")

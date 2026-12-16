from flask import Blueprint, current_app, request
from flask_cors import CORS

try:
    from src.core.services import format_data_user_service
    from src.core.schema import Response
except ModuleNotFoundError:
    from core.services import format_data_user_service
    from core.schema import Response


api = Blueprint("api", __name__, url_prefix="/api/v1")
CORS(api, origins="*", methods=["POST", "OPTIONS"])


def erro(msg: str, codigo: int):
    return Response(msg=msg, status=False, data={}).model_dump(), codigo


@api.post("/")
def extract_data():
    file = request.files.get("image")

    if file is None or not file.filename:
        return erro("Envia a foto do BI no parâmetro 'image'.", 400)

    try:
        resposta = format_data_user_service(file.stream)
    except Exception as falha:
        # Só o tipo: a mensagem pode conter dados pessoais.
        current_app.logger.error("Falha ao ler o BI: %s", type(falha).__name__)
        return erro("Houve um erro ao ler o ficheiro.", 500)

    return resposta.model_dump(), 200 if resposta.status else 422

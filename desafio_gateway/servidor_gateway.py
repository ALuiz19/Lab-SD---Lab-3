from pathlib import Path
import sys

from flask import Flask, jsonify, request
import grpc

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from t4_grpc import calculadora_pb2
from t4_grpc import calculadora_pb2_grpc


app = Flask(__name__)

GRPC_HOST = "localhost"
GRPC_PORT = 50051


def _mapear_erro_grpc_para_http(erro: grpc.RpcError) -> tuple[int, str]:
    codigo = erro.code()
    if codigo == grpc.StatusCode.INVALID_ARGUMENT:
        return 400, erro.details() or "Argumento invalido"
    if codigo == grpc.StatusCode.NOT_FOUND:
        return 404, erro.details() or "Recurso nao encontrado"
    if codigo == grpc.StatusCode.UNAVAILABLE:
        return 503, "Servico gRPC indisponivel"
    return 502, erro.details() or "Falha na chamada ao servico interno"


@app.post("/calcular")
def calcular_via_gateway():
    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "Corpo JSON obrigatorio"}), 400

    obrigatorios = ["operacao", "a", "b"]
    faltantes = [campo for campo in obrigatorios if campo not in dados]
    if faltantes:
        return jsonify({"erro": f"Campos obrigatorios ausentes: {', '.join(faltantes)}"}), 400

    try:
        operacao = str(dados["operacao"])
        a = float(dados["a"])
        b = float(dados["b"])
    except (TypeError, ValueError):
        return jsonify({"erro": "Campos 'a' e 'b' devem ser numericos"}), 400

    try:
        with grpc.insecure_channel(f"{GRPC_HOST}:{GRPC_PORT}") as canal:
            stub = calculadora_pb2_grpc.CalculadoraStub(canal)
            req = calculadora_pb2.RequisicaoCalculo(operacao=operacao, a=a, b=b)
            resp = stub.Calcular(req)
            return (
                jsonify(
                    {
                        "resultado": resp.resultado,
                        "descricao": resp.descricao,
                    }
                ),
                200,
            )
    except grpc.RpcError as erro:
        status_http, mensagem = _mapear_erro_grpc_para_http(erro)
        return jsonify({"erro": mensagem, "grpc_status": str(erro.code())}), status_http


if __name__ == "__main__":
    print("Gateway REST rodando em http://localhost:5060 | POST /calcular")
    app.run(host="localhost", port=5060, debug=False)

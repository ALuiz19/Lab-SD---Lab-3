import json

import requests


BASE = "http://localhost:5060"


def exibir(rotulo: str, resposta: requests.Response):
    print(f"\n{rotulo}")
    print(f"Status: {resposta.status_code}")
    try:
        print(json.dumps(resposta.json(), ensure_ascii=False, indent=2))
    except Exception:
        print(resposta.text)


def main():
    exibir(
        "POST /calcular (sucesso)",
        requests.post(
            f"{BASE}/calcular",
            json={"operacao": "soma", "a": 7, "b": 3},
            timeout=5,
        ),
    )

    exibir(
        "POST /calcular (operacao invalida => 400)",
        requests.post(
            f"{BASE}/calcular",
            json={"operacao": "raiz_quadrada", "a": 9, "b": 0},
            timeout=5,
        ),
    )

    exibir(
        "POST /calcular (payload invalido => 400)",
        requests.post(f"{BASE}/calcular", json={"operacao": "soma"}, timeout=5),
    )


if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("Gateway nao disponivel. Execute primeiro: python desafio_gateway/servidor_gateway.py")

import json
from dataclasses import dataclass


@dataclass
class RequisicaoCalculo:
    operacao: str = ""
    a: float = 0.0
    b: float = 0.0

    def SerializeToString(self) -> bytes:
        return json.dumps(
            {"operacao": self.operacao, "a": self.a, "b": self.b}
        ).encode("utf-8")

    @staticmethod
    def FromString(data: bytes) -> "RequisicaoCalculo":
        obj = json.loads(data.decode("utf-8"))
        return RequisicaoCalculo(
            operacao=str(obj.get("operacao", "")),
            a=float(obj.get("a", 0.0)),
            b=float(obj.get("b", 0.0)),
        )


@dataclass
class RespostaCalculo:
    resultado: float = 0.0
    descricao: str = ""

    def SerializeToString(self) -> bytes:
        return json.dumps(
            {"resultado": self.resultado, "descricao": self.descricao}
        ).encode("utf-8")

    @staticmethod
    def FromString(data: bytes) -> "RespostaCalculo":
        obj = json.loads(data.decode("utf-8"))
        return RespostaCalculo(
            resultado=float(obj.get("resultado", 0.0)),
            descricao=str(obj.get("descricao", "")),
        )


@dataclass
class RequisicaoSaude:
    def SerializeToString(self) -> bytes:
        return b"{}"

    @staticmethod
    def FromString(data: bytes) -> "RequisicaoSaude":
        _ = data
        return RequisicaoSaude()


@dataclass
class RespostaSaude:
    status: str = ""
    versao: str = ""

    def SerializeToString(self) -> bytes:
        return json.dumps({"status": self.status, "versao": self.versao}).encode("utf-8")

    @staticmethod
    def FromString(data: bytes) -> "RespostaSaude":
        obj = json.loads(data.decode("utf-8"))
        return RespostaSaude(
            status=str(obj.get("status", "")),
            versao=str(obj.get("versao", "")),
        )

import grpc

import calculadora_pb2 as calculadora__pb2


class CalculadoraStub:
    def __init__(self, channel):
        self.Calcular = channel.unary_unary(
            "/calculadora.Calculadora/Calcular",
            request_serializer=calculadora__pb2.RequisicaoCalculo.SerializeToString,
            response_deserializer=calculadora__pb2.RespostaCalculo.FromString,
        )
        self.VerificarSaude = channel.unary_unary(
            "/calculadora.Calculadora/VerificarSaude",
            request_serializer=calculadora__pb2.RequisicaoSaude.SerializeToString,
            response_deserializer=calculadora__pb2.RespostaSaude.FromString,
        )


class CalculadoraServicer:
    def Calcular(self, request, context):
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details("Method not implemented!")
        raise NotImplementedError("Method not implemented!")

    def VerificarSaude(self, request, context):
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details("Method not implemented!")
        raise NotImplementedError("Method not implemented!")


def add_CalculadoraServicer_to_server(servicer, server):
    rpc_method_handlers = {
        "Calcular": grpc.unary_unary_rpc_method_handler(
            servicer.Calcular,
            request_deserializer=calculadora__pb2.RequisicaoCalculo.FromString,
            response_serializer=calculadora__pb2.RespostaCalculo.SerializeToString,
        ),
        "VerificarSaude": grpc.unary_unary_rpc_method_handler(
            servicer.VerificarSaude,
            request_deserializer=calculadora__pb2.RequisicaoSaude.FromString,
            response_serializer=calculadora__pb2.RespostaSaude.SerializeToString,
        ),
    }
    generic_handler = grpc.method_handlers_generic_handler(
        "calculadora.Calculadora", rpc_method_handlers
    )
    server.add_generic_rpc_handlers((generic_handler,))

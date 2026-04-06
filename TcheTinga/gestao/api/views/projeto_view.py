from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from datetime import datetime

from ...models.projeto import Projeto
from ...enumerations.linguagem_programacao import LinguagemProgramacao
from ..serializers.projeto_serializer import ProjetoSerializer


class ProjetosPorLinguagemView(APIView):
    def get(self, request):
        inicio = request.query_params.get('inicio')
        fim = request.query_params.get('fim')
        linguagem = request.query_params.get('linguagem')

        if not inicio or not fim or not linguagem:
            return Response(
                {"erro": "Parâmetros inicio, fim e linguagem são obrigatórios"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            inicio = datetime.strptime(inicio, "%Y-%m-%d").date()
            fim = datetime.strptime(fim, "%Y-%m-%d").date()
        except ValueError:
            return Response(
                {"erro": "Formato de data inválido (YYYY-MM-DD)"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if linguagem not in LinguagemProgramacao.values:
            return Response(
                {"erro": "Linguagem inválida"},
                status=status.HTTP_400_BAD_REQUEST
            )

        projetos = Projeto.objects.listar_projetos_linguagem(
            inicio=inicio,
            fim=fim,
            linguagem=linguagem
        )

        serializer = ProjetoSerializer(projetos, many=True)
        return Response(serializer.data)

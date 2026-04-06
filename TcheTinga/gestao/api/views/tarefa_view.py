from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from ...models.projeto import Projeto
from ...models.tarefa import Tarefa
from ..serializers.tarefa_serializer import TarefaSerializer


class TarefasPorProjetoView(APIView):
    def get(self, request, projeto_id):
        try:
            projeto = Projeto.objects.get(id=projeto_id)
        except Projeto.DoesNotExist:
            return Response(
                {"erro": "Projeto não encontrado"},
                status=status.HTTP_404_NOT_FOUND
            )

        tarefas = Tarefa.objects.listar_tarefas_projeto(projeto)
        serializer = TarefaSerializer(tarefas, many=True)
        return Response(serializer.data)


class TarefasPorColaboradorView(APIView):
    def get(self, request):
        responsavel = request.query_params.get('responsavel')

        if not responsavel:
            return Response(
                {"erro": "Parâmetro responsavel é obrigatório"},
                status=status.HTTP_400_BAD_REQUEST
            )

        tarefas = Tarefa.objects.listar_tarefas_colaborador(responsavel)
        serializer = TarefaSerializer(tarefas, many=True)
        return Response(serializer.data)

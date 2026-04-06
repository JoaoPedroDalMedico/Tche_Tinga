from collections import defaultdict
from datetime import date
from django.db.models import Q
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from gestao.models.tarefa import Tarefa


class RelatorioTarefasAnoView(APIView):
    def get(self, request):
        ano = request.GET.get('ano')

        if not ano or not ano.isdigit():
            return Response(
                {'erro': 'Informe um ano válido. Ex: ?ano=2025'},
                status=status.HTTP_400_BAD_REQUEST
            )

        ano = int(ano)
        inicio = date(ano, 1, 1)
        fim = date(ano, 12, 31)

        tarefas = (
            Tarefa.objects
            .filter(
                Q(criacao__date__range=(inicio, fim)) |
                Q(conclusao__range=(inicio, fim))
            )
            .select_related('projeto')
        )

        relatorio = defaultdict(lambda: {
            'projeto': {},
            'status': defaultdict(lambda: {
                'total_tarefas': 0,
                'horas_estimadas': 0,
                'horas_registradas': 0,
                'tarefas': []
            })
        })

        for tarefa in tarefas:
            projeto = tarefa.projeto
            projeto_key = projeto.id
            status_tarefa = tarefa.status

            relatorio[projeto_key]['projeto'] = {
                'nome': projeto.nome,
                'inicio': projeto.inicio,
                'previsao_termino': projeto.previsao_termino,
                'orcamento': projeto.orcamento,
            }

            status_info = relatorio[projeto_key]['status'][status_tarefa]
            status_info['total_tarefas'] += 1
            status_info['horas_estimadas'] += tarefa.estimativa_horas
            status_info['horas_registradas'] += tarefa.horas_registradas

            status_info['tarefas'].append({
                'responsavel': tarefa.responsavel,
                'linguagem': tarefa.linguagem,
                'titulo': tarefa.titulo,
                'criacao': tarefa.criacao,
                'conclusao': tarefa.conclusao,
                'estimativa_horas': tarefa.estimativa_horas,
                'horas_registradas': tarefa.horas_registradas,
            })

        return Response(relatorio, status=status.HTTP_200_OK)

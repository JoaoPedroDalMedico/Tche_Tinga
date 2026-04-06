from datetime import date
from django.db import models
from django.db.models import Q
from django.core.exceptions import ValidationError

from ..models.projeto import Projeto


class TarefaQuerySet(models.QuerySet):

    def listar_tarefas_projeto(self, projeto: Projeto):
        if not isinstance(projeto, Projeto):
            raise ValidationError("Projeto inválido")

        return self.filter(
            projeto=projeto
        ).order_by(
            'responsavel',
            'status',
            'criacao'
        )

    def listar_tarefas_ano(self, ano: int):
        if not isinstance(ano, int):
            raise ValidationError("Ano inválido")

        inicio = date(ano, 1, 1)
        fim = date(ano, 12, 31)

        return self.filter(
            Q(criacao__date__range=(inicio, fim)) |
            Q(conclusao__range=(inicio, fim))
        ).select_related('projeto')

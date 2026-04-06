from django.db import models
from django.core.exceptions import ValidationError
from datetime import date

from ..enumerations.linguagem_programacao import LinguagemProgramacao


class ProjetoQuerySet(models.QuerySet):

    def listar_projetos_linguagem(self, inicio: date, fim: date, linguagem: LinguagemProgramacao):
        if not inicio or not fim:
            raise ValidationError("Datas de início e fim são obrigatórias")

        if inicio > fim:
            raise ValidationError("Data início não pode ser maior que a data fim")

        if linguagem not in LinguagemProgramacao.values:
            raise ValidationError("Linguagem inválida")

        return self.filter(
            tarefas__criacao__date__gte=inicio,
            tarefas__criacao__date__lte=fim,
            tarefas__linguagem=linguagem
        ).distinct()

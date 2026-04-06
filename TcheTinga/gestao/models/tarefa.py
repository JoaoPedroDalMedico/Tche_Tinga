from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator
from django.db import models

from .projeto import Projeto
from ..enumerations.linguagem_programacao import LinguagemProgramacao
from ..enumerations.status import Status
from ..managers.tarefa_manager import TarefaQuerySet
from ..models.base_model import BaseModel


class Tarefa(BaseModel):
    titulo = models.CharField(max_length=100, validators=[MinLengthValidator(5)],
                              blank=False,
                              null=False,
                              help_text='Insira o titulo da tarefa',
                              verbose_name='Titulo:',)

    descricao = models.TextField(max_length=1000,validators=[MinLengthValidator(0)],
                                 blank=True,
                                 null=True,
                                 help_text='Insira a descrição da tarefa',
                                 verbose_name='Descrição:')

    linguagem = models.CharField(choices=LinguagemProgramacao,
                                 blank=False,
                                 null=False,
                                 help_text='Insira a linguagem de programação da tarefa',
                                 verbose_name='Linguagem:',)

    estimativa_horas = models.IntegerField(validators=[MinValueValidator(0),],
                                           help_text='Insira a estimativa de horas da tarefa',
                                           verbose_name='Estimativa de horas:',)

    horas_registradas = models.PositiveIntegerField(validators=[MinValueValidator(0)],
                                            default=0,
                                            help_text='Insira as horas resgitradas da tarefa',
                                            verbose_name='Horas resgitradas:',)

    prioridade = models.IntegerField(validators=[MinValueValidator(1),
                                                 MaxValueValidator(5)],
                                     help_text='Insira a prioridade da tarefa',
                                     verbose_name='Prioridade:',)

    status = models.CharField(choices=Status,
                              help_text='Insira o status do tarefa',
                              verbose_name='Status:',)

    responsavel = models.CharField(max_length=50,
                                   validators=[MinLengthValidator(3)],
                                   help_text='Insira o nome do responsavel da tarefa',
                                   verbose_name='Responsavel:',)

    criacao = models.DateField(blank=False,
                               null=False,
                               help_text='Insira a data criacao da tarefa',
                               verbose_name='Criacao da tarefa:',)

    conclusao = models.DateField(blank=True,
                                 null=True,
                                 help_text='Insira a data conclusao da tarefa',
                                 verbose_name='Conclusao:',)

    #Relação da tarefa com o porjeto
    projeto = models.ForeignKey(Projeto,
                                on_delete=models.CASCADE,
                                related_name='tarefas',)

    objects = TarefaQuerySet.as_manager()


    def __str__(self):
        return f'{self.responsavel} - {self.linguagem} - {self.titulo} - {self.criacao} - {self.conclusao} - {self.estimativa_horas} - {self.status}'



    def clean(self):
        super().clean()

        # Projeto obrigatório
        if not self.projeto:
            raise ValidationError({
                'projeto': 'A tarefa deve estar associada a um projeto.'
            })

        # Projeto fechado (inativo ou com data fim)
        if not self.projeto.ativo or self.projeto.fim:
            raise ValidationError({
                'projeto': 'Não é possível criar tarefas em um projeto encerrado.'
            })

        # Data de criação anterior ao início do projeto
        if self.criacao and self.projeto.inicio:
            if self.criacao < self.projeto.inicio:
                raise ValidationError({
                    'criacao': 'A data de criação da tarefa não pode ser anterior ao início do projeto.'
                })

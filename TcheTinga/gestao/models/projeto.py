from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MinValueValidator
from django.db import models
from django.utils import timezone
from .base_model import BaseModel

from ..enumerations.tipo_do_projeto import TipoDoProjeto
from ..managers.projeto_manager import ProjetoQuerySet


class Projeto(BaseModel):
    codigo = models.CharField(max_length=20, validators=[MinLengthValidator(5)],
                              unique=True,
                              help_text='O código do projeto', verbose_name='Código do Projeto:',
                              blank=False,
                              null=False)

    nome = models.CharField(max_length=100, validators=[MinLengthValidator(5)],
                            help_text='O nome do projeto', verbose_name='Nome do Projeto:',
                            blank=False,
                            null=False
                            )

    tipo_projeto = models.CharField(choices=TipoDoProjeto ,
                                   help_text='O tipo do Projeto',
                                   verbose_name='Tipo do Projeto:',
                                   blank=False,
                                   null=False
                                   )

    cliente = models.CharField(max_length=50, validators=[MinLengthValidator(3)],
                               help_text='O cliente do Projeto',
                               verbose_name='Cliente:',
                               blank=False,
                               null=False
                               )

    gerente = models.CharField(max_length=50 , validators=[MinLengthValidator(3)],
                               help_text='O gerente do Projeto',
                               verbose_name='Gerente:',
                               blank=False,
                               null=False
                               )

    inicio = models.DateField(validators=[MinValueValidator(timezone.now().date())],
                              blank=False,
                              null=False,)

    previsao_termino = models.DateField(blank=False,
                                        null=False)

    fim = models.DateField(blank=False,
                           null=False)

    orcamento = models.DecimalField(max_digits=10, decimal_places=2)

    ativo = models.BooleanField(default=True)

    objects = ProjetoQuerySet.as_manager()

    def __str__(self):
        return f'{self.codigo} - {self.nome}'


    def clean(self):
        if self.inicio and self.previsao_termino:
            if self.previsao_termino < self.inicio:
                raise ValidationError({
                    "previsao_termino": "A previsão de término não pode ser anterior à data de início",
                })
        if self.inicio and self.fim:
            if self.fim < self.inicio:
                raise ValidationError({
                    "fim": "O fim não pode ser anterior á data de início",
                })


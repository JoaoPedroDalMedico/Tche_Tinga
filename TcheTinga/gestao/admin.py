from django.contrib import admin
from .models.projeto import Projeto
from .models.tarefa import Tarefa
# Register your models here.
admin.site.register(Projeto)
admin.site.register(Tarefa)
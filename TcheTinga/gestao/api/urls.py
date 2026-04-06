from django.urls import path

from .views.projeto_view import ProjetosPorLinguagemView
from .views.relatorio_view import RelatorioTarefasAnoView
from .views.tarefa_view import (
    TarefasPorProjetoView,
    TarefasPorColaboradorView
)

urlpatterns = [
    path('projetos/por-linguagem/', ProjetosPorLinguagemView.as_view()),
    path('tarefas/projeto/<int:projeto_id>/', TarefasPorProjetoView.as_view()),
    path('tarefas/colaborador/', TarefasPorColaboradorView.as_view()),
    path('relatorios/tarefas/', RelatorioTarefasAnoView.as_view()),
]

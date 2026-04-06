from decimal import Decimal
from datetime import datetime

from django.core.exceptions import ValidationError

from manage import *
import contextlib, io

saida = io.StringIO()
with contextlib.redirect_stdout(saida):
    main()

from gestao.models.projeto import Projeto
from gestao.models.tarefa import Tarefa
from gestao.enumerations import TipoDoProjeto, LinguagemProgramacao, Status

total = 0
erros = 0


def parse_datetime(valor):
    if not valor:
        return None

    formatos = [
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S",
        "%d/%m/%Y %H:%M:%S",
        "%d/%m/%Y",
        "%Y-%m-%d"
    ]

    for formato in formatos:
        try:
            return datetime.strptime(valor, formato)
        except ValueError:
            pass

    return None


with open('techtinga.csv', 'r', encoding='UTF-8') as arquivo:
    arquivo.readline()

    for linha in arquivo:
        try:
            dados = linha.strip().split(',')

            #Projeto
            codigo = dados[0].strip() if len(dados) > 0 else ""
            nome = dados[1].strip() if len(dados) > 1 else ""

            #Ignora linha sem projeto válido
            if not codigo or not nome:
                continue

            tipo_raw = dados[2].strip().lower() if len(dados) > 2 else ""
            cliente = dados[3] if len(dados) > 3 else ""
            gerente = dados[4] if len(dados) > 4 else ""

            inicio = parse_datetime(dados[5]) if len(dados) > 5 else None
            termino = parse_datetime(dados[6]) if len(dados) > 6 else None
            fim = parse_datetime(dados[7]) if len(dados) > 7 else termino

            try:
                orcamento = Decimal(dados[8]) if len(dados) > 8 and dados[8] else Decimal("0")
            except Exception:
                orcamento = Decimal("0")

            ativo = dados[9].lower() == 'true' if len(dados) > 9 else True

            tipo_map = {
                'web': TipoDoProjeto.WEB,
                'mobile': TipoDoProjeto.MOBILE,
                'desktop': TipoDoProjeto.DESKTOP,
                'api': TipoDoProjeto.API,
                'library': TipoDoProjeto.LIBRARY,
                'data_science': TipoDoProjeto.DATA_SCIENCE
            }
            tipo_projeto = tipo_map.get(tipo_raw, TipoDoProjeto.AI)

            projeto, criado = Projeto.objects.get_or_create(
                codigo=codigo,
                defaults={
                    'nome': nome,
                    'tipo_projeto': tipo_projeto,
                    'cliente': cliente,
                    'gerente': gerente,
                    'inicio': inicio,
                    'previsao_termino': termino,
                    'fim': fim,
                    'orcamento': orcamento,
                    'ativo': ativo
                }
            )

            if criado:
                projeto.full_clean()
                projeto.save()

            #Tarefa
            titulo = dados[10].strip() if len(dados) > 10 else ""

            linguagem_raw = dados[12].strip().lower() if len(dados) > 12 else ""
            estimativa_raw = dados[13] if len(dados) > 13 else ""
            prioridade_raw = dados[15] if len(dados) > 15 else ""
            status_raw = dados[16].strip().lower() if len(dados) > 16 else ""
            responsavel = dados[17].strip() if len(dados) > 17 else ""
            criacao = parse_datetime(dados[18]) if len(dados) > 18 else None

            #Ignora linhas sem dados obrigatórios da tarefa
            if not all([titulo, linguagem_raw, estimativa_raw, prioridade_raw, status_raw, responsavel, criacao]):
                continue

            descricao = dados[11] if len(dados) > 11 else ""

            linguagem_map = {
                'python': LinguagemProgramacao.PYTHON,
                'java': LinguagemProgramacao.JAVA,
                'javascript': LinguagemProgramacao.JS,
                'c#': LinguagemProgramacao.CSHARP,
                'c++': LinguagemProgramacao.CPLUS,
                'c': LinguagemProgramacao.C,
                'php': LinguagemProgramacao.PHP,
                'dart': LinguagemProgramacao.DART
            }
            linguagem = linguagem_map.get(linguagem_raw, LinguagemProgramacao.DART)

            try:
                estimativa_horas = max(0, int(estimativa_raw))
            except Exception:
                continue

            try:
                prioridade = int(prioridade_raw)
                prioridade = min(max(prioridade, 1), 5)
            except Exception:
                continue

            status_map = {
                'pendente': Status.PEDINDG,
                'pending': Status.PEDINDG,
                'em andamento': Status.DOING,
                'doing': Status.DOING,
                'concluído': Status.DONE,
                'done': Status.DONE,
                'bloqueado': Status.BLOCKED,
                'blocked': Status.BLOCKED,
                'delayed': Status.DELAYEAD
            }
            status = status_map.get(status_raw, Status.PEDINDG)

            conclusao = parse_datetime(dados[19]) if len(dados) > 19 else None

            tarefa = Tarefa(
                projeto=projeto,
                titulo=titulo,
                descricao=descricao,
                linguagem=linguagem,
                estimativa_horas=estimativa_horas,
                prioridade=prioridade,
                status=status,
                responsavel=responsavel,
                criacao=criacao,
                conclusao=conclusao
            )

            tarefa.full_clean()
            tarefa.save()

            total += 1
            print(f"Registro importado: {codigo} - {titulo}")

        except ValidationError as e:
            erros += 1
            print(f"Erro de validação: {e} | Linha:{linha}")

        except Exception as e:
            erros += 1
            print(f"Erro: {e} | Linha:{linha}")

print(f"Processamento concluído com {total} processados e {erros} erros")

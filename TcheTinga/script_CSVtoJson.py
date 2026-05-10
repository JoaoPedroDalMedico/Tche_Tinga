import csv
import json
import sys
import os
from collections import defaultdict

CAMINHO_CSV_PADRAO   = r"C:\Users\pedro\PycharmProjects\TcheTinga_Projeto\TcheTinga\techtinga.csv"
CAMINHO_SAIDA_PADRAO = r"C:\Users\pedro\PycharmProjects\TcheTinga_Projeto\TcheTinga\projetos.json"


def parse_tarefa(row):
    return {
        "titulo": row["tarefa_titulo"],
        "descricao": row["tarefa_descricao"],
        "linguagem": row["tarefa_linguagem"],
        "estimativa_horas": float(row["tarefa_estimativa_horas"] or 0),
        "horas_registradas": float(row["tarefa_horas_registradas"] or 0),
        "prioridade": row["tarefa_prioridade"],
        "status": row["tarefa_status"],
        "responsavel": row["tarefa_responsavel"],
        "criacao": row["tarefa_criacao"],
        "conclusao": row["tarefa_conclusao"],
    }


def csv_para_json(caminho_csv, ano=2025, caminho_saida=None):
    if caminho_saida is None:
        caminho_saida = CAMINHO_SAIDA_PADRAO

    pasta = os.path.dirname(caminho_saida)
    if pasta and not os.path.exists(pasta):
        os.makedirs(pasta)
        print(f"Pasta criada: {pasta}")

    if not os.path.exists(caminho_csv):
        print(f"Erro: arquivo CSV nao encontrado: {caminho_csv}")
        sys.exit(1)

    projetos = defaultdict(lambda: {
        "codigo": None,
        "nome": None,
        "tipo": None,
        "cliente": None,
        "gerente": None,
        "inicio": None,
        "previsao_termino": None,
        "fim": None,
        "orcamento": None,
        "ativo": None,
        "tarefas": []
    })

    try:
        with open(caminho_csv, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                codigo = row["projeto_codigo"]
                proj = projetos[codigo]
                proj["codigo"] = codigo
                proj["nome"] = row["projeto_nome"]
                proj["tipo"] = row["projeto_tipo_projeto"]
                proj["cliente"] = row["projeto_cliente"]
                proj["gerente"] = row["projeto_gerente"]
                proj["inicio"] = row["projeto_inicio"]
                proj["previsao_termino"] = row["projeto_previsao_termino"]
                proj["fim"] = row["projeto_fim"]
                proj["orcamento"] = row["projeto_orcamento"]
                proj["ativo"] = row["projeto_ativo"]
                proj["tarefas"].append(row)
    except KeyError as e:
        print(f"Erro: coluna ausente no CSV: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Erro ao ler o CSV: {e}")
        sys.exit(1)

    resultado = {"ano": ano, "projetos": []}

    for proj in projetos.values():
        done    = [t for t in proj["tarefas"] if t["tarefa_status"] == "DONE"]
        delayed = [t for t in proj["tarefas"] if t["tarefa_status"] == "DELAYED"]

        def soma_horas(lista, campo):
            return sum(float(t[campo] or 0) for t in lista)

        resultado["projetos"].append({
            "codigo": proj["codigo"],
            "nome": proj["nome"],
            "tipo": proj["tipo"],
            "cliente": proj["cliente"],
            "gerente": proj["gerente"],
            "inicio": proj["inicio"],
            "previsao_termino": proj["previsao_termino"],
            "fim": proj["fim"],
            "orcamento": proj["orcamento"],
            "ativo": proj["ativo"],
            "resumo": {
                "tarefas_concluidas": {
                    "quantidade": len(done),
                    "horas_estimadas": soma_horas(done, "tarefa_estimativa_horas"),
                    "horas_registradas": soma_horas(done, "tarefa_horas_registradas"),
                    "tarefas": [parse_tarefa(t) for t in done]
                },
                "tarefas_atrasadas": {
                    "quantidade": len(delayed),
                    "horas_estimadas": soma_horas(delayed, "tarefa_estimativa_horas"),
                    "horas_registradas": soma_horas(delayed, "tarefa_horas_registradas"),
                    "tarefas": [parse_tarefa(t) for t in delayed]
                }
            }
        })

    try:
        with open(caminho_saida, "w", encoding="utf-8") as f:
            json.dump(resultado, f, ensure_ascii=False, indent=2)
        print(f"JSON gerado com sucesso em: {caminho_saida}")
    except Exception as e:
        print(f"Erro ao salvar o JSON: {e}")
        sys.exit(1)

    return resultado


if __name__ == "__main__":
    caminho_csv   = sys.argv[1] if len(sys.argv) > 1 else CAMINHO_CSV_PADRAO
    ano           = int(sys.argv[2]) if len(sys.argv) > 2 else 2025
    caminho_saida = sys.argv[3] if len(sys.argv) > 3 else None

    csv_para_json(caminho_csv, ano, caminho_saida)
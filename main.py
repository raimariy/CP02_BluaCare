import json
import pandas as pd
from src.llm_client import LLMClient
from src.techniques import zero_shot, few_shot, chain_of_thought, role_prompting
from src.evaluator import contar_tokens, medir_acuracia
from src.report import gerar_tabela, grafico_acuracia, grafico_custo, grafico_temperatura, recomendar
from src.tasks import TASKS

# Carrega dados
with open("data/inputs.json", "r", encoding="utf-8") as f:
    INPUTS = json.load(f)

with open("data/examples.json", "r", encoding="utf-8") as f:
    EXAMPLES = json.load(f)

client = LLMClient()
resultados = []

print(" Iniciando Prompt Toolkit — Domínio: Saúde\n")

for tarefa in TASKS:
    nome = tarefa["nome"]
    inputs = INPUTS.get(nome, [])
    exemplos = EXAMPLES.get(nome, [])

    print(f" Tarefa: {nome} ({len(inputs)} inputs)")

    for item in inputs:
        texto = item["input"]
        esperado = item["esperado"]

        tecnicas = {
            "zero_shot": zero_shot(tarefa["instrucao"], texto),
            "few_shot": few_shot(tarefa["instrucao"], texto, exemplos),
            "chain_of_thought": chain_of_thought(tarefa["instrucao"], texto, tarefa["passos_cot"]),
        }

        for nome_tec, prompt in tecnicas.items():
            print(f" - {nome_tec}...", end=" ")
            resultado = client.chat(prompt=prompt)

            if "erro" in resultado:
                print(f"Erro: {resultado['erro']}")
                continue

            acuracia = medir_acuracia(resultado["resposta"], esperado)
            tokens = contar_tokens(prompt)

            resultados.append({
                "tarefa": nome,
                "tecnica": nome_tec,
                "input": texto,
                "resposta": resultado["resposta"],
                "esperado": str(esperado),
                "acuracia": acuracia,
                "tokens_prompt": tokens,
                "tempo_ms": resultado["tempo_ms"]
            })
            print(f" - acurácia={acuracia}")

        # Role prompting
        print(f" - role_prompting...", end=" ")
        system, user = role_prompting(tarefa["instrucao"], texto, tarefa["persona"])
        resultado = client.chat(prompt=user, system=system)

        if "erro" not in resultado:
            acuracia = medir_acuracia(resultado["resposta"], esperado)
            tokens = contar_tokens(user)
            resultados.append({
                "tarefa": nome,
                "tecnica": "role_prompting",
                "input": texto,
                "resposta": resultado["resposta"],
                "esperado": str(esperado),
                "acuracia": acuracia,
                "tokens_prompt": tokens,
                "tempo_ms": resultado["tempo_ms"]
            })
            print(f" - acurácia={acuracia}")

# Gera relatório
print("\n Gerando relatório...")
df = gerar_tabela(resultados)
grafico_acuracia(df)
grafico_custo(df)
recomendar(df)

# Teste de temperatura
print("\n Testando temperaturas...")
resultados_temp = []
tarefa_teste = TASKS[0]
input_teste = INPUTS[tarefa_teste["nome"]][0]["input"]
esperado_teste = INPUTS[tarefa_teste["nome"]][0]["esperado"]
prompt_teste = zero_shot(tarefa_teste["instrucao"], input_teste)

for temp in [0.1, 0.5, 1.0]:
    print(f"  temperatura {temp}...", end=" ")
    resultado = client.chat(prompt=prompt_teste, temp=temp)
    if "erro" not in resultado:
        acuracia = medir_acuracia(resultado["resposta"], esperado_teste)
        resultados_temp.append({
            "temperatura": temp,
            "acuracia": acuracia,
            "resposta": resultado["resposta"]
        })
        print("✅")

grafico_temperatura(resultados_temp)

print("\n✅ Toolkit finalizado! Resultados em output/")
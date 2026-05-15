import json
import os

from src.prompt_builder import montar_prompt, adicionar_exemplos, adicionar_cot

caminho = os.path.join(os.path.dirname(__file__), "..", "prompts", "system_prompts.json")
with open(caminho, "r", encoding="utf-8") as f:
    PERSONAS = json.load(f)


def zero_shot(tarefa: str, input: str) -> str:
    prompt = montar_prompt(
        instrucao=tarefa,
        contexto="Você auxilia profissionais de saúde na triagem inicial de pacientes.",
        input_dados=input,
        formato_output="Responda em tópicos: 1. Sintomas, 2. Hipóteses diagnósticas, 3. Conduta inicial."
    )
    return prompt


def few_shot(tarefa: str, input: str, exemplos: list) -> str:
    prompt = montar_prompt(
        instrucao=tarefa,
        contexto="Você auxilia profissionais de saúde na triagem inicial de pacientes.",
        input_dados=input,
        formato_output="Siga exatamente o padrão dos exemplos fornecidos."
    )
    return adicionar_exemplos(prompt, exemplos)


def chain_of_thought(tarefa: str, input: str, passos: list) -> str:
    prompt = montar_prompt(
        instrucao=tarefa,
        contexto="Você auxilia profissionais de saúde na triagem inicial de pacientes.",
        input_dados=input,
        formato_output="Ao final escreva CONCLUSÃO: com o diagnóstico mais provável e conduta."
    )
    return adicionar_cot(prompt, passos)


def role_prompting(tarefa: str, input: str, persona: str) -> tuple:
    system = PERSONAS[persona]["system_prompt"]
    user = montar_prompt(
        instrucao=tarefa,
        input_dados=input
    )
    return (system, user)
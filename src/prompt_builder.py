def montar_prompt(instrucao: str, contexto: str = "", input_dados: str = "", formato_output: str = "") -> str:

    """

    Monta o prompt completo separando cada componente.
 
    Parâmetros:

        instrucao      → O que o modelo deve fazer

        contexto       → Informações de fundo (opcional)

        input_dados    → O texto do paciente a ser analisado

        formato_output → Como o modelo deve responder
 
    Retorna:

        String com o prompt completo montado

    """
 
    # Validações — nenhum campo essencial pode estar vazio

    assert instrucao.strip(), "ERRO: A instrução não pode estar vazia."

    assert input_dados.strip(), "ERRO: O input de dados não pode estar vazio."
 
    # Monta as partes na ordem correta

    partes = []
 
    partes.append(f"Instrução: {instrucao.strip()}")
 
    if contexto.strip():

        partes.append(f"Contexto: {contexto.strip()}")
 
    partes.append(f"Relato do paciente: {input_dados.strip()}")
 
    if formato_output.strip():

        partes.append(f"Formato de resposta: {formato_output.strip()}")
 
    # Une tudo com linha em branco entre cada bloco

    return "\n\n".join(partes)
 
 
def adicionar_exemplos(prompt: str, exemplos: list) -> str:

    """

    Adiciona exemplos ao prompt para a técnica Few-Shot.

    Formato: Input: "..." → Output: "..."
 
    Parâmetros:

        prompt   → Prompt base já montado pelo montar_prompt

        exemplos → Lista de dicts com chaves 'input' e 'output'
 
    Retorna:

        Prompt com os exemplos inseridos antes do relato principal

    """
 
    assert exemplos, "ERRO: A lista de exemplos não pode estar vazia."
 
    bloco_exemplos = "Exemplos de respostas esperadas:\n"
 
    for i, exemplo in enumerate(exemplos, 1):

        bloco_exemplos += f'{i}. Input: "{exemplo["input"]}" → Output: "{exemplo["output"]}"\n'
 
    # Insere os exemplos ANTES do prompt principal

    return bloco_exemplos + "\n" + prompt
 
 
def adicionar_cot(prompt: str, passos: list) -> str:

    """

    Adiciona instrução de raciocínio passo a passo para Chain-of-Thought.

    Força o modelo a pensar antes de responder.
 
    Parâmetros:

        prompt → Prompt base já montado pelo montar_prompt

        passos → Lista de strings com cada passo do raciocínio
 
    Retorna:

        Prompt com instrução de raciocínio adicionada ao final

    """
 
    assert passos, "ERRO: A lista de passos não pode estar vazia."
 
    instrucao_cot = "\n\nAntes de responder, analise passo a passo:\n"
 
    for i, passo in enumerate(passos, 1):

        instrucao_cot += f"  Passo {i}: {passo}\n"
 
    instrucao_cot += "\nAgora, com base nessa análise, forneça sua resposta final:"
 
    return prompt + instrucao_cot
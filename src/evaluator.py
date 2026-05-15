import tiktoken

def contar_tokens(texto: str) -> int:
    enc = tiktoken.get_encoding("cl100k_base")
    return len(enc.encode(texto))

def medir_acuracia(resposta: str, esperado) -> float:
    resposta = str(resposta).strip().upper()
    esperado = str(esperado).strip().upper()

    # Match exato
    if resposta == esperado:
        return 1.0

    # Match por keywords (ex: esperado está contido na resposta)
    if esperado in resposta:
        return 1.0

    return 0.0

def medir_consistencia(respostas: list) -> float:
    if not respostas:
        return 0.0
    mais_comum = max(set(respostas), key=respostas.count)
    return round(respostas.count(mais_comum) / len(respostas), 2)

def testar_temperatura(prompt: str, client, temps: list = [0.1, 0.5, 1.0]) -> list:
    resultados = []
    for temp in temps:
        resultado = client.chat(prompt=prompt, temp=temp)
        resultado["temperatura"] = temp
        resultados.append(resultado)
    return resultados
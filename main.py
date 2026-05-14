from src.llm_client import LLMClient

client = LLMClient()

resultado = client.chat(
    prompt="Explique o que é diabetes em uma frase."
)

print(resultado)
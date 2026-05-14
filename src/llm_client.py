import os
import time

from ollama import Client
from dotenv import load_dotenv

load_dotenv()


class LLMClient:

    def __init__(self):

        self.client = Client(
            host="https://ollama.com",
            headers={
                'Authorization': 'Bearer ' + os.getenv('OLLAMA_API_KEY')
            }
        )

        self.model = "gpt-oss:120b"

    def chat(
        self,
        prompt,
        system="",
        temp=0.3,
        max_tokens=300
    ):

        try:

            inicio = time.time()

            response = self.client.chat(
                model=self.model,

                messages=[
                    {
                        "role": "system",
                        "content": system
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                options={
                    "num_predict": max_tokens,
                    "temperature": temp
                },

                stream=False
            )

            fim = time.time()

            resposta = response['message']['content'].strip()

            return {
                "resposta": resposta,
                "tempo_ms": round((fim - inicio) * 1000, 2)
            }

        except Exception as e:

            return {
                "erro": str(e)
            }
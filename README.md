# CP02 — Prompt Toolkit | Domínio: Saúde

Toolkit Python que aplica 4 técnicas de prompting (Zero-Shot, Few-Shot, Chain-of-Thought e Role Prompting) a tarefas clínicas, compara os resultados e gera um relatório automático.

## 👥 Grupo — BluaCare

|                 Nome                       |   RM   |
| Ana Clara Alcântara Lopes                  | 568463 |
| Caroline Ceccon Rodrigues de Almeida       | 567964 |
| Izabely dos Santos Silva                   | 567088 |
| Natalia Heloisa Rocha de Alcantara Bezerra | 568570 |
| Raissa Marinho de Jesus Viana              | 568301 |

---

## ⚙️ Requisitos

- Python 3.10+
- Conta no [Ollama](https://ollama.com) para obter a API Key

---

## 🔑 Configuração da API Key

1. Acesse [ollama.com](https://ollama.com) e faça login
2. Vá em **Keys → Add API Key**
3. Escolha um nome e clique em **Generate API Key**
4. Copie a chave gerada

---

## 🚀 Como instalar e rodar

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/checkpoint-2-PromptToolkit.git
cd checkpoint-2-PromptToolkit
```

### 2. Crie e ative o ambiente virtual
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```
⚠️ Obs: Se o comando não funcionar no PowerShell, tente executar pelo Prompt de Comando (CMD), pois o PowerShell pode bloquear scripts por segurança.

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure o ambiente
Crie um arquivo `.env` na raiz do projeto:
```env
OLLAMA_API_KEY=sua_chave_aqui
```

### 5. Execute o toolkit
```bash
python main.py
```

---

## 📊 O que o toolkit gera

- `output/resultados.csv` — tabela comparativa com acurácia, tokens e tempo
- `output/graficos/acuracia.png` — acurácia por técnica e tarefa
- `output/graficos/custo_tokens.png` — tokens médios por técnica
- `output/graficos/temperatura.png` — consistência por temperatura

---

## 🏥 Domínio: Saúde

As 3 tarefas implementadas são:

1. **Classificação de Urgência** — classifica o relato do paciente como BAIXA, MEDIA ou ALTA
2. **Extração de Dados Clínicos** — extrai sintomas, duração, medicamentos e intensidade
3. **Sumarização Clínica** — resume o relato em linguagem clínica objetiva
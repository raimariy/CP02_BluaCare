TASKS = [
    {
        "nome": "classificacao_urgencia",
        "tipo": "classificacao",

        "instrucao": """
Classifique o nível de urgência clínica do paciente.
Use apenas uma das categorias:
- BAIXA
- MEDIA
- ALTA
""",

        "formato_output": """
Responda APENAS com:
BAIXA, MEDIA ou ALTA
""",

        "exemplos_fewshot": [
            {
                "input": "Estou com febre baixa e dor de garganta desde ontem.",
                "output": "BAIXA"
            },
            {
                "input": "Dor forte no peito e dificuldade para respirar.",
                "output": "ALTA"
            },
            {
                "input": "Tosse persistente e febre há 4 dias.",
                "output": "MEDIA"
            }
        ],

        "passos_cot": [
            "Identifique os sintomas principais",
            "Avalie sinais de gravidade",
            "Considere duração e intensidade",
            "Classifique a urgência"
        ],

        "persona": "enfermeiro_triagem"
    },

    {
        "nome": "extracao_dados_clinicos",
        "tipo": "extracao",

        "instrucao": """
Extraia as informações clínicas do texto do paciente.
""",

        "formato_output": """
Retorne um JSON contendo:
- sintomas
- duracao
- medicamentos
- intensidade
""",

        "exemplos_fewshot": [
            {
                "input": "Estou com febre e tosse há 3 dias e tomei paracetamol.",
                "output": {
                    "sintomas": ["febre", "tosse"],
                    "duracao": "3 dias",
                    "medicamentos": ["paracetamol"],
                    "intensidade": "moderada"
                }
            },
            {
                "input": "Dor intensa no peito desde esta manhã.",
                "output": {
                    "sintomas": ["dor no peito"],
                    "duracao": "desde esta manhã",
                    "medicamentos": [],
                    "intensidade": "alta"
                }
            }
        ],

        "passos_cot": [
            "Identifique sintomas",
            "Identifique duração",
            "Identifique medicamentos citados",
            "Determine intensidade dos sintomas"
        ],

        "persona": "clinico_geral"
    },

    {
        "nome": "sumarizacao_clinica",
        "tipo": "sumarizacao",

        "instrucao": """
Resuma o relato clínico do paciente de forma objetiva e profissional.
""",

        "formato_output": """
Forneça um resumo clínico em até 3 linhas.
""",

        "exemplos_fewshot": [
            {
                "input": "Paciente relata febre baixa, tosse seca e cansaço há 5 dias.",
                "output": "Paciente apresenta febre baixa, tosse seca e fadiga persistente há 5 dias."
            },
            {
                "input": "Paciente com dor abdominal intensa após alimentação.",
                "output": "Paciente relata dor abdominal intensa associada à alimentação."
            }
        ],

        "passos_cot": [
            "Identifique os sintomas principais",
            "Remova informações redundantes",
            "Organize em linguagem clínica objetiva"
        ],

        "persona": "clinico_geral"
    }
]
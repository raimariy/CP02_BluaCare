import os
import pandas as pd
import matplotlib.pyplot as plt

PASTA_GRAFICOS = "output/graficos"
PASTA_OUTPUT = "output"

def gerar_tabela(resultados: list) -> pd.DataFrame:
    df = pd.DataFrame(resultados)
    os.makedirs(PASTA_OUTPUT, exist_ok=True)
    df.to_csv(os.path.join(PASTA_OUTPUT, "resultados.csv"), index=False)
    print("\n Tabela de resultados salva em output/resultados.csv")
    print(df.to_string(index=False))
    return df

def grafico_acuracia(df: pd.DataFrame):
    os.makedirs(PASTA_GRAFICOS, exist_ok=True)
    pivot = df.groupby(["tarefa", "tecnica"])["acuracia"].mean().unstack()
    pivot.plot(kind="bar", figsize=(10, 6))
    plt.title("Acurácia por Técnica e Tarefa")
    plt.ylabel("Acurácia")
    plt.xlabel("Tarefa")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(PASTA_GRAFICOS, "acuracia.png"))
    plt.close()
    print("✅ Gráfico de acurácia salvo.")

def grafico_custo(df: pd.DataFrame):
    os.makedirs(PASTA_GRAFICOS, exist_ok=True)
    pivot = df.groupby("tecnica")["tokens_prompt"].mean()
    pivot.plot(kind="bar", figsize=(8, 5), color="orange")
    plt.title("Tokens Médios por Técnica")
    plt.ylabel("Tokens")
    plt.xlabel("Técnica")
    plt.tight_layout()
    plt.savefig(os.path.join(PASTA_GRAFICOS, "custo_tokens.png"))
    plt.close()
    print("✅ Gráfico de custo salvo.")

def grafico_temperatura(resultados_temp: list):
    os.makedirs(PASTA_GRAFICOS, exist_ok=True)
    df = pd.DataFrame(resultados_temp)
    df.groupby("temperatura")["acuracia"].mean().plot(
        kind="line", marker="o", figsize=(8, 5)
    )
    plt.title("Consistência por Temperatura")
    plt.ylabel("Acurácia Média")
    plt.xlabel("Temperatura")
    plt.tight_layout()
    plt.savefig(os.path.join(PASTA_GRAFICOS, "temperatura.png"))
    plt.close()
    print("✅ Gráfico de temperatura salvo.")

def recomendar(df: pd.DataFrame):
    print("\n RECOMENDAÇÃO POR TAREFA:")
    for tarefa in df["tarefa"].unique():
        subset = df[df["tarefa"] == tarefa]
        melhor = subset.groupby("tecnica")["acuracia"].mean().idxmax()
        acuracia = subset.groupby("tecnica")["acuracia"].mean().max()
        print(f"  {tarefa}: melhor técnica → {melhor} (acurácia: {acuracia:.0%})")
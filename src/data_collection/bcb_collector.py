import pandas as pd
from bcb import sgs
from src.utils.config import SGS_SERIES, DATA_INICIO_MENSAL, DATA_INICIO_DIARIO, PATH_RAW


def baixar_serie_bcb(nome: str, codigo: int, inicio: str) -> pd.DataFrame:
    """
    Baixa uma série do SGS/BCB e retorna um DataFrame padronizado.
    """
    print(f"Baixando {nome} (código {codigo})...")

    df = sgs.get({nome: codigo}, start=inicio)
    df.index = pd.to_datetime(df.index)
    df.index.name = "data"
    df.columns = ["valor"]
    df["serie"] = nome
    df["fonte"] = "BCB/SGS"

    return df


def baixar_ipca() -> pd.DataFrame:
    return baixar_serie_bcb(
        nome="ipca_mensal",
        codigo=SGS_SERIES["ipca_mensal"],
        inicio=DATA_INICIO_MENSAL
    )

def baixar_selic() -> pd.DataFrame:
    return baixar_serie_bcb(
        nome="selic_meta",
        codigo=SGS_SERIES["selic_meta"],
        inicio=DATA_INICIO_DIARIO
    )


def salvar_raw(df: pd.DataFrame, nome: str) -> None:
    caminho = f"{PATH_RAW}{nome}.csv"
    df.to_csv(caminho)
    print(f"Salvo em {caminho}")


if __name__ == "__main__":
    ipca = baixar_ipca()
    salvar_raw(ipca, "ipca_mensal")

    selic = baixar_selic()
    salvar_raw(selic, "selic_meta")

    print("\nColeta concluída!")
    print(ipca.tail())
    print(selic.tail())
import pandas as pd
import numpy as np


def variacao_mensal(serie: pd.Series) -> pd.Series:
    return serie.pct_change(1) * 100


def variacao_trimestral(serie: pd.Series) -> pd.Series:
    return serie.pct_change(3) * 100


def variacao_anual(serie: pd.Series) -> pd.Series:
    return serie.pct_change(12) * 100


def acumulado_12m(serie: pd.Series) -> pd.Series:
    """
    Acumulado em 12 meses via produto das taxas.
    Espera a série em % (ex: 0.21 para 0,21%).
    """
    return (
        (1 + serie / 100)
        .rolling(12)
        .apply(np.prod, raw=True) - 1
    ) * 100


def media_movel(serie: pd.Series, janela: int) -> pd.Series:
    return serie.rolling(window=janela).mean()


def base_100(serie: pd.Series, data_base: str = None) -> pd.Series:
    """
    Converte série para índice base 100.
    Se data_base for None, usa o primeiro valor.
    """
    if data_base:
        base = serie.loc[data_base]
    else:
        base = serie.iloc[0]
    return (serie / base) * 100


def normalizar(serie: pd.Series) -> pd.Series:
    return (serie - serie.min()) / (serie.max() - serie.min())
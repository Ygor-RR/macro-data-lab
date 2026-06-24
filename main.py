from src.data_collection.bcb_collector import baixar_ipca, baixar_selic, salvar_raw
from src.transformations.calculos import (
    acumulado_12m,
    media_movel,
    variacao_anual
)
from src.utils.config import PATH_PROCESSED
import pandas as pd


def processar_ipca():
    print("=== IPCA ===")
    ipca = baixar_ipca()
    salvar_raw(ipca, "ipca_mensal")

    serie = ipca["valor"]

    ipca["acum_12m"]  = acumulado_12m(serie)
    ipca["mm3"]       = media_movel(serie, 3)
    ipca["mm6"]       = media_movel(serie, 6)
    ipca["mm12"]      = media_movel(serie, 12)
    ipca["var_anual"] = variacao_anual(serie)

    caminho = f"{PATH_PROCESSED}ipca_processado.csv"
    ipca.to_csv(caminho)
    print(f"IPCA processado salvo em {caminho}")
    print(ipca.tail())


def processar_selic():
    print("\n=== SELIC ===")
    selic = baixar_selic()
    salvar_raw(selic, "selic_meta")

    caminho = f"{PATH_PROCESSED}selic_processada.csv"
    selic.to_csv(caminho)
    print(f"SELIC processada salva em {caminho}")
    print(selic.tail())


if __name__ == "__main__":
    processar_ipca()
    processar_selic()
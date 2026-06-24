from datetime import datetime, timedelta

# Séries do SGS - Banco Central
SGS_SERIES = {
    "selic_meta":    432,
    "selic_diaria":  11,
    "cambio_usd":    1,
    "ipca_mensal":   433,
}

# Datas padrão
DATA_INICIO_MENSAL = "2000-01-01"   # IPCA — sem problema
DATA_INICIO_DIARIO = (datetime.today() - timedelta(days=365*9)).strftime("%Y-%m-%d")   # SELIC diária — máx 10 anos
DATA_FIM    = None  # None = hoje

# Caminhos
PATH_RAW       = "data/raw/"
PATH_PROCESSED = "data/processed/"
PATH_OUTPUTS   = "data/outputs/"
import requests
import pandas as pd


def buscar_dados_bcb_periodo(codigo_serie, nome_moeda, data_inicio, data_fim):
    """
    Consome a API do SGS para um intervalo de datas específico.
    Datas no formato: 'dd/MM/yyyy'
    """
    url = (f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo_serie}/dados"
           f"?formato=json&dataInicial={data_inicio}&dataFinal={data_fim}")

    try:
        response = requests.get(url)
        response.raise_for_status()

        dados = response.json()
        df = pd.DataFrame(dados)

        if not df.empty:
            # Tratamento de tipos
            df['valor'] = df['valor'].astype(float)
            df['data'] = pd.to_datetime(df['data'], dayfirst=True)
            df['moeda'] = nome_moeda
            return df
        else:
            print(f"Aviso: Nenhum dado encontrado para {nome_moeda} no período.")
            return pd.DataFrame()

    except Exception as e:
        print(f"Erro ao buscar {nome_moeda}: {e}")
        return pd.DataFrame()


def main():
    # Séries Temporais (SGS)
    series_moedas = {
        "10813": "Dólar",
        "21619": "Euro",
        "21623": "Libra",
        "21625": "Iene"
    }

    # PERÍODO (2011 a 2013)
    DATA_INICIO = "01/01/2011"
    DATA_FIM = "31/12/2013"

    lista_dfs = []

    print(f"Coletando dados de {DATA_INICIO} até {DATA_FIM}...")

    for codigo, nome in series_moedas.items():
        print(f"Processando: {nome}")
        df_moeda = buscar_dados_bcb_periodo(codigo, nome, DATA_INICIO, DATA_FIM)
        if not df_moeda.empty:
            lista_dfs.append(df_moeda)

    # Consolidação e Exportação
    if lista_dfs:
        df_final = pd.concat(lista_dfs, ignore_index=True)

        # Ordenar por data para facilitar a leitura no Power BI
        df_final = df_final.sort_values(by='data')

        # Exportar para CSV (geralmente mais leve para períodos longos)
        # decimal com virgula
        df_final.to_csv("dados_moedas_2011_2013.csv", index=False, sep=';', decimal=',', encoding='utf-8-sig')

        print(f"\nArquivo 'dados_moedas_2011_2013.csv' gerado com sucesso!")
    else:
        print("Falha na geração do arquivo: Nenhum dado retornado.")


if __name__ == "__main__":
    main()
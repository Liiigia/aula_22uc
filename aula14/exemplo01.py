import pandas as pd  
import polars as pl  
from datetime import datetime
import os
# pip install scipy    # instalamos o scipy
ENDERECO_DADOS = './../DADOS/'


try:
    print('Obtendo os dados!')
    inicio = datetime.now()

    df_bolsa_familia = None

    lista_arquivos = []

    lista_dir_arquivos = os.listdir(ENDERECO_DADOS)         # recebe o conteúdo da pasta dados, devo verificar se todos são csv, pois deve ler somente o csv

    for arquivo in lista_dir_arquivos:
        if arquivo.endswith('.csv'):                        # endswith SÓ VAI PUXAR O QUE TIVER COM .CSV
            lista_arquivos.append(arquivo)

    print(lista_arquivos)

    for arquivo in lista_arquivos:
        print(f'\nProcessando o mês {arquivo}')
        df = pl.read_csv(ENDERECO_DADOS +arquivo, separator=';', encoding='iso-8859-1')   # em separator ou sep informo se é separado por ; / por , vou .

        if df_bolsa_familia is None:     #se os dados em bolsa familia estiver vazio, 
            df_bolsa_familia = df        # guarda o df dentro de bolsa familia
        else:
            df_bolsa_familia = pl.concat([df_bolsa_familia, df])

        print(df)

    del df           # deleta o for após rodar, para evitar ficar travando

    print('Meses concatenados com sucesso')

except Exception as e:
    print(f'Erro ao obter dados: {e}')


# Salvando em arquivo parquet
try:
    print('Iniciando gravação de arquivo parquet...')
    df_bolsa_familia = df_bolsa_familia.with_columns(
        pl.col('VALOR PARCELA')
        .str.replace(',', '.')                              # ação para trocar , por ponto// o cast() faz a conversão
        .cast(pl.Float64)   
    )

    df_bolsa_familia.write_parquet('bolsa_familia.parquet')
    
    print('Arquivo parquet salvo com sucesso')
    fim = datetime.now()
    print(f'Tempo de execução {fim - inicio}')

except Exception as e:
     print(f'Erro')
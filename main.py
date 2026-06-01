import datetime
import random
'''
import datetime (para registrar hora exata)
import random (para facilitar no random)
'''
arquivo_veiculo = "veiculo.txt"
arquivo_abastecimento = "abastecimento.txt"

# CONTROLE DE DADOS, carrega e salva dados:

def controle_de_carregamento():
    veiculo = {}
    try:
        with open (arquivo_veiculo, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha_limpa = linha.split() #retorna espaços removidos
                if not linha_limpa:
                    continue
                # DISTRIBUIÇÃO DE DADOS E CONVERSÃO DE DADOS:
                partes = linha_limpa.split("|")
                if len(partes) == 4:
                    placa = partes[0]
                    modelo = partes[1]
                    km = partes[2]
                    data = partes[3]

                    try:
                        km_numero = float(km)
                    except ValueError:
                        km_numero = 0.0
                    dicionario_veiculos[placa] = [modelo, km_numero, data]
    except FileNotFoundError:
        # Se o arquivo não existir, o sistema começa com o dicionário vazio
        pass
    return dicionario_veiculos

def salva_veiculos(dicionario_veiculos):
    with open(arquivo_veiculo, "w", encoding="utf-8") as arquivo:
        for placa, lista_dados in dicionario_veiculos.items():
            modelo = lista_dados[0]
            quilometragem = lista_dados[1]
            data_registro = lista_dados[2]
            arquivo.write(f"{placa}|{modelo}|{quilometragem}|{data_registro}\n")

def carregar_abastecimento():
    lista_abastecimentos = []
    try:
        with open(arquivo_abastecimento, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha_limpa = linha.strip()
                if not linha_limpa:
                    continue
                
                partes = linha_limpa.split(";")
                if len(partes) == 5:
                    dados_abastecimento = {
                        "placa": partes[0],
                        "data": partes[1],
                        "litros": float(partes[2]),
                        "custo": float(partes[3]),
                        "km": float(partes[4])
                    }
                    lista_abastecimentos.append(dados_abastecimento)
    except FileNotFoundError:
        pass
    return lista_abastecimentos

def salvar_abastecimentos(lista_abastecimentos):
    with open(ARQ_ABASTECIMENTOS, "w", encoding="utf-8") as arquivo:
        for abastecimento in lista_abastecimentos:
            arquivo.write(
                f"{abastecimento['placa']};"
                f"{abastecimento['data']};"
                f"{abastecimento['litros']};"
                f"{abastecimento['custo']};"
                f"{abastecimento['km']}\n"
            )
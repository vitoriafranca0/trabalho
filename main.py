import datetime
import random

ARQUIVO_VEICULO = "veiculo.txt"
ARQUIVO_ABASTECIMENTO = "abastecimento.txt"

# LEITURA E ESCRITA DE DADOS:---------------------------------------------------------------
def carregar_veiculos():
    veiculos = {}
    try:
        with open(ARQUIVO_VEICULO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if linha == "":
                    continue

                partes = linha.split("|")
                if len(partes) != 4:
                    continue

                placa = partes[0]
                modelo = partes[1]
                try:
                    km = float(partes[2])
                except ValueError:
                    km = 0.0
                data = partes[3]

                veiculos[placa] = {
                    "modelo": modelo,
                    "km": km,
                    "data": data
                }
    except FileNotFoundError:
        pass
    return veiculos

def carregar_abastecimento():
    abastecimento = []
    try:
        with open(ARQUIVO_ABASTECIMENTO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if linha == "":
                    continue

                partes = linha.split(";")
                if len(partes) != 5:
                    continue

                try:
                    litros = float(partes[2])
                    custo = float(partes[3])
                    km = float(partes[4])
                except ValueError:
                    continue

                abastecimentos.append({
                    "placa": partes[0],
                    "data": partes[1],
                    "litros": litros,
                    "custo": custo,
                    "km": km
                })
    except FileNotFoundError:
        pass
    return abastecimentos
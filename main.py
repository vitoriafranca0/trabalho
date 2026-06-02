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

def salvar_veiculos(veiculos):
    with open(ARQUIVO_VEICULO, "w", encoding="utf-8") as arquivo:
        for placa, dados in veiculos.items():
            arquivo.write(
                f"{placa}|{dados['modelo']}|{dados['km']}|{dados['data']}\n"
                )


def carregar_abastecimento():
    abastecimentos = []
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

    
def salvar_abastecimento(abastecimento):
    with open(ARQUIVO_ABASTECIMENTO, "w", encoding="utf-8") as arquivo:
        for ab in abastecimentos:
            arquivo.write(
                f"{ab['placa']};{ab['data']};{ab['litros']};{ab['custo']};{ab['km']}\n"
                )

# CADASTRAMENTO, LISTAR, ATUALIZAR E DELETAR (GRUD): -----------------------------------------------

def cadastrar_veiculo(veiculos):
    print("\n///////////// CADASTRAR VEÍCULO /////////////")

    placa = input("Placa: ").strip().upper()
    if placa == "":
        print("Placa inválida.")
        return

    if placa in veiculos:
        print("Já existe um veículo cadastrado com essa placa.")
        return
    
    modelo = input("Modelo: ").strip()
    if modelo == "":
        print("Modelo inválido.")
        return
    
    try:
        km = float(input("Quilometragem inicial: "))
        if km < 0:
            print("A quilometragem não pode ser negativa.")
            return
    except ValueError:
        print ("Quilometragem inválida")
        return

    data = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    # ESSE COMANDO RESGATA A HORA EXATA E RETOMA NO FORMARTO DESEJADO

    veiculos[placa] = {
        "Modelo": modelo,
        "km": km, 
        "data": data
    }
    salvar_veiculos(veiculos)
    print("Veículo cadastrado com sucesso!")
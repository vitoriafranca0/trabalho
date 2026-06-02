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

    
def salvar_abastecimento(abastecimentos):
    with open(ARQUIVO_ABASTECIMENTO, "w", encoding="utf-8") as arquivo:
        for ab in abastecimentos:
            arquivo.write(
                f"{ab['placa']};{ab['data']};{ab['litros']};{ab['custo']};{ab['km']}\n"
                )

def obter_abastecimentos_da_placa(abastecimentos, placa):
    filtrados = []

    for ab in abastecimentos:
        if ab["placa"] == placa:
            filtrados.append(ab)
    return filtrados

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
        "modelo": modelo,
        "km": km, 
        "data": data
    }
    salvar_veiculos(veiculos)
    print("Veículo cadastrado com sucesso!")

def listar_veiculos(veiculos, abastecimentos):
    print("\n///////////// LISTA DE VEÍCULOS /////////////")

    if len(veiculos) == 0:
        print("Nenhum veículo cadastrado.")
        return
    
    for placa, dados in veiculos.items():
        modelo = dados["modelo"]
        km = dados["km"]
        data = dados["data"]

        total_litros = 0.0
        total_km = 0.0
        lista_veiculo = obter_abastecimentos_da_placa(abastecimentos, placa)
        
        if len(lista_veiculo) >= 2:
            km_inicial = lista_veiculo[0]["km"]
            km_final = lista_veiculo[0]["km"]

        for ab in lista_veiculo:
            if ab["km"] < km_inicial:
                km_inicial = ab["km"]

            if ab["km"] > km_final:
                km_final = ab["km"]

        consumo = 0.0
        if total_litros > 0:
            consumo = total_km / total_litros

        print(f"Placa: {placa}")
        print(f"Modelo: {modelo}")
        print(f"KM atual: {km:.0f}")
        print(f"Cadastro: {data}") 

        if consumo > 0:
            print(f"Consumo médio: {consumo:.2f} km/l")
        else:
            print("Consumo médio: sem dados suficientes")

        if km > 20000:
            print("Alerta: revisão urgente.")
        elif km > 10000:
            print("Alerta: revisão preventiva.")

        if random.random() < 0.1:
            print("Aviso: sensor de óleo com falha simulada.")

        print("-" * 40)

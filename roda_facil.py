class Carro():
    def __init__(self, modelo, marca, ano, km = 0):
        self.modelo = modelo
        self.marca = marca
        self.ano = ano
        self.km = km

    def mostrar_informacoes(self):
        print(f' > Modelo: {self.modelo}\n'
              f' > Marca: {self.marca}\n'
              f' > Ano: {self.ano}\n'
              f' > Km: {self.km}')

    def realizar_viagem(self, km):
        print(f'\n Viagem com o veículo do modelo {self.modelo} e marca {self.marca} de {km}km realizada!')
        self.km += km
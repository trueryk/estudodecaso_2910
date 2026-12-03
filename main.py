from roda_facil import Carro
if __name__ == "__main__":
    carro1 = Carro('Strada','Fiat', '2019')
    carro2 = Carro('Honda', 'Hyunday', '2020',90)

    print(' * Carro 1\n')
    carro1.mostrar_informacoes()
    print('\n * Carro 2\n')
    carro2.mostrar_informacoes()
    carro1.realizar_viagem(100)
    print(' * Carro 1\n')
    carro1.mostrar_informacoes()
    print('\n * Carro 2\n')
    carro2.mostrar_informacoes()
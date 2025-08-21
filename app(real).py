import os
import time
from classes import *
from funct import *
animais = []
cho = 0

os.system('cls')
login()
while True:
    os.system('cls')
    print("Escolha sua opção:\n1 - Cadastro de Animais\n2 - Listar todos os animais da base de dados\n3 - Visualizar Cadastro de Animais e seus IDs")
    cho=int(input("\nEscolha sua opção\n---> "))
    if cho == 1:
        an=input("\nQual a raça do animal? (Gato, Cachorro, Coelho)\n---> ")



        if an.lower() == 'gato': # Nome, Peso, Raça, Cor, Idade
            nom=input("\nInsira o nome do novo gato\n---> ")
            pes=int(input("\nInsira o peso (em Kg) do novo gato\n---> "))
            rac=input("\nInsira a raça do novo gato\n---> ")
            co=input("\nInsira a cor do novo gato\n---> ")
            ida=int(input("\nInsira a idade (em Anos) do novo gato\n---> "))
            animais.append(Gato(nom.upper(), pes, rac.upper(), co.upper(), ida))
            os.system('pause')
            os.system('cls')
            print("Novo Gato:")
            print(f'Nome: {animais[-1].getNome()}')
            print(f'Peso: {animais[-1].getPeso()}')
            print(f'Raça: {animais[-1].getRaça()}')
            print(f'Cor: {animais[-1].getCor()}')
            print(f'Idade: {animais[-1].getIdade()}')
            os.system('pause')
            os.system('cls')




        elif an.lower() == 'cachorro':
            nom=input("\nInsira o nome do novo cachorro\n---> ")
            pes=int(input("\nInsira o peso (em Kg) do novo cachorro\n---> "))
            rac=input("\nInsira a raça do novo cachorro\n---> ")
            co=input("\nInsira a cor do novo cachorro\n---> ")
            ida=int(input("\nInsira a idade (em Anos) do novo cachorro\n---> "))
            animais.append(Cachorro(nom.upper(), pes, rac.upper(), co.upper(), ida))
            os.system('pause')
            os.system('cls')
            print("Novo Cachorro:")
            print(f'Nome: {animais[-1].getNome()}')
            print(f'Peso: {animais[-1].getPeso()} Kg')
            print(f'Raça: {animais[-1].getRaça()}')
            print(f'Cor: {animais[-1].getCor()}')
            print(f'Idade: {animais[-1].getIdade()} Anos de Idade')
            os.system('pause')
            os.system('cls')


        elif an.lower() == 'coelho':
            nom=input("\nInsira o nome do novo coelho\n---> ")
            pes=int(input("\nInsira o peso (em Kg) do novo coelho\n---> "))
            rac=input("\nInsira a raça do novo coelho\n---> ")
            co=input("\nInsira a cor do novo coelho\n---> ")
            ida=int(input("\nInsira a idade (em Anos) do novo coelho\n---> "))
            animais.append(Coelho(nom.upper(), pes, rac.upper(), co.upper(), ida))
            os.system('pause')
            os.system('cls')
            print("Novo Coelho:")
            print(f'Nome: {animais[-1].getNome()}')
            print(f'Peso: {animais[-1].getPeso()} Kg')
            print(f'Raça: {animais[-1].getRaça()}')
            print(f'Cor: {animais[-1].getCor()}')
            print(f'Idade: {animais[-1].getIdade()} Anos de Idade')
            os.system('pause')
            os.system('cls')
        else:
            print("\nNenhum animal selecionado, voltando ao menu...")
            os.system('pause')


    if cho == 2:
        for i, a in enumerate(animais):
            print(f"\nID: [{i}] | ESPÉCIE: {animais[i].getEspecie()}")  
            time.sleep(0.1)          
            print(f'Nome: {animais[i].getNome()}')
            time.sleep(0.1)          
            print(f'Peso: {animais[i].getPeso()}')
            time.sleep(0.1)
            print(f'Raça: {animais[i].getRaça()}')
            time.sleep(0.1)
            print(f'Cor: {animais[i].getCor()}')
            time.sleep(0.1)
            print(f'Idade: {animais[i].getIdade()}')
            time.sleep(0.1)
        print('')
        os.system('pause')

    if cho == 3:
        for i, a in enumerate(animais):
            time.sleep(0.2)
            print(f"[{i}] {a.getNome()} - {a.getEspecie()}")

        os.system('pause')

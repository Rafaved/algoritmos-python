"""
Arquivo: 28_for_divisores_e_primo_range.py

Desafio 12 (Bloco 3 - FOR com range()): Mapeador de Divisores e Verificador de Número Primo
Objetivo: Receber um número inteiro positivo, percorrer todos os possíveis divisores de 1 até ele usando range(), listar quais dividem o número de forma exata e determinar se ele é um número primo.

Regras de Negócio:
1. O sistema deve solicitar ao usuário um número inteiro.
2. Validação de entrada (exibir a mensagem e encerrar caso falhe):
   - Se o número for menor ou igual a 1: "Valor inválido: informe um número inteiro maior que 1."
3. Percorrendo de 1 até o número informado com um laço FOR e range(), o sistema deve:
   - Verificar se o número informado é divisível pelo valor atual do laço (resto da divisão igual a 0).
   - Sempre que for um divisor:
     - Exibir o divisor encontrado na tela (um por linha ou como preferir).
     - Contabilizar quantos divisores foram encontrados ao todo.
     - Acumular a soma de todos os divisores encontrados.
4. Ao final da varredura, o sistema deve exibir:
   - A quantidade total de divisores encontrados.
   - A soma total dos divisores.
   - A classificação do número:
     - Se tiver exatamente 2 divisores (apenas 1 e ele mesmo): "Classificação: É um número primo!"
     - Caso contrário: "Classificação: Não é um número primo."
"""

numero_inteiro = int(input("Digite um número inteiro: "))
contador_divisores = 0
acumulador_divisores = 0

if numero_inteiro <= 1:
    print("Valor inválido: informe um número inteiro maior que 1.")
else:
    for i in range(1, numero_inteiro + 1, 1):
        if numero_inteiro % i == 0:
            print(f"{i}")
            contador_divisores += 1
            acumulador_divisores += i
    print(  
          f"A quantidade total de divisores encontrados foi de: {contador_divisores}\n"
          f"A soma total de divisores foi de: {acumulador_divisores}\n"
         )
    if contador_divisores == 2:
        print("Classificação: É um número primo!")
    else:
        print("Classificação: Não é um número primo.")



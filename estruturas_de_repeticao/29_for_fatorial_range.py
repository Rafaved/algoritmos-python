"""
Arquivo: 29_for_fatorial_range.py

Desafio 13 (Bloco 3 - FOR com range()): Calculadora de Fatorial e Auditoria de Produto
Objetivo: Receber um número inteiro não negativo, calcular o seu fatorial (n!) usando um laço FOR e range(), exibir a multiplicação passo a passo e apresentar o resultado final com uma classificação.

Regras de Negócio:
1. O sistema deve solicitar ao usuário um número inteiro.
2. Validação de entrada (exibir a mensagem e encerrar caso falhe):
   - Se o número for menor que 0: "Valor inválido: não existe fatorial de número negativo."
3. Para calcular o fatorial:
   - Lembrete matemático: 0! = 1 e 1! = 1.
   - Para números maiores ou iguais a 2, o fatorial é o produto de todos os inteiros de n até 1 (ex.: 5! = 5 x 4 x 3 x 2 x 1 = 120).
   - Usando um laço FOR com range(), percorra a sequência multiplicando cada valor por um acumulador e exiba o progresso parcial a cada volta (ex.: "Passo 1: ...").
4. Ao final, o sistema deve exibir:
   - O número informado e o resultado final do fatorial (ex.: "5! = 120").
   - A quantidade de multiplicações realizadas (ou quantos passos o laço executou).
   - A classificação do resultado:
     - Maior que 100.000: "Classificação: Fatorial gigante."
     - Entre 1.000 e 100.000: "Classificação: Fatorial grande."
     - Menor que 1.000: "Classificação: Fatorial pequeno."
"""

numero_inteiro = int(input("Digite um número inteiro: "))
fatorial = 1
passo = 0

if numero_inteiro < 0:
    print("Valor inválido: não existe fatorial de número negativo.")
else:
    for i in range(numero_inteiro, 0 , -1):
        fatorial *= i
        passo += 1
        print(f"Passo {passo}: multiplicando por {i} -> parcial = {fatorial}")
    print(
          f"O número informado é {numero_inteiro}! = {fatorial}\n"
          f"A quantidade de multiplicações realizadas foi de: {passo}\n"
         )
    if fatorial > 100000:
        print("Classificação: Fatorial gigante.")
    elif fatorial > 1000:
        print("Classificação: Fatorial grande.")
    else:
        print("Classificação: Fatorial pequeno.")

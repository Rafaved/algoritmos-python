"""
Arquivo: 25_for_analisador_intervalo_range.py

Desafio 09 (Bloco 3 - FOR com range()): Analisador de Intervalo Numérico
Objetivo: Receber um número inicial e um número final, percorrer todo esse intervalo (inclusive os extremos) usando range() e gerar um relatório estatístico dos números encontrados.

Regras de Negócio:
1. O sistema deve solicitar ao usuário dois números inteiros:
   - O valor inicial do intervalo.
   - O valor final do intervalo.
2. Caso o valor inicial seja maior que o valor final, o sistema deve exibir "Intervalo inválido: o número inicial não pode ser maior que o final." e encerrar.
3. Percorrendo cada número do intervalo com um laço FOR e range() (lembrando que o range() não inclui o último número automaticamente), o sistema deve:
   - Contabilizar quantos números ao todo foram analisados.
   - Acumular a soma total de todos os números do intervalo.
   - Separar e contar quantos são pares e quantos são ímpares.
   - Contar quantos números são múltiplos de 3.
4. Ao final da varredura, o sistema deve exibir:
   - O intervalo analisado (de X até Y) e o total de números verificados.
   - A soma total e a média aritmética do intervalo (com 2 casas decimais).
   - A quantidade de números pares, ímpares e múltiplos de 3.
   - A classificação do tamanho do intervalo:
     * Mais de 50 números: "Classificação: Intervalo grande."
     * De 11 a 50 números: "Classificação: Intervalo médio."
     * Até 10 números: "Classificação: Intervalo curto."
"""

valor_inicial = int(input("Digite o valor inicial do intervalo abaixo:\n"))
valor_final = int(input("Digite o valor final do intervalo abaixo:\n"))
numeros_analisados = 0
soma_total = 0
par = 0
impar = 0
multiplo_3 = 0
media = 0
classificacao = ""

if valor_final < valor_inicial:
    print("Intervalo inválido: o número inicial não pode ser maior que o final.")
else:
    for i in range(valor_inicial, valor_final+1,1):
        numeros_analisados += 1
        soma_total += i
        if i % 2 == 0:
            par += 1
        else:
            impar += 1
        if i % 3 == 0:
            multiplo_3 += 1
    media = soma_total / numeros_analisados
    if numeros_analisados > 50:
        classificacao = "Classificação: Intervalo grande."
    elif numeros_analisados >= 11:
        classificacao = "Classificação: Intervalo médio."
    else:
        classificacao = "Classificação: Intervalo curto."
    print(
        f"O intervalo analisado foi de {valor_inicial} até {valor_final}\n"
        f"O total de números verificados foi de: {numeros_analisados}\n"
        f"Soma total é de: {soma_total}\n"
        f"A média aritmética é de: {media:.2f}\n"
        f"Números pares: {par}\n"
        f"Número ímpar: {impar}\n"
        f"Número múltiplo de 3: {multiplo_3}\n"
        f"{classificacao}"
    )
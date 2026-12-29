"""
Arquivo: 27_for_contagem_regressiva_range.py

Desafio 11 (Bloco 3 - FOR com range() Regressivo): Simulador de Contagem Regressiva e Auditoria
Objetivo: Receber um número inicial (maior), um número final (menor) e um passo positivo, realizando uma contagem regressiva até o limite informado usando range() com passo negativo e exibindo um resumo da operação.

Regras de Negócio:
1. O sistema deve solicitar ao usuário três números inteiros:
   - O número inicial da contagem (ponto de partida).
   - O número final da contagem (ponto de chegada).
   - O passo da redução (informado como número positivo, ex: 2 para descer de 2 em 2).
2. Validações de entrada (exibir a mensagem e encerrar caso falhe):
   - Se o passo for menor ou igual a 0: "Passo inválido: informe um valor positivo maior que zero."
   - Se o número inicial for menor que o final: "Intervalo inválido: na contagem regressiva, o número inicial não pode ser menor que o final."
3. Percorrendo a sequência em ordem decrescente com um laço FOR e range(), o sistema deve:
   - Exibir cada número da contagem regressiva (um por linha).
   - Contabilizar quantos passos (números) foram exibidos ao todo.
   - Acumular a soma de todos os números exibidos na contagem.
   - Contar quantos números exibidos são pares e quantos são múltiplos de 5.
4. Ao final da contagem, o sistema deve exibir:
   - A mensagem "Contagem regressiva finalizada!"
   - O total de números exibidos.
   - A soma total dos números exibidos.
   - A quantidade de números pares e de múltiplos de 5 encontrados.
"""

numero_inicial = int(input("Digite o número que será o ponto de partida: "))
numero_final = int(input("Digite o número que será o ponto de chegada: "))
passo_reducao = int(input("Digite o número que será o de contagem regressiva: "))
qtd_exibidos = 0
contagem_soma = 0
par = 0
multiplo_5 = 0

if passo_reducao <= 0:
    print("Passo inválido: informe um valor positivo maior que zero.")
elif numero_inicial < numero_final:
    print("Intervalo inválido: na contagem regressiva, o número inicial não pode ser menor que o final.")
else:
    for i in range(numero_inicial, numero_final - 1, -passo_reducao):
        print(f"{i}")
        qtd_exibidos += 1
        contagem_soma += i
        if i % 2 == 0:
            par += 1
        if i % 5 == 0:
            multiplo_5 += 1
    print(
        f"\nContagem regressiva finalizada!\n"
        f"O total de números exibidos foi de: {qtd_exibidos}\n"
        f"A soma total dos números exibidos foi de: {contagem_soma}\n"
        f"A quantidade de números pares foi de: {par}\n"
        f"A quantida de números múltiplos de 5 foi de: {multiplo_5}\n"
        )



"""
Arquivo: 26_for_tabuada_personalizada_range.py

Desafio 10 (Bloco 3 - FOR com range() e Passo Personalizado): Gerador de Tabuada Personalizada e Auditoria
Objetivo: Receber um número base, um multiplicador inicial, um multiplicador final e o passo (salto) entre eles, gerando a tabuada apenas dentro dessa faixa e calculando estatísticas sobre os resultados.

Regras de Negócio:
1. O sistema deve solicitar ao usuário quatro números inteiros:
   - O número base da tabuada.
   - O multiplicador inicial.
   - O multiplicador final.
   - O passo (de quanto em quanto o multiplicador vai avançar).
2. Validações de entrada (exibir a mensagem e encerrar caso falhe):
   - Se o passo for menor ou igual a 0: "Passo inválido: o valor do passo deve ser maior que zero."
   - Se o multiplicador inicial for maior que o final: "Intervalo inválido: o multiplicador inicial não pode ser maior que o final."
3. Percorrendo os multiplicadores com um laço FOR e range(inicio, fim + 1, passo), o sistema deve:
   - Calcular o resultado da multiplicação (base * multiplicador).
   - Exibir a linha da tabuada no formato: "{base} x {multiplicador} = {resultado}".
   - Contabilizar quantas linhas (operações) foram geradas.
   - Acumular a soma de todos os resultados gerados.
   - Contar quantos resultados são pares e quantos são ímpares.
   - Contar quantos resultados são maiores que 100.
4. Ao final da varredura, o sistema deve exibir:
   - A quantidade total de operações realizadas.
   - A soma total de todos os resultados.
   - A quantidade de resultados pares, ímpares e maiores que 100.
"""

numero_base = int(input("Digite o número base da tabuada: "))
multiplicador_inicial = int(input("Digite o multiplicador inicial: "))
multiplicador_final = int(input("Digite o multiplicador final: "))
passo = int(input("Digite de quanto em quanto o multiplicador vai avançar: "))
resultado = 0
quantidade_operacoes = 0
soma_resultados = 0
par = 0
impar = 0
resultado_maior_100 = 0

if passo <= 0:
    print("Passo inválido: o valor do passo deve ser maior que zero.")
elif multiplicador_inicial  > multiplicador_final:
    print("Intervalo inválido: o multiplicador inicial não pode ser maior que o final.")
else:
    for i in range(multiplicador_inicial,multiplicador_final + 1,passo):
        resultado = numero_base * i
        quantidade_operacoes += 1
        soma_resultados += resultado
        print(f"{numero_base} X {i} = {resultado}")
        if resultado % 2 == 0:
            par += 1
        else:
            impar += 1
        if resultado > 100:
            resultado_maior_100 += 1
    print(
        f"A quantidade de operações realizadas: {quantidade_operacoes}\n"
        f"A soma total dos resultados: {soma_resultados}\n"
        f"Quantidade de resultados pares: {par}\n"
        f"Quantidade de resultados ímpares: {impar}\n"
        f"Quantidade de resultados maior que 100: {resultado_maior_100}\n"
        )




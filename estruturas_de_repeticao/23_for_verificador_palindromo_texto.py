"""
Arquivo: 23_for_verificador_palindromo_texto.py

Desafio 07 (Bloco 2 - FOR sobre Strings com Inversão e Comparação): Verificador de Palíndromo e Auditoria de Texto
Objetivo: Receber uma palavra ou frase, limpar espaços e pontuações, construir a versão invertida usando o próprio laço FOR e verificar se ela é um palíndromo (lê-se igual de trás para frente).

Regras de Negócio:
1. O sistema deve solicitar ao usuário que digite uma palavra ou frase para análise.
2. Caso a entrada esteja vazia (0 caracteres), o sistema deve exibir "Entrada vazia: nenhum texto informado." e encerrar.
3. Percorrendo cada caractere da entrada com um laço FOR, o sistema deve:
   - Se o caractere for uma letra ou número, convertê-lo para minúsculo e:
     * Concatená-lo ao final de uma string com o texto limpo.
     * Concatená-lo no início de uma string invertida (para ir montando o texto de trás para frente dentro do laço).
     * Contabilizar se ele é uma vogal ("aeiou"), uma consoante ou um dígito numérico.
   - Caso contrário (espaços, pontos, vírgulas, hífens ou símbolos), contabilizar em um contador de caracteres ignorados.
4. Ao final da varredura, o sistema deve exibir:
   - O texto limpo e o texto invertido.
   - A quantidade de vogais, consoantes, dígitos e caracteres ignorados.
   - O resultado final:
     * Se o texto limpo tiver pelo menos 1 caractere e for igual ao texto invertido: "Resultado: É um palíndromo!"
     * Caso contrário: "Resultado: Não é um palíndromo."
"""

recebinte_de_palavra = input("Digite uma frase ou palavra para análise:")
texto_limpo = ""
invertida = ""
vogal = 0
numerico = 0
consoantes = 0
ignorados = 0

if not recebinte_de_palavra:
    print("Entrada vazia: nenhum texto informado.")
else:
    for caractere in recebinte_de_palavra:
        if caractere.isalnum():
            caractere = caractere.lower()
            texto_limpo += caractere
            invertida = caractere + invertida
            if caractere in "aeiou":
                vogal+=1
            elif caractere.isdigit():
                numerico+=1
            else:
                consoantes+=1
        else:
            ignorados+=1
    print(f"Texto limpo é {texto_limpo}\nTexto invertido {invertida}\nVogais {vogal}\nConsoante {consoantes}\nDigitos númericos {numerico}\nCaracteres ignorados {ignorados}")
    if len(texto_limpo) >= 1 and texto_limpo == invertida:
        print("É um palíndromo!!!")
    else:
        print("Não é um palíndromo!!!")

"""
Arquivo: 22_for_extrator_limpeza_documento.py

Desafio 06 (Bloco 2 - FOR sobre Strings com Acumulação de Texto): Sanitizador de Documentos
Objetivo: Receber uma entrada textual bruta contendo um número de documento misturado com pontos, traços, barras ou letras, extrair apenas os dígitos numéricos e classificar o documento.

Regras de Negócio:
1. O sistema deve solicitar ao usuário que digite o documento bruto (ex: "CPF: 123.456.789-00" ou "12.345.678/0001-99").
2. Caso a entrada esteja vazia (0 caracteres), o sistema deve exibir "Entrada vazia: nenhum dado informado." e encerrar.
3. Percorrendo cada caractere da entrada com um laço FOR, o sistema deve:
   - Se o caractere for um dígito numérico, concatená-lo em uma nova string contendo apenas os números limpos e somar seu valor numérico inteiro a um acumulador de soma dos dígitos.
   - Caso contrário (pontos, traços, barras, letras ou espaços), contabilizar em um contador de caracteres descartados.
4. Ao final da varredura, o sistema deve exibir:
   - O documento limpo (apenas números) e a quantidade total de dígitos extraídos.
   - A quantidade de caracteres descartados na limpeza.
   - A soma matemática de todos os dígitos extraídos.
   - A classificação do documento:
     * Exatamente 11 dígitos: "Classificação: CPF válido em formato numérico."
     * Exatamente 14 dígitos: "Classificação: CNPJ válido em formato numérico."
     * Qualquer outra quantidade: "Classificação: Documento inválido (quantidade de dígitos incompatível)."
"""

cpf = input("Digite seu documento bruto. EX: (CPF 123.456.789-00 ou 12.345.678/0001-99): ")
texto_limpo = ""
acumulador = 0
caracteres_descartados = 0
contagem_identificador = 0

if not cpf:
    print("Entrada vazia: nenhum dado informado.")
else:
    for caractere in cpf:
        if caractere.isdigit():
            texto_limpo += caractere
            contagem_identificador +=1
            
            acumulador += int(caractere)
        else:
            caracteres_descartados += 1
    if contagem_identificador == 11:
        print(f"\nA quantidade de números é de {contagem_identificador} números\nA quantidade de caracteres descartados foi de {caracteres_descartados} descartados\nA soma matemática de todos os digitos foi de {acumulador}\nClassificação: CPF {texto_limpo} válido em formato numérico.\n")
    elif contagem_identificador == 14:
        print(f"\nA quantidade de números é de {contagem_identificador} números\nA quantidade de caracteres descartados foi de {caracteres_descartados} descartados\nA soma matemática de todos os digitos foi de {acumulador}\nClassificação: CNPJ {texto_limpo} válido em formato numérico.\n")
    else:
        print(f"\nA quantidade de números é de {contagem_identificador} números\nA quantidade de caracteres descartados foi de {caracteres_descartados} descartados\nA soma matemática de todos os digitos foi de {acumulador}\nClassificação: Documento inválido {texto_limpo} (quantidade de dígitos incompatível).\n")
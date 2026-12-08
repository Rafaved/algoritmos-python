"""
Arquivo: 21_for_validador_politica_senha.py

Desafio 05 (Bloco 2 - FOR sobre Strings): Auditoria de Política de Senhas
Objetivo: Analisar uma senha digitada pelo usuário, percorrendo caractere por caractere para verificar se ela atende aos critérios mínimos de segurança corporativa.

Regras de Negócio:
1. O sistema deve solicitar ao usuário que digite uma senha para análise.
2. Caso a senha possua menos de 8 caracteres, o sistema deve exibir "Senha inválida: mínimo de 8 caracteres." e encerrar.
3. Percorrendo cada caractere da senha com um laço FOR, o sistema deve contabilizar:
   - Quantidade de letras maiúsculas.
   - Quantidade de letras minúsculas.
   - Quantidade de dígitos numéricos.
   - Quantidade de caracteres especiais (qualquer caractere que não seja letra nem número e não seja espaço em branco).
   - Quantidade de espaços em branco (que são proibidos na senha).
4. Ao final da varredura, o sistema deve exibir:
   - O resumo numérico de cada categoria encontrada (maiúsculas, minúsculas, números, especiais e espaços).
   - O status final de aprovação: "Senha APROVADA na política de segurança." apenas se tiver 0 espaços em branco e pelo menos 1 maiúscula, 1 minúscula, 1 número e 1 caractere especial; caso contrário, exibir "Senha REPROVADA na política de segurança.".
"""

senha_analise = input("Digite uma senha com no minímo 8 caracteres:\n ")
letra_minuscula = 0
letra_maiuscula = 0
qtd_numeros = 0
qtd_especiais = 0
qtd_espacos = 0
if len(senha_analise) < 8:
    print("Senha inválida: mínimo de 8 caracteres.")
else:
    for caractere in senha_analise:
        if caractere.isupper():
            letra_maiuscula+=1
        elif caractere.islower():
            letra_minuscula+=1
        elif caractere.isdigit():
            qtd_numeros+=1
        elif caractere.isspace():
            qtd_espacos+=1
        else:
            qtd_especiais+=1
    print(f"Agora o resumo da sua senha:\n caracteres minúsculas = {letra_minuscula}\nCaracteres maiúsculo = {letra_maiuscula}\nCaracteres numéricos = {qtd_numeros}\n Caracteres especiais = {qtd_especiais}\nCaracteres vazios = {qtd_espacos}")
    if qtd_espacos > 0 or letra_maiuscula < 1 or letra_minuscula < 1 or qtd_especiais < 1 or qtd_numeros < 1:
        print("\nSenha REPROVADA")
    else:
        print("\nSenha APROVADA na política de segurança.")
    
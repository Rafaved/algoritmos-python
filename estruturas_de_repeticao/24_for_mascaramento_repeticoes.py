"""
Arquivo: 24_for_mascaramento_repeticoes.py

Desafio 08 (Bloco 2 - FOR sobre Strings com Transformação e Estado Anterior): Mascaramento de Dados (LGPD) e Detector de Repetições
Objetivo: Percorrer uma mensagem de texto, ocultar todos os dígitos numéricos substituindo-os por "*" para proteger dados sensíveis e detectar caracteres repetidos em sequência.

Regras de Negócio:
1. O sistema deve solicitar ao usuário que digite uma mensagem ou registro de atendimento (ex: "Contato: 1198877-6655 - Pedido 402").
2. Caso a entrada esteja vazia (0 caracteres), o sistema deve exibir "Entrada vazia: nenhuma mensagem informada." e encerrar.
3. Percorrendo cada caractere da mensagem com um laço FOR, o sistema deve:
   - Se o caractere for um dígito numérico, adicionar "*" à nova string mascarada e somar +1 no contador de dígitos ocultados.
   - Caso contrário (letras, espaços, pontuações ou símbolos), manter o caractere original na nova string mascarada.
   - A partir do 2º caractere em diante, verificar se o caractere atual é idêntico ao caractere imediatamente anterior (ex: "88" ou "aa") e contabilizar quantas repetições consecutivas ocorreram.
4. Ao final da varredura, o sistema deve exibir:
   - A mensagem mascarada.
   - A quantidade total de dígitos ocultados.
   - A quantidade de repetições consecutivas detectadas.
   - O status de privacidade:
     * Se 4 ou mais dígitos tiverem sido ocultados: "Status: Dados sensíveis detectados e mascarados."
     * Caso contrário: "Status: Nenhum volume crítico de dados numéricos."
"""

mensagem = input("Digite o seu contato e pedido Ex: Contato: 1198877-6655 - Pedido 402:\n")
mensagem_limpa = ""
contador_digito_oculto = 0
contador = 0
caractere_anterior = ""
caracteres_repetitivos = 0

if mensagem == "":
    print("Entrada vazia: nenhuma mensagem informada.")
else:
   for caractere in mensagem:
      contador += 1
      caractere_anterior = caractere
      if caractere.isdigit():
         mensagem_limpa += "*"
         contador_digito_oculto +=1
      else:              
         mensagem_limpa += caractere
      if contador > 1 and caractere == caractere_anterior:
         caracteres_repetitivos += 1
   print(f"A mensagem mascarada ficou: {mensagem_limpa}\nQuantidade total de dígitos ocultos: {contador_digito_oculto}\nRepetições consecutivas detectadas: {caracteres_repetitivos}")
   if caracteres_repetitivos >= 4:
      print("Status: Dados sensíveis detectados e mascarados.")
   else:
      print("Status: Nenhum volume crítico de dados numéricos.")
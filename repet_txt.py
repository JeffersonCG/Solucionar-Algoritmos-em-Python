#  Agora vamos solicitar uma string e um número inteiro como entrada. Depois teremos que retornar a string repetida o número de vezes informado.
# Solicitando a string e o número inteiro do usuário
texto = input("Digite uma string: ")
vezes = int(input("Digite um número inteiro: "))
# Repetindo a string o número de vezes informado
resultado = texto * vezes
# Exibindo o resultado para o usuário   
print("O resultado da repetição é: " + (texto + " ") * vezes)

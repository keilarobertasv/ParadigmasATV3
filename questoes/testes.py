from funcoes import contarDigitos, fatorial, fibonacci, inverterString, linhaComMaiorSoma, maiorValor, matrizTransposta, mediaDosElementos, multiplicacaoEscalar, potencia, somaDeUmAteN, somaDiagonalPrincipal, somaDosDigitos, somaTodos, matrizTransposta, verificaMatrizIdentidade, somaDeMatrizes, elementosMaioresQueValor, verificarPalindromo

#Testes - Lista de exercícios - Matrizes e recursão

#Teste questão 1

matriz1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
resultado1 = somaTodos(matriz1)            
print(resultado1)  #Esperado: 45


#Teste questão 2

matriz2 = [[-1, -2, -3], [-4, -5, -6], [-7, -8, -9]]
resultado2 = maiorValor(matriz2)
print(resultado2)  #Esperado: -1

matriz3 = [[10, 20, 30], [5, 15, 25], [1, 2, 3]]
resultado3 = maiorValor(matriz3)    
print(resultado3)  #Esperado: 30

#Teste questão 3

matriz4 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
resultado4 = somaDiagonalPrincipal(matriz4)
print(resultado4)  #Esperado: 15

#Teste questão 4
matriz5 = [[1, 2, 3], [4, 5, 6]]
print(matrizTransposta(matriz5)) #Esperado: [[1, 4], [2, 5], [3, 6]]


#Teste questão 5
matriz6 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
resultado6 = multiplicacaoEscalar(matriz6, 2)
print(resultado6)  #Esperado: [[2, 4, 6], [8, 10, 12], [14, 16, 18]]

#Teste questão 6
matriz7 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
resultado7 = verificaMatrizIdentidade(matriz7)
print(resultado7)  #Esperado: True

matriz8 = [[1, 0, 0], [0, 1, 0], [0, 0, 0]]
resultado8 = verificaMatrizIdentidade(matriz8)
print(resultado8)  #Esperado: False

#Teste questão 7
matriz9 = [[1, 2], [3, 4]]
matriz10 = [[5, 6], [7, 8]]
resultado9 = somaDeMatrizes(matriz9, matriz10)
print(resultado9)  #Esperado: [[6, 8], [10, 12]]

#Teste questão 8

matriz11 = [[1, 2], [3, 4]]
resultado11 = elementosMaioresQueValor(matriz11, 2)
print(resultado11)  #Esperado: [3, 4]

#Teste questão 9

matriz12 = [[1, 2], [3, 4]]
resultado12 = linhaComMaiorSoma(matriz12)
print(resultado12)  #Esperado: 1 (índice da linha com maior soma)

#Teste questão 10

matriz13 = [[2,4], [6,8], [10,12]]
resultado13 = mediaDosElementos(matriz13)
print(resultado13)  #Esperado: 7.0

#Teste questão 11

entrada = 5
resultado14 = fatorial(entrada)
print(resultado14)  #Esperado: 120

#Teste questão 12   

entrada = 10
resultado15 = fibonacci(entrada)
print(resultado15)  #Esperado: 55

#Teste questão 13

entrada = 4
resultado16 = somaDeUmAteN(entrada)
print(resultado16)  #Esperado: 10

#Teste questão 14

b = 2
e = 10

resultado17 = potencia(b, e)
print(resultado17)  #Esperado: 1024 

#Teste questão 15   

entrada = 2003
resultado18 = contarDigitos(entrada)
print(resultado18)  #Esperado: 4    

#Teste questão 16

string = "Hello, World!"
resultado19 = inverterString(string)
print(resultado19)  #Esperado: "!dlroW ,olleH"

#Teste questão 17

entrada = "radar"
resultado20 = verificarPalindromo(entrada)
print(resultado20)  #Esperado: True 

#Teste questão 18

entrada = 2003
resultado21 = somaDosDigitos(entrada)
print(resultado21)  #Esperado: 5
    
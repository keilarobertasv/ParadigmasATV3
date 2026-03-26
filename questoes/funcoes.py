#Lista de exercícios - Matrizes e recursão

#Questão 1

def somaTodos(matriz):

    if len(matriz) == 0:
        return 0
    else:
        return sum(matriz[0]) + somaTodos(matriz[1:])
    

#Questão 2

def maiorValor(matriz):

    if len(matriz) == 0:
        return float('-inf')
    else:
        max_restante = maiorValor(matriz[1:])
        max_atual = max(matriz[0])
        return max(max_atual, max_restante)
    

#Questão 3

def somaDiagonalPrincipal(matriz):

    if len(matriz) == 0:
        return 0
    else:
        return matriz[0][0] + somaDiagonalPrincipal([row[1:] for row in matriz[1:]])
    
#Questão 4

def matrizTransposta(matriz):

    if not matriz or not matriz[0]:
        return []
    
    return [[matriz[i][0] for i in range(len(matriz))]] + matrizTransposta([row[1:] for row in matriz])    
    
#Questão 5

def multiplicacaoEscalar(matriz, escalar):

    if len(matriz) == 0:
        return []
    else:
        return [[elemento * escalar for elemento in matriz[0]]] + multiplicacaoEscalar(matriz[1:], escalar)
    
#Questão 6

def verificaMatrizIdentidade(matriz):

    if len(matriz) == 0:
        return True
    else:
        if matriz[0][0] != 1 or any(matriz[0][j] != 0 for j in range(1, len(matriz[0]))):
            return False
        return verificaMatrizIdentidade([row[1:] for row in matriz[1:]])

#Questão 7
   
def somaDeMatrizes(matrizA, matrizB):

    if len(matrizA) == 0:
        return []
    else:
        return [[matrizA[0][j] + matrizB[0][j] for j in range(len(matrizA[0]))]] + somaDeMatrizes(matrizA[1:], matrizB[1:])

#Questão 8

def elementosMaioresQueValor(matriz, valor):

    if len(matriz) == 0:
        return []
    else:
        maiores_atual = [elemento for elemento in matriz[0] if elemento > valor]
        return maiores_atual + elementosMaioresQueValor(matriz[1:], valor)

#Questão 9   

def linhaComMaiorSoma(matriz):

    if len(matriz) == 0:
        return -1
    else:
        soma_atual = sum(matriz[0])
        indice_restante = linhaComMaiorSoma(matriz[1:])
        if indice_restante == -1 or soma_atual > sum(matriz[indice_restante]):
            return 0
        else:
            return indice_restante + 1

#Questão 10

def mediaDosElementos(matriz):


    def somarEcontar(m):
        if not m:
            return 0, 0
        
        soma_linha = sum(m[0])
        qtd_linha = len(m[0])
        
        soma_resto, qtd_resto = somarEcontar(m[1:])
        
        return soma_linha + soma_resto, qtd_linha + qtd_resto

    soma_total, qtd_total = somarEcontar(matriz)
    
    if qtd_total == 0:
        return 0
        
    return soma_total / qtd_total

#Questão 11

def fatorial(n):

    if n == 0:
        return 1
    else:
        return n * fatorial(n - 1)
    
#Questão 12

def fibonacci(n):

    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
    
#Questão 13

def somaDeUmAteN(n):

    if n == 0:
        return 0
    else:
        return n + somaDeUmAteN(n - 1)
    
#Questão 14

def potencia(base, expoente):

    if expoente == 0:
        return 1
    else:
        return base * potencia(base, expoente - 1)
    
#Questão 15

def contarDigitos(n):

    if n < 10:
        return 1
    else:
        return 1 + contarDigitos(n // 10)
    
#Questão 16

def inverterString(s):

    if s == "":
        return ""
    else:
        return s[-1] + inverterString(s[:-1])
    
#Questão 17

def verificarPalindromo(s):

    if len(s) <= 1:
        return True
    else:
        if s[0] != s[-1]:
            return False
        return verificarPalindromo(s[1:-1])
    
#Questão 18

def somaDosDigitos(n):

    if n == 0:
        return 0
    else:
        return (n % 10) + somaDosDigitos(n // 10)
import sys

# -------------------------
# 1 - Triângulo
# -------------------------
def exercicio1():
    try:
        altura = int(input("Digite a altura do triângulo: "))
    except:
        print("O valor da altura deve ser inteiro")

    if altura > 20:
        print("A altura não pode ser maior que 20")

    print("Triangulo: ")
    for x in range(altura):
        print("* " * (x + 1))


# -------------------------
# 2 - Retângulo e diagonal
# -------------------------
def exercicio2():
    try:
        tamanho = int(input("Digite o tamanho do retângulo: "))
    except:
        print("O valor do tamanho deve ser inteiro")

    if tamanho > 20:
        print("A altura não pode ser maior que 20")

    print("\nRetângulo cheio:\n")

    for i in range(tamanho):
        print("* " * tamanho)

    print("\nDiagonal superior direita:\n")

    for i in range(tamanho):
        for j in range(tamanho):
            if j == tamanho - i - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# -------------------------
# 3 - Verificador de equilíbrio em equação
# -------------------------
def exercicio3():

    expressao = input("Digite a expressão: ")

    pilha = []

    pares = {
        ")": "(",
        "]": "[",
        "}": "{"
    }

    for char in expressao:

        if char in "([{":
            pilha.append(char)

        elif char in ")]}":

            if not pilha:
                print("Expressão inválida")
                return

            topo = pilha.pop()

            if topo != pares[char]:
                print("Expressão inválida")
                return

    if not pilha:
        print("Expressão válida")
    else:
        print("Expressão inválida")


# -------------------------
# 4 - Tokenização
# -------------------------
def exercicio4():

    texto = "soma = 10 + 20 ;"

    tokens = texto.split()

    for token in tokens:

        if token.isalpha():
            print(f"{token} -> Identificador")

        elif token.isdigit():
            print(f"{token} -> Número")

        elif token == "=":
            print(f"{token} -> atribuição")

        elif token == "+":
            print(f"{token} -> Operador")

        elif token == ";":
            print(f"{token} -> Fim de instrução")


# -------------------------
# 5 - Conjuntos
# -------------------------
def exercicio5():

    A = [1,2,3]
    B = [2,3,4]

    uniao = list(set(A + B))
    intersecao = list(set(A).intersection(B))

    print("A =", A)
    print("B =", B)

    print("União:", uniao)
    print("Interseção:", intersecao)


# -------------------------
# 6 - Trava lógica
# -------------------------
def exercicio6():

    senha = input("Digite a senha: ")

    estado = 0

    for char in senha:

        if estado == 0 and char == "1":
            estado = 1

        elif estado == 1 and char == "2":
            estado = 2

        elif estado == 2 and char == "3":
            estado = 3

        else:
            estado = 0

    if estado == 3:
        print("Acesso concedido!")
    else:
        print("Acesso negado!")


# -------------------------
# Menu
# -------------------------

while True:
    print("\nEscolha o exercício:")
    print("1 - Triângulo")
    print("2 - Retângulo e diagonal")
    print("3 - Verificador de equilíbrio em equação")
    print("4 - Tokenização")
    print("5 - Conjuntos")
    print("6 - Trava lógica")

    opcao = input("Opção: ")

    if opcao == "1":
        exercicio1()

    elif opcao == "2":
        exercicio2()

    elif opcao == "3":
        exercicio3()

    elif opcao == "4":
        exercicio4()

    elif opcao == "5":
        exercicio5()

    elif opcao == "6":
        exercicio6()

    else:
        break
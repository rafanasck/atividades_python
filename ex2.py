nome = input("Digite seu nome:")
cpf = input("Digite seu cpf:")
tipo = input("Digite o tipo de cliente: ")
peso = float(input("Digite o peso da bagagem: "))

if tipo == "PREMIUM":
    limite = 40

    if peso <= limite:
        print("Sua bagagem está dentro do limite permitido.")
    else:
        excesso = peso - limite
        valor = excesso * 2
        print("Atenção, você excedeu o limite!")
        print("Será necessário pagar R$", valor, "no balcão.")
        

elif tipo == "GOLD":
    limite = 30

    if peso <= limite:
        print("Sua bagagem está dentro do limite permitido.")
    else:
        excesso = peso - limite
        valor = excesso * 2
        print("Atenção, você excedeu o limite!")
        print("Será necessário pagar R$", valor, "no balcão.")

elif tipo == "REGULAR":
    limite = 20

    if peso <= limite:
        print("Sua bagagem está dentro do limite permitido.")
    else:
        excesso = peso - limite
        valor = excesso * 2
        print("Atenção, você excedeu o limite!")
        print("Será necessário pagar R$", valor, "no balcão.")
        
else:
    print("Erro: tipo de cliente inválido.")
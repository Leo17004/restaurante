cardapio = {
    1: ("Hambúrguer", 18.00),
    2: ("Pizza", 35.00),
    3: ("Cachorro-quente", 12.00),
    4: ("Batata frita", 10.00),
    5: ("Refrigerante", 6.00)
}

pedido = {}
total = 0.0

print("=== CARDÁPIO VIRTUAL ===")

while True:
    print("\n--- CARDÁPIO ---")
    for codigo, (nome, preco) in cardapio.items():
        print(f"{codigo} - {nome} | R$ {preco:.2f}")

    print("0 - Finalizar pedido")

    try:
        escolha = int(input("\nDigite o código do item: "))

        if escolha == 0:
            break

        if escolha not in cardapio:
            print("Opção inválida.")
            continue

        quantidade = int(input("Digite a quantidade: "))

        if quantidade <= 0:
            print("Quantidade inválida.")
            continue
        
        nome, preco = cardapio[escolha]
        subtotal = preco * quantidade

        if  nome in pedido:
            pedido[nome]["quantidade"] += quantidade
            pedido[nome]["subtotal"] += subtotal
        else:
            pedido[nome] = {
                "quantidade": quantidade,
                "subtotal": subtotal
            }

        total += subtotal
        print(f"{quantidade}x {nome} adicionado ao pedido.")

    except ValueError:
        print("Entrada inválida. Digite apenas números.")

print("\n=== RESUMO DO PEDIDO ===")

if not pedido:
    print("Nenhum item foi pedido.")
else:
    for nome, dados in pedido.items():
        print(f"{nome} - {dados['quantidade']}x | R$ {dados['subtotal']:.2f}")

    print(f"\nTOTAL A PAGAR: R$ {total:.2f}")

print("\nObrigado pela preferência!")
print("Menu de opções para o pagamento:")
print("1 - Pix (5% de desconto)")
print("2 - Crédito (sem desconto)")
print("3 - Débito (3% de desconto)")

valor = float(input("Digite o valor da compra: R$"))
opcao = int(input("Escolha a forma de pagamento: "))

if opcao == 1:
    desconto = valor * 0.05
    valor_final = valor - desconto
    print("Valor final da compra: " + valor_final) 

elif opcao == 2:
    desconto = 0
    valor_final = valor - desconto
    print("Valor final da compra: " + valor_final) 

elif opcao == 3:
    desconto = valor * 0.03
    valor_final = valor - desconto
    print("Valor final da compra: " + valor_final) 

else:
    print("Opção inválida!")    


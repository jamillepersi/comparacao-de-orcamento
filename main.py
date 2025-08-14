empresa1 = float(input("Digite seu faturamento"))
empresa2 = float(input("Digite seu faturamento"))
empresa3 = float(input("Digite seu faturamento"))

if empresa1 > empresa2 and empresa1 > empresa3:
    print("O orçamento maior é: ", empresa1)
elif empresa2 > empresa1 and empresa2 > empresa3:
    print("O maior orçamento é: ", empresa2)
elif empresa3 > empresa1 and empresa3 > empresa2:
    print("O maior orçamento é: ", empresa3)

if empresa1 < empresa2 and empresa1 < empresa3:
    print("O orçamento menor é: ", empresa1)
elif empresa2 < empresa1 and empresa2 < empresa3:
    print("O menor orçamento é: ", empresa2)
elif empresa3 < empresa1 and empresa3 < empresa2:
    print("O menor orçamento é: ", empresa3)    
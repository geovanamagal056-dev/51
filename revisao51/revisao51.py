# Leia um inteiro e informe:
# se é par ou ímpar;
# se é positivo, negativo ou zero;
# se é múltiplo de 5.
# Ex.: -10 → “Par, Negativo, Múltiplo de 5”.
inteiro= int(input("Digite um valor inteiro:"))
par_impar= ""
sinal=""
multiplo=""
if inteiro %2 ==0:
    par_impar= "Par."
else:
    par_impar= "Ímpar."
if inteiro>0:
    sinal= "Positivo."
else:
    sinal= "Negativo."
if inteiro %5==0:
    multiplo= "Múltiplo de 5."
else:
    multiplo="Não é múltiplo."
print(f"{inteiro}, {par_impar}, {sinal}, {multiplo}")
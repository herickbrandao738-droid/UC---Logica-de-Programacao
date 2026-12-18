'''
3- Máquina com Desgaste Acumulativo
Uma máquina começa com desgaste 0.
A cada ciclo:
Desgaste aumenta 7 unidades
Se operar acima de 70 ciclos, desgaste aumenta 10 por ciclo
Se desgaste ≥ 500 → máquina quebra
Simular até quebrar.
Exibir:
Quantos ciclos durou
Desgaste final
'''

desgaste = 0
ciclo = 0

while True:
    ciclo += 1
    if ciclo > 70:
        desgaste += 10
    else:   
        desgaste += 7
    if desgaste >= 500:
        print ("Máquina quebrou!")
        break

print (f"Foi necessário {ciclo} ciclos.")
print (f"O desgaste final é: {desgaste}")
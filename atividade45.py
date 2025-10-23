# Controle de Temperatura de Servidores
# Leia 5 temperaturas e mostre a média delas.
# Use um laço para fazer as leituras e cálculos.

temp_soma = 0.0
temp_todas = []

for i in range (5):
    temperaturas = float(input(f"Digite a temperatura {i+1}: "))
    temp_todas.append(temperaturas)

temp_soma = sum(temp_todas)
media = temp_soma / 5
print(f"A média de temperatura é:{media}C°.")
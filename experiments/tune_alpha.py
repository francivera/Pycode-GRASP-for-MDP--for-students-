from structure import instance
from algorithms import grasp
import random

ALPHAS = [0.1, 0.3, 0.5, 0.7, 0.9]
path = "instances/MDG-a_2_n500_m50.txt"

inst = instance.readInstance(path)

resultados = {}   # alpha -> valor

for alpha in ALPHAS:
    random.seed(1)
    sol = grasp.execute(inst, 10, alpha)
    resultados[alpha] = {
        "of":sol['of'],
        "sol":list(sol['sol'])}


print(resultados)

mejor_alpha = max(resultados, key=lambda a: resultados[a]['of'])
print("Mejor alpha:", mejor_alpha, "con valor", resultados[mejor_alpha]['of'])
print("Itinierario:",resultados[mejor_alpha]['sol'])

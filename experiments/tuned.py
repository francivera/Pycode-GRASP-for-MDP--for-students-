from structure import instance
from algorithms import grasp
import random
random.seed(1)
def tuned(inst,alphas,n):
    resultados={}
    for alpha in alphas:
        sol = grasp.execute(inst, 10, alpha)
        resultados[alpha] = {
            "of":sol['of'],
            "sol":list(sol['sol'])}


    top2_alphas = sorted(resultados, key=lambda a: resultados[a]["of"], reverse=True)[:2]
    bajo,alto=sorted(top2_alphas)
    h=(alto-bajo)/n
    for i in range(0,n):
        nuevos = [round(bajo + k * h, 3) for k in range(0, n)]
    alphas=nuevos
    return alphas
    
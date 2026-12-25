from structure import instance,solution
from algorithms import grasp
# Ahora dada una iteración de GRASP el objetivo será ir combinando caminos para ver si mejoran
# Given an alpha we combine 2 solutions to get a better one
def gpr(sol1,sol2):  # sol1 y sol2 los pasamos como una lista y en resultados esta la informacion,a instancia..
    mejor= sol1 if sol1['of']>sol2['of']else sol2 # mejor of hasta el momento
    inst=sol1['instance']#sol1 y sol2 son de la misma instancia
    actual=sol1['sol']
    while actual!=sol2['sol']:
        vecinos=[]
        salen=[x for x in actual if x not in sol2['sol']]
        entran=[x for x in sol2['sol'] if x not in actual]
        for y in salen:
            for x in entran:
                vecino=solution.createEmptySolution(inst)
                vecino['sol']=(actual-{y})|{x}
                vecino['of']=solution.evaluate(vecino)
                vecinos.append(vecino)
        actual_dic=max(vecinos,key=lambda a:a['of'])
        actual=actual_dic['sol']
        if actual_dic['of']>mejor['of']:
            mejor=actual_dic
    return mejor




path="instances/MDG-a_2_n500_m50.txt"
inst=instance.readInstance(path) #We generate a set of solutions with our GRASP ( with a certain alpha)
alpha=0.5
sol1=grasp.execute(inst,5,alpha)
sol2=grasp.execute(inst,5,alpha)
a=gpr(sol1,sol2)
print(a['of'])
print(a['sol'])
# We select the best 2 solutions 
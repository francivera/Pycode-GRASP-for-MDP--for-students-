
from structure import instance, solution
from algorithms import grasp
import random

def executeInstance(): # Lee la instancia y ejecuta el GRASP , hay que añadir los 30s
    path = "instances/MDG-a_2_n500_m50.txt"
    inst = instance.readInstance(path)
    sol = grasp.execute(inst, 10, -1)
    print("\nBEST SOLUTION:")
    solution.printSolution(sol)

if __name__ == '__main__':
    random.seed(1)
    executeInstance()



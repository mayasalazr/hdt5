import simpy
import random
import statistics
import matplotlib.pyplot as plt

def proceso(env, cpu, ram, instrucciones, memoria, tiempos):
    llegada = env.now
    yield ram.get(memoria)

    while instrucciones > 0:
        with cpu.request() as req:
            yield req
            ejecutadas=min(3, instrucciones)
            yield env.timeout(1)
            instrucciones-= ejecutadas

        if instrucciones <= 0:
            break

        evento = random.randint(1,2)

        if evento == 1:
            yield env.timeout(1)

        elif evento == 2:
            pass

    yield ram.put(memoria)

    tiempos.append(env.now -llegada)

def generador(env, num_procesos, cpu, ram, intervalo, tiempos):

    for i in range(num_procesos):
        instrucciones = random.randint(1, 10)
        memoria = random.randint(1,10)
        env.process(proceso(env,cpu,ram,instrucciones,memoria,tiempos))
        llegada= random.expovariate(1.0/intervalo)
        yield env.timeout(llegada)


def simulacion(num_procesos, intervalo):
    random.seed(42)
    env = simpy.Environment()
    cpu = simpy.Resource(env, capacity=1)
    ram = simpy.Container(env, init=100, capacity=100)
    tiempos=[]
    env.process(generador(env, num_procesos, cpu, ram, intervalo, tiempos))
    env.run()
    promedio=statistics.mean(tiempos)
    desviacion=statistics.stdev(tiempos)
    return promedio, desviacion 

procesos =[25, 50, 100, 150, 200]
resultados=[]

for n in procesos:
    prom, std = simulacion(n, 10)

    print("Procesos:", n)
    print("Promedio:", prom)
    print("Desviación:",std)

    resultados.append(prom)

plt.plot(procesos, resultados)
plt.xlabel("Número de procesos")
plt.ylabel("Tiempo promedio")
plt.title("Intervalo = 10")
plt.show()







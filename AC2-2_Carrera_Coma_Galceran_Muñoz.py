# llibreria per generar numeros aleatoris
import random

# llibreria per mostrar gràfiques
import matplotlib.pyplot as plt

import time


PI = 3.1416
TESTS = [1000, 10000, 100000, 1000000]





def generar_valor_aleatori(maxim: int, offset: int=0) -> float:
  """
  Aquesta funció retorna un valor aleatori dins un rang donada la seva longitud i un offset respecte el 0.
  Per exemple, si volem números entre l'1 i el 3, podem definir com a arguments maxim=2 i offset=1

  Args:
    maxim: el nombre de valors que volem
    offset: la separació del valor inicial respecte el 0

  Returns:
  Un valor aleatori dins el rang definit
  """
  return random.random() * maxim + offset




def area_cercle_monte_carlo(radi: float, punts_maxims: int) -> tuple[float, tuple[list, list], tuple[list, list]]:
  """
  Aquesta funcio calcula l'area d'un cercle a partir d'un radi
  utilitzant el mètode de Monte Carlo. Inscriu el cercle dins un cuadrat de
  costat radi x 2 i llença N punts aleatoris.

  Args:
    radi: radi del cercle
    punts_maxims: punts a generar dins el cuadrat on està inscrit el cercle

  Returns: una tupla on el primer valor es l'aproximació de l'àrea, el segon valor es
  una tupla amb els punts dins el cercle i el tercer valor una tupla amb els punts fora del cercle.
  Aquestes tuples de punts tenen la forma ([x1, ..., xn], [y1, ..., yn]) per adaptarse millor
  a com demana dades la llibreria matplotlib
  """
  punts_dins = ([], [])
  punts_fora = ([], [])

  dentro = 0

  for _ in range(punts_maxims):
    punto = (generar_valor_aleatori(radi*2, -radi), generar_valor_aleatori(radi*2, -radi))

    if (punto[0]**2 + punto[1]**2) <= radi**2: # Si el punt està dins el cercle
      punts_dins[0].append(punto[0])
      punts_dins[1].append(punto[1])
      dentro += 1
    else:
      punts_fora[0].append(punto[0])
      punts_fora[1].append(punto[1])

  # Calcul de l'àrea respecte l'àrea del cuadrat on el cercle està inscrit
  area_monte_carlo = (dentro/punts_maxims) * (2*radi)**2

  return area_monte_carlo, punts_dins, punts_fora




def demanar_dades() -> float:
  """
  Aquesta funció demana el valor del radi a l'usuari i retorna el seu valor
  com a valor decimal. En cas que l'usuari no entri un valor correcte el torna a demanar.

  Returns:
  El valor entrat per l'usuari
  """

  while True:
    try:
      return float(input("Entra el valor del radi: "))
    except:
      print("ERROR: entra un número decimal")




def _exemple_punt_dins_cercle():
  """
  Procediment d'ajuda per la presentació, mostra com s'utilitza pitàgores
  per calcular si un punt està dins o no del cercle.
  """
  radi = 1
  plt.plot([-radi, -radi, radi, radi, -radi], [-radi, radi, radi, -radi, -radi], "-", color="#333333")
  plt.gca().add_artist(plt.Circle((0,0), radi, color="#FFFF99"))
  plt.plot([0,0.8,0.8,0], [0,0,0.8,0], "o-", color="r")
  plt.plot([0,-0.3,-0.3,0], [0,0,0.3,0], "o-",color="g")
  plt.axis("scaled")
  plt.show()


def main(graficas_puntos=True, graficas_analisis=True):
  """
  Programa principal
  """

  radi = demanar_dades()

  area_real = PI*radi**2

  error_abs = [[],[]]
  error_rel = [[],[]]
  arees = [[],[]]
  PIs = [[],[]]
  temps = [[],[]]

  for test in TESTS:
    inici = time.time()
    area, punts_dins, punts_fora = area_cercle_monte_carlo(radi, test)
    e_abs = abs(area_real - area)
    e_rel = e_abs / area
    aprox_PI = area/(radi**2) # Aproximem PI aillant-lo de la fòrmula de l'area d'un cercle
    final = time.time() - inici

    print("--- Per a", test, "punts:")
    print("Area real:", area_real)
    print("Aproximació de l'àrea:", area)
    print("Aproximació de PI:", aprox_PI)
    print("Error absolut:", e_abs)
    print("Error relatiu:", e_rel*100,"%")
    print("Temps d'execució:", final, "s")
    print()

    error_abs[0].append(test)
    error_rel[0].append(test)
    arees[0].append(test)
    PIs[0].append(test)
    temps[0].append(test)

    error_abs[1].append(e_abs)
    error_rel[1].append(e_rel)
    arees[1].append(area)
    PIs[1].append(aprox_PI)
    temps[1].append(final)
    

    if graficas_puntos:
      plt.plot([-radi, -radi, radi, radi, -radi], [-radi, radi, radi, -radi, -radi], "-", color="#333333") # visualització del cuadrat on existeix el cercle
      plt.gca().add_artist(plt.Circle((0,0), radi, color="#FFFF99"))
      plt.plot(punts_dins[0], punts_dins[1], ".", color="#DD3333")
      plt.plot(punts_fora[0], punts_fora[1], ".", color="#33DDDD")
      plt.axis('scaled')
      plt.show()

  if graficas_analisis:
    plt.title("Aproximació de l'àrea")
    plt.plot(*arees, "-o", color="#993333")
    plt.plot(TESTS, [area_real]*len(TESTS), "-", color="#333333")
    plt.xscale("log")
    plt.show()
    
    plt.title("Aproximació de PI")
    plt.plot(*PIs, "-o", color="#993333")
    plt.plot(TESTS, [PI]*len(TESTS), "-", color="#333333")
    plt.xscale("log")
    plt.show()

    plt.title("Error absolut per l'àrea")
    plt.plot(*error_abs, "-o", color="#993333")
    plt.xscale("log")
    plt.show()
    
    plt.title("Error relatiu per l'àrea")
    plt.plot(*error_rel, "-o", color="#993333")
    plt.xscale("log")
    plt.show()

    plt.title("Temps per execució")
    plt.xscale("log")
    plt.plot(*temps, "-o", color="#993333")
    plt.show()







main(False, True)
#_exemple_punt_dins_cercle()

"""
Referencies consultades:

Ús de matplotlib per mostrar punts:
https://www.w3schools.com/python/matplotlib_plotting.asp
https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.plot.html

Veure els punts preservant l'escala de l'espai on es troben
https://stackoverflow.com/questions/2934878/matplotlib-pyplot-preserve-aspect-ratio-of-the-plot

Dibuixar un cercle a matplotlib:
https://www.statology.org/matplotlib-circle/

Afegir un titol a un plot:
https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.title.html
"""
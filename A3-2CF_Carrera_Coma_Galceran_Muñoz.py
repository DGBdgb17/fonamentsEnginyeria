import numpy as np

datos_c = [-40, -10, 0, 8, 15, 22, 38]
datos_f = []

for c in datos_c:
  datos_f.append(c * 1.8 + 32)


celsius = np.array(datos_c, dtype=float)

farenheit = np.array(datos_f, dtype=float)

print(datos_c)
print(datos_f)
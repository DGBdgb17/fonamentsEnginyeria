import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt
import time

datos_c = [-40, -10, 0, 8, 15, 22, 38]
datos_f = []

# Generamos los datos Farenheit a partir de la fórmula
for c in datos_c:
  datos_f.append(c * 1.8 + 32)


celsius = np.array(datos_c, dtype=float)

fahrenheit = np.array(datos_f, dtype=float)

print("Celsius:", datos_c)
print("Fahrenheit:",datos_f)
print("Versión de TensorFlow:", tf.version) 



## Definició de la xarxa neuronal
oculta1 = tf.keras.layers.Dense(units=3, input_shape=[1], activation='linear')
oculta2 = tf.keras.layers.Dense(units=3, activation='linear')
salida = tf.keras.layers.Dense(units=1, activation='linear')

modelo = tf.keras.Sequential([oculta1, oculta2, salida])
modelo2 = tf.keras.Sequential([oculta1, oculta2, salida])
# loss_fn

modelo.compile(
  optimizer=tf.keras.optimizers.Adam(learning_rate=0.1),
  loss='mean_squared_error'
)

modelo2.compile(
  optimizer=tf.keras.optimizers.Adam(learning_rate=0.1),
  loss='mean_squared_error'
)

modelo.summary()

# Inici de l'entrenament
print("comenzando entrenamiento...")
# 1000 iteraciones, una vuelta revisa los 7 datos 1 vez, verbose = false para que no imprima errores
t0 = time.time()
historial = modelo.fit(celsius, fahrenheit, epochs=1000, verbose=False)
t1 = time.time()
tiempo_entrenamiento = t1 - t0
print(f" Modelo entrenado. Tiempo total: {tiempo_entrenamiento:.4f} s")
print ("Modelo entrenado!") 
## Final de l'entrenament


## Predicció d'una dada
print("Hagamos una predicción!")
celsius_i= float(input("Puedes probar con diferentes valores (introduce grados celsius): "))
resultado = modelo.predict(np.array([celsius_i], dtype=float))
print(" Convertir " + str(np.array([celsius_i])) + "grados Celsius: " + " El resultado es " + str(resultado) + " Fahrenheit!")

resultado = modelo.predict(np.array([20, 35, 100], dtype=float))
print(" Convertir " + str(np.array([20, 35, 100])) + "grados Celsius: " + " El resultado es " + str(resultado) + " Fahrenheit!")



for test_epoch in [10, 25, 50, 80, 100, 200]:
  oculta1 = tf.keras.layers.Dense(units=3, input_shape=[1], activation='linear')
  oculta2 = tf.keras.layers.Dense(units=3, activation='linear')
  salida = tf.keras.layers.Dense(units=1, activation='linear')

  modelo = tf.keras.Sequential([oculta1, oculta2, salida])

  modelo.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.1),
    loss='mean_squared_error'
  )
  # Entrenament per a menys epochs
  print("Comenzando entrenamiento con", test_epoch, "epochs...")
  t0 = time.time()
  historial = modelo.fit(celsius, fahrenheit, epochs=test_epoch, verbose=False)
  t1 = time.time()
  tiempo_entrenamiento = t1 - t0
  print(f" Modelo entrenado. Tiempo total: {tiempo_entrenamiento:.4f} s")
  print(f"Pérdida final: {historial.history['loss'][-1]:.6f}")

  # Curva de pérdida
  plt.figure(figsize=(6,4))
  plt.plot(historial.history["loss"], color='purple')
  plt.xlabel("# Época")
  plt.ylabel("Magnitud de pérdida (MSE)")
  plt.title("Curva de pérdida (" + str(test_epoch) + "epochs)")
  plt.grid(True, alpha=0.3)
  plt.show()

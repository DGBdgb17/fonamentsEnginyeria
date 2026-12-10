import matplotlib.pyplot as plt

with open("DP3_Carrera_Coma_Galceran_Munoz.csv") as f:
    data = [ x.split(";") for x in f.read().split("\n") ]

data = data[1::]

for linia in data:
    linia[2] = float(linia[2])
    linia[3] = float(linia[3])
    linia[4] = float(linia[4])

# print(data)

PASOS = {
    "toni": 100/((139+131+145)/3),
    "aleix": 100/((157+142+171)/3),
    "david": 100/((102+104+104)/3),
    "diego": 100/((150+149+151)/3)
}

COLORS_STRAVA = {
    "toni": "#FFFF99",
    "aleix": "#99FF99",
    "david": "#FF9999",
    "diego": "#99FFFF"
}
COLORS_XIAOMI = {
    "toni": "#999933",
    "aleix": "#339933",
    "david": "#993333",
    "diego": "#339999"
}
COLORS_PASOS = {
    "toni": "#666600",
    "aleix": "#006600",
    "david": "#660000",
    "diego": "#006666"
}

MITJANES = {}


# Medias:
for experiment in ["100m", "perimetro", "exterior_parking", "exterior_irregular"]:
    total = 0
    vegades = 0

    for fila in data:
        if fila[0] == experiment:
            total += fila[2] + (fila[3] * PASOS[fila[1]]) + (fila[4] * PASOS[fila[1]])
            vegades += 3

    MITJANES[experiment] = total/vegades
    # print("Experimento", experiment, "media", MITJANES[experiment], "m")

print(MITJANES)

for experiment in ["100m", "perimetro", "exterior_parking", "exterior_irregular"]:
    plt.title(experiment + " Xiaomi")

    for persona in ["toni", "aleix", "david", "diego"]:
        # Referencia metros
        # plt.plot([1,2,3], [100 if experiment == "100m" else MITJANES[experiment]]*3, color="#333333")
        
        # Referencia 0
        plt.plot([1,2,3], [0,0,0], color="#333333")
       
        # DATOS STRAVA
        # plt.plot([1,2,3], [x[2] for x in data if x[0] == experiment and x[1] == persona], color=COLORS_STRAVA[persona])
        
        # DATOS XIAOMI
        # plt.plot([1,2,3], [x[3] * PASOS[x[1]] for x in data if x[0] == experiment and x[1] == persona], color=COLORS_XIAOMI[persona])

        # DATOS PASOS MANUAL
        # plt.plot([1,2,3], [x[4] * PASOS[x[1]] for x in data if x[0] == experiment and x[1] == persona], color=COLORS_PASOS[persona])
        
        # ERROR ABSOLUTO STRAVA
        # plt.plot([1,2,3], [abs(x[2] - (100 if experiment == "100m" else MITJANES[experiment])) for x in data if x[0] == experiment and x[1] == persona], color=COLORS_STRAVA[persona])
        
        # ERROR ABSOLUTO XIAOMI
        # plt.plot([1,2,3], [abs((x[3] * PASOS[x[1]]) - (100 if experiment == "100m" else MITJANES[experiment])) for x in data if x[0] == experiment and x[1] == persona], color=COLORS_XIAOMI[persona])

        # ERROR ABSOLUTO MANUAL
        # plt.plot([1,2,3], [abs((x[4] * PASOS[x[1]]) - (100 if experiment == "100m" else MITJANES[experiment])) for x in data if x[0] == experiment and x[1] == persona], color=COLORS_PASOS[persona])
        
        # ERROR RELATIVO STRAVA
        # plt.plot([1,2,3], [abs(x[2] - (100 if experiment == "100m" else MITJANES[experiment])) / (100 if experiment == "100m" else MITJANES[experiment]) for x in data if x[0] == experiment and x[1] == persona], color=COLORS_STRAVA[persona])
        
        # ERROR RELATIVO XIAOMI
        # plt.plot([1,2,3], [abs((x[3] * PASOS[x[1]]) - (100 if experiment == "100m" else MITJANES[experiment])) / (100 if experiment == "100m" else MITJANES[experiment]) for x in data if x[0] == experiment and x[1] == persona], color=COLORS_XIAOMI[persona])

        # ERROR RELATIVO MANUAL
        # plt.plot([1,2,3], [abs((x[4] * PASOS[x[1]]) - (100 if experiment == "100m" else MITJANES[experiment])) / (100 if experiment == "100m" else MITJANES[experiment]) for x in data if x[0] == experiment and x[1] == persona], color=COLORS_PASOS[persona])
    
    plt.show()



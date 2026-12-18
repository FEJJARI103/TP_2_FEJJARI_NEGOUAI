import csv
import matplotlib.pyplot as plt
table = []
with open('Donnees.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=';')
    for row in reader:
        table.append(row)
del table[0]

temps = []
temp_interieure = []
temp_exterieure = []
p = table[0][0].split(':')
debut = int(p[0]) * 3600 + int(p[1]) * 60 + float(p[2])
for i in range(len(table)):
    p = table[i][0].split(':')
    secondes = int(p[0]) * 3600 + int(p[1]) * 60 + float(p[2])
    temps.append((secondes - debut) / 60)
    temp_interieure.append(float(table[i][5]))
    temp_exterieure.append(float(table[i][6]))
plt.figure(1)
plt.plot(temps, temp_interieure, label='Temperature interieure')
plt.plot(temps, temp_exterieure, label='Temperature exterieure')
plt.xlabel('Temps ecoule (minutes)')
plt.ylabel('Temperature (°C)')
plt.title('Temperatures en fonction du temps')
plt.legend()
plt.grid()
plt.show()
# Recherche de la latitude max
altitude = []
for i in range(len(table)):
    altitude.append(float(table[i][3]))
altitude_max = max(altitude)
indice_max = altitude.index(altitude_max)
print("Altitude maximale :", altitude_max, "m")

altitude_montee = []
altitude_descente = []
temp_interieure_montee = []
temp_interieure_descente = []
temp_exterieure_montee = []
temp_exterieure_descente = []
for i in range(indice_max + 1):
    altitude_montee.append(altitude[i])
    temp_interieure_montee.append(float(table[i][5]))
    temp_exterieure_montee.append(float(table[i][6]))
for i in range(indice_max, len(table)):
    altitude_descente.append(altitude[i])
    temp_interieure_descente.append(float(table[i][5]))
    temp_exterieure_descente.append(float(table[i][6]))
plt.figure(2)
plt.plot(altitude_montee, temp_interieure_montee,
         label='Temperature interieure - montee', color='blue')
plt.plot(altitude_descente, temp_interieure_descente,
         label='Temperature interieure - descente', color='red')
plt.plot(altitude_montee, temp_exterieure_montee,
         label='Temperature exterieure - montee', color='green')
plt.plot(altitude_descente, temp_exterieure_descente,
         label='Temperature exterieure - descente', color='orange')
plt.xlabel('Altitude (m)')
plt.ylabel('Temperature (°C)')
plt.title('Temperatures en fonction de l altitude')
plt.legend()
plt.grid()
plt.show()

pression_montee = []
pression_descente = []
for i in range(indice_max + 1):
    pression_montee.append(float(table[i][8]))
for i in range(indice_max, len(table)):
    pression_descente.append(float(table[i][8]))
plt.figure(3)
plt.plot(altitude_montee, pression_montee,
         label='Pression - montee', color='blue')
plt.plot(altitude_descente, pression_descente,
         label='Pression - descente', color='red')
plt.xlabel('Altitude (m)')
plt.ylabel('Pression (hPa)')
plt.title('Pression en fonction de l altitude')
plt.legend()
plt.grid()
plt.show()
import matplotlib
matplotlib.use('Agg') 
# matplotlib ist im nicht interactiven Modus, um Probleme mit der Anzeige zu vermeiden

############################################
# hier weitere imports:
############################################
import numpy as np


############################################
# hier könnten weitere Funktionen definiert werden, z.B. für die interaktive 
# Abfrage der Dichte
############################################


def main():
    print("Willkommen zum Dichteanalyse-Programm!")
    proben = [
        (101, "Granit_A1", 2.7, 150.5),
        (102, "Kalkstein_B2", 2.4, 80.2),
        (103, "Basalt_C3", 3.0, 200.0),
    ]

    dichten = np.array([probe[2] for probe in proben])
    durchschnitt = np.mean(dichten)
    print(f"Durchschnittliche Dichte: {durchschnitt}")

    print("Sortierte Proben:")
    for probe in proben:
        print(probe)

    gesuchte_dichte = input("Bitte Dichte eingeben: ")
    print(f"Gesucht wurde: {gesuchte_dichte}")


if __name__ == "__main__":
    main()

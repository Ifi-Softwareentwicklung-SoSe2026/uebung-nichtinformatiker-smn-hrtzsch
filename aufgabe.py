import matplotlib
matplotlib.use('Agg') 
# matplotlib ist im nicht interactiven Modus, um Probleme mit der Anzeige zu vermeiden

############################################
# hier weitere imports:
############################################
import numpy as np
import matplotlib.pyplot as plt


############################################
# hier könnten weitere Funktionen definiert werden, z.B. für die interaktive 
# Abfrage der Dichte
############################################


def initialisiere_proben():
    return [
        (101, "Granit_A1", 2.7, 150.5),
        (102, "Kalkstein_B2", 2.4, 80.2),
        (103, "Basalt_C3", 3.0, 200.0),
        (104, "Sandstein_D4", 2.2, 50.0),
        (105, "Schiefer_E5", 2.8, 120.3),
        (106, "Gneis_F6", 2.9, 180.7),
        (107, "Quarzit_G7", 2.6, 90.1),
        (108, "Tonstein_H8", 2.1, 40.5),
        (109, "Marmor_I9", 2.5, 110.0),
        (110, "Konglomerat_J10", 2.3, 70.2),
    ]


def berechne_durchschnittliche_dichte(proben):
    dichten = np.array([probe[2] for probe in proben])
    return np.mean(dichten)


def bubble_sort(proben):
    sortierte_proben = proben.copy()
    tausch_count = 0
    n = len(sortierte_proben)

    while True:
        getauscht = False
        for index in range(n - 1):
            aktuelle_dichte = sortierte_proben[index][2]
            naechste_dichte = sortierte_proben[index + 1][2]
            if aktuelle_dichte > naechste_dichte:
                sortierte_proben[index], sortierte_proben[index + 1] = sortierte_proben[index + 1], sortierte_proben[index]
                tausch_count += 1
                getauscht = True
        n -= 1
        if not getauscht or n <= 1:
            break

    return sortierte_proben, tausch_count


def gib_sortierte_proben_aus(proben):
    print("Sortierte Bohrkernproben nach Dichte:")
    for position, (proben_id, name, dichte, tiefe) in enumerate(proben, start=1):
        print(f"{position}. ID {proben_id}: {name} - Dichte: {dichte:.1f} g/cm³, Tiefe: {tiefe:.1f} m")


def visualisiere_dichteverteilung(proben):
    namen = [probe[1] for probe in proben]
    dichten = [probe[2] for probe in proben]

    plt.figure(figsize=(10, 5))
    plt.bar(namen, dichten)
    plt.xlabel("Probe")
    plt.ylabel("Dichte (g/cm³)")
    plt.title("Dichteverteilung der Bohrkernproben")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("dichteverteilung.png")
    plt.close()
    print("Plot wurde als dichteverteilung.png gespeichert.")


def erstelle_dichte_zu_name(proben):
    dichte_zu_name = {}
    for _proben_id, name, dichte, _tiefe in proben:
        if dichte not in dichte_zu_name:
            dichte_zu_name[dichte] = []
        dichte_zu_name[dichte].append(name)
    return dichte_zu_name


def frage_dichte_ab(dichte_zu_name):
    eingabe = input("Bitte geben Sie eine Dichte ein, z. B. 2.7: ")
    gesuchte_dichte = float(eingabe)

    if gesuchte_dichte in dichte_zu_name:
        namen = ", ".join(dichte_zu_name[gesuchte_dichte])
        print(f"Proben mit Dichte {gesuchte_dichte:.1f}: {namen}")
    else:
        print(f"Keine Probe mit Dichte {gesuchte_dichte:.1f} gefunden.")


def main():
    print("Willkommen zum Dichteanalyse-Programm!")
    # Schritt 1: Dateninitialisierung
    proben = initialisiere_proben()

    # Schritt 2: Durchschnittliche Dichte berechnen
    durchschnitt = berechne_durchschnittliche_dichte(proben)
    print(f"Durchschnittliche Dichte: {durchschnitt:.2f} g/cm³")

    # Schritt 3: Bubble Sort anwenden
    sortierte_proben, tausch_count = bubble_sort(proben)
    print(f"Anzahl der Vertauschungen: {tausch_count}")

    # Schritt 4: Sortierte Proben ausgeben
    gib_sortierte_proben_aus(sortierte_proben)

    # Schritt 5: Visualisierung der Dichteverteilung
    visualisiere_dichteverteilung(sortierte_proben)

    # Schritt 6: Interaktive Abfrage der Dichte
    dichte_zu_name = erstelle_dichte_zu_name(proben)
    frage_dichte_ab(dichte_zu_name)

if __name__ == "__main__":
    main()

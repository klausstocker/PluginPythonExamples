# Drehung um einen beliebigen Punkt

## Lernziel

Eine Drehung um ein frei gewähltes Zentrum aus homogenen Translationen und
einer Rotation zusammensetzen. Die Reihenfolge der Matrixmultiplikation
verstehen und lokale von globalen Koordinaten unterscheiden.
Die Aufgabe knüpft an `rotation.py` und `homogen2d.py` aus dem Unterricht an.

## Aufgabe

Ein Werkstückpunkt soll in der xy-Ebene um ein gegebenes Zentrum gedreht werden.
Implementiere mit NumPy:

```python
def rotate_about(
    point: np.ndarray, center: np.ndarray, angle_deg: float
) -> np.ndarray | None:
    ...
```

`point` und `center` sind eindimensionale NumPy-Arrays mit jeweils zwei
Koordinaten in mm. `angle_deg` ist der Drehwinkel in Grad. Die positive x-Achse
zeigt nach rechts, die positive y-Achse nach oben. Positive Winkel drehen
gegen den Uhrzeigersinn. Das Zentrum kann an einer beliebigen Stelle liegen.

Gib den gedrehten Punkt als eindimensionales NumPy-Array der Form `(2,)`
mit seinen Weltkoordinaten zurück. Enthält eine Eingabe `nan`, `inf` oder
`-inf`, gib `None` zurück. Passende Datentypen und Arrayformen werden
vorausgesetzt. Verändere die übergebenen Arrays nicht.

Verwende homogene 3×3-Matrizen und verkette die benötigten Translationen und
die Rotation mit `@`. Rechne den Winkel mit `np.radians()` ins Bogenmaß um.
Runde innerhalb der Funktion nicht und gib dort nichts mit `print()` aus.
NumPy steht zur Verfügung.

Beispiel: Für `point = np.array([3.0, 2.0])`,
`center = np.array([1.0, 2.0])` und `angle_deg = 90.0`
ist das Ergebnis ungefähr `np.array([1.0, 4.0])`.

## Dateien

- `answer.py`: Musterlösung mit homogenen Matrizen und Beispielaufruf.
- `test_answer.py`: unabhängige skalare Referenz und acht Tests.
- `Frage_rotate_about_point.lto`: LeTTo-Frage mit Aufgabenstellung,
  Funktionsstarter und den Tests ohne lokalen Teststart.

## Voraussetzungen

Python 3.10 oder neuer und NumPy aus der repositoryweiten `requirements.txt`.
Installation im Repository-Hauptordner: `python -m pip install -r requirements.txt`.
Vorausgesetzt werden Funktionen, NumPy-Arrays, Winkelfunktionen und homogene
2D-Transformationen. Der Ordner ist eigenständig; `examples/common.py` und
ein lokales `dataset.py` werden für diese Funktionsaufgabe nicht benötigt.

## Ausführen und testen

Im Beispielordner:

```bash
python answer.py
python -m unittest test_answer.py
```

Vom Repository-Hauptordner:

```bash
python -m unittest discover -s examples/06_robotics/rotate_about_point -p "test_*.py"
```

## Hinweise für Lehrkräfte

Die Aufgabe gibt die Matrizen und ihre Verkettung nicht vor. Besprecht nach
der Bearbeitung `T(center) @ R(angle) @ T(-center)`: Beim Anwenden auf einen
Punkt wirkt die rechte Matrix zuerst. Die letzte homogene Koordinate ist `1`;
sie ist keine z-Koordinate. Die Rückgabe enthält nur x und y.

Die Referenz im Test berechnet dieselbe Geometrie unabhängig mit skalaren
Gleichungen. Feste Erwartungswerte prüfen die Drehrichtung und ein Zentrum
außerhalb des Ursprungs. Weitere Tests prüfen den unveränderten Mittelpunkt,
Abstandserhaltung, Rückdrehung und unveränderte Eingaben. Es wird mit absoluter
Toleranz `1e-10` mm verglichen. Tests prüfen Ergebnisse; die Verwendung von
Matrizen muss bei Bedarf zusätzlich im Quelltext kontrolliert werden.

Der Export folgt der bearbeiteten RTR-Vorlage mit Funktionsbewertung ohne
zusätzliche Datensatzwerte und ohne vorgeschriebene Bildschirmausgabe.
Die vollständige Musterlösung bleibt in `answer.py`. NumPy muss im Ziel
verfügbar sein. Ein lokaler Exporttest ersetzt keinen Import in LeTTo.

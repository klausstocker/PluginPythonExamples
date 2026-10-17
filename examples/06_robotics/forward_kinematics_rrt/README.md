# Vorwärtskinematik eines planaren RRT-Roboters

## Lernziel

Homogene 3×3-Matrizen für die Gelenkfolge Rotation–Rotation–Translation verketten,
lokale und globale Translation unterscheiden und die TCP-Pose berechnen.
Das Beispiel ist eine Variante des [RTR-Beispiels](../forward_kinematics_rtr/README.md).

## Aufgabe

```python
def forward_kinematics(
    r1: float, r2: float, d: float
) -> tuple[float, float, float] | None:
    ...
```

Die Drehwinkel `r1` und `r2` werden in Grad, der Ausfahrweg `d` in mm angegeben.
Die Parameter stehen in der Reihenfolge der Gelenke. Die Funktion gibt
`(x, y, phi)` zurück: TCP-Koordinaten in mm und Greiferorientierung in Grad.
Die Basis liegt im Ursprung, x zeigt nach rechts und y nach oben.
Positive Winkel drehen gegen den Uhrzeigersinn.

r1 dreht das erste Gelenk relativ zur Welt-x-Achse im Ursprung.
r2 dreht das zweite Gelenk relativ zum ersten am selben Punkt.
d verschiebt den Greifer entlang der durch beide Drehungen bestimmten lokalen
x-Achse. Es gibt keine zusätzliche feste Armlänge zwischen den Drehgelenken.

Der lokale TCP ist `[0, 1, 1]` in homogenen Koordinaten: 1 mm entlang der
positiven lokalen y-Achse des Greifers. Beide Drehgelenke können frei drehen;
`phi = r1 + r2` wird nicht normiert. Kollisionen werden nicht betrachtet.
Nicht endliche Eingaben oder ein Ausfahrweg außerhalb von `0 <= d <= 7`
liefern `None`. Andere Datentypen müssen nicht geprüft werden.

Schreibe `rotation(angle_deg)` mit `np.radians()` und erzeuge die homogenen
Matrizen als NumPy-Arrays. Verkette sie entsprechend der Gelenkfolge und
transformiere den TCP mit `T @ np.array([0, 1, 1])`. Gib die ersten beiden
Koordinaten als Python-`float` und die Orientierung als Tupel zurück.
Runde innerhalb der Funktion nicht und gib dort nichts aus.

Beispiel: `forward_kinematics(0.0, 0.0, 3.0)` liefert `(3.0, 1.0, 0.0)`.

## Dateien

- `answer.py`: Musterlösung, Rotationsfunktion und Beispielaufruf.
- `test_answer.py`: Matrixreferenz und acht Tests für Gelenkreihenfolge,
  Achsstellungen, relative Winkel, Grenzen und ungültige Eingaben.
- `Frage_forward_kinematics_rrt.lto`: LeTTo-Export mit Aufgabenstellung,
  Funktionsstarter und denselben Tests ohne lokalen Teststart.

## Voraussetzungen

Python 3.10 oder neuer und NumPy aus der repositoryweiten `requirements.txt`.
Installation im Repository-Hauptordner: `python -m pip install -r requirements.txt`.
Benötigt werden Grundlagen zu Funktionen, Tupeln, Winkeln und Matrixmultiplikation.
Das Beispiel ist eigenständig; `examples/common.py` und ein lokales `dataset.py`
werden für diese Funktionsaufgabe nicht benötigt.

## Ausführen und testen

Im Beispielordner:

```bash
python answer.py
python -m unittest test_answer.py
```

Vom Repository-Hauptordner:

```bash
python -m unittest discover -s examples/06_robotics/forward_kinematics_rrt -p "test_*.py"
```

## Hinweise für Lehrkräfte

Die `.lto` orientiert sich an der vom Benutzer bearbeiteten RTR-Datei: keine
ausgeschriebenen Matrizen und keine vorgegebene Verkettung in der Aufgabenstellung.
Die vollständige Lösung bleibt in `answer.py`. Neue LeTTo-IDs sind auf `0`
gesetzt; NumPy muss im Ziel verfügbar sein. Bewertet werden Rückgabewerte,
es gibt keine zusätzlichen Datensatzwerte oder eine vorgeschriebene Ausgabe.
Der Validator prüft Ergebnisse, nicht die Verwendung eines bestimmten Rechenwegs.

Für die Besprechung lautet die Verkettung `R(r1) @ R(r2) @ Tx(d)`.
Beim Anwenden auf einen Punkt wirkt die rechte Matrix zuerst. Da zwischen den
beiden Drehgelenken keine feste Translation liegt, gehen sie nur über ihre
Winkelsumme ein. Das ist eine bewusst einfache Variante ohne zusätzliche
Geometrieparameter. Als skalare Kontrolle (Winkel im Bogenmaß):

```text
x = d * cos(r1 + r2) - sin(r1 + r2)
y = d * sin(r1 + r2) + cos(r1 + r2)
```

Die festen Erwartungswerte im Test prüfen insbesondere die Lage der Translation
in der Kette. Die allgemeinen Stellungen werden zusätzlich mit der
Matrixreferenz verglichen. `assertAlmostEqual()` berücksichtigt Rundungsfehler.
Bei `d = 0` bleibt der TCP 1 mm vom Ursprung entfernt.

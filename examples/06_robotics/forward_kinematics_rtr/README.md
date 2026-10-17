# Vorwärtskinematik eines planaren RTR-Roboters

## Lernziel

Eine Funktion mit drei Eingaben und drei Rückgabewerten schreiben. Lokale und
globale Koordinaten unterscheiden, Rotation und Translation in der richtigen
Reihenfolge anwenden und die Position des Tool Centre Point (TCP) berechnen.

Das Beispiel basiert auf „Example 4: an RTR planar robot reaches a circle“ im
[Robotik-Skript](../../../Robotics_Script.md). Alle Angaben zur Geometrie stehen
auch hier, damit der Beispielordner unabhängig vom Skript verwendet werden kann.
Der TCP-Versatz beträgt hier 1 mm statt der 0.9 mm im Skript.

## Aufgabe

Ein RTR-Roboter bewegt sich in der xy-Ebene. RTR steht für
Rotation–Translation–Rotation. Schreibe folgende Funktion:

```python
def forward_kinematics(
    r1: float, d: float, r2: float
) -> tuple[float, float, float] | None:
    ...
```

Die Eingaben sind der Basiswinkel `r1` in Grad, der Ausfahrweg `d` in Millimetern
und der relative Handgelenkwinkel `r2` in Grad. Die Funktion gibt
`(x, y, phi)` zurück: die TCP-Position im Weltkoordinatensystem in Millimetern
und die absolute Greiferorientierung in Grad. Runde innerhalb der Funktion
nicht und gib dort nichts mit `print()` aus.

Es gelten folgende Konventionen:

- Die Basis liegt im Ursprung; die positive x-Achse zeigt nach rechts,
  die positive y-Achse nach oben. Positive Winkel drehen gegen den Uhrzeigersinn.
- `r1` dreht den Arm relativ zur positiven Welt-x-Achse.
- `d` verschiebt das Handgelenk entlang der bereits gedrehten lokalen x-Achse
  des Arms. Es gibt keine zusätzliche feste Armlänge. Es gilt `0 <= d <= 7` mm.
- `r2` dreht den Greifer relativ zum Arm. Die Orientierung `phi` bezeichnet
  die lokale x-Achse des Greifers relativ zur Welt-x-Achse.
- Der TCP liegt vom Handgelenk aus um `a = 1` mm entlang der lokalen
  **positiven y-Achse des Greifers** versetzt. TCP und Handgelenk sind daher
  unterschiedliche Punkte.
- Beide Drehgelenke können frei drehen. Gib `phi = r1 + r2` ohne Normierung
  auf einen bestimmten Winkelbereich zurück. Kollisionen werden nicht betrachtet.
- Bei nicht endlichen Eingaben (`nan`, `inf`, `-inf`) oder einem Ausfahrweg
  außerhalb des erlaubten Bereichs liefert die Funktion `None`.

1. Prüfe die Eingaben mit `math.isfinite()` und die Grenzen für `d`.
2. Schreibe eine Funktion `rotation(angle_deg)`, die den Winkel mit
   `np.radians()` umrechnet und eine homogene 3×3-Rotationsmatrix zurückgibt.
3. Erzeuge `T0 = rotation(r1)`, die Translationsmatrix `T1` für den Ausfahrweg
   und `T2 = rotation(r2)`.
4. Verkette die Matrizen mit `T = T0 @ T1 @ T2` und transformiere den lokalen
   TCP mit `point_world = T @ np.array([0, 1, 1])`.
5. Gib die ersten beiden Koordinaten als Python-`float` und die Orientierung
   `phi = r1 + r2` als Tupel zurück.

Die mathematischen Beziehungen sind (Winkelfunktionen verwenden Bogenmaß):

$$
R(\alpha) = \begin{bmatrix}
\cos\alpha & -\sin\alpha & 0\\
\sin\alpha & \cos\alpha & 0\\
0 & 0 & 1
\end{bmatrix}, \qquad
T_1 = \begin{bmatrix}1 & 0 & d\\0 & 1 & 0\\0 & 0 & 1\end{bmatrix}.
$$

$$
T = R(r_1)\,T_1\,R(r_2), \qquad
\begin{bmatrix}x\\y\\1\end{bmatrix}
= T\begin{bmatrix}0\\1\\1\end{bmatrix}, \qquad
\varphi = r_1 + r_2.
$$

Die letzte Koordinate `1` ermöglicht es, auch die Translation durch eine
Matrixmultiplikation auszudrücken. Beim Anwenden auf einen Punkt wirkt zuerst
die rechte Matrix: Greiferrotation, lokale Translation, Basisrotation.

Gelenkwerte aus dem Skript mit dem hier verwendeten TCP-Versatz von 1 mm:

```python
forward_kinematics(31.476839350, 5.745432969, 58.523160650)
# ungefähr (3.9, 3.0, 90.0)
```

Das Handgelenk liegt dabei ungefähr bei `(4.9, 3.0)` mm. Erst der gedrehte
TCP-Versatz führt zum Greifpunkt `(3.9, 3.0)` mm.

## Dateien

- `answer.py` enthält die Musterlösung mit homogenen Transformationsmatrizen,
  Geometriekonstanten und Beispielaufruf.
- `test_answer.py` prüft lokale Translation, gedrehten TCP-Versatz, relative
  Handgelenkwinkel, freie Drehwinkel, Ausfahrgrenzen und ungültige Eingaben.
  Die Referenzfunktion `correct()` verwendet ebenfalls homogene Matrizen mit
  `T = T0 @ T1 @ T2` und dem lokalen TCP `[0, 1, 1]`.
- `Frage_forward_kinematics_rtr.lto` enthält die importierbare LeTTo-Frage mit
  Aufgabenstellung, Funktionsstarter und den Tests aus `test_answer.py`.
  Bewertet werden die Rückgabewerte; es gibt keine zusätzlichen Datensatzwerte
  oder eine vorgeschriebene Bildschirmausgabe. NumPy muss im Ziel verfügbar sein.

## Voraussetzungen

Python 3.10 oder neuer und NumPy (bereits in `requirements.txt` enthalten).
Installation vom Repository-Hauptordner: `python -m pip install -r requirements.txt`.
Zusätzlich werden die Standardmodule `math` und `unittest` verwendet.
Grundkenntnisse zu Funktionen, Tupeln, Sinus, Kosinus, 2D-Rotationen und
Matrixmultiplikation mit dem NumPy-Operator `@`.
Die Eingaben sind Zahlen; eine Prüfung anderer Datentypen ist nicht Teil der Aufgabe.

## Ausführen und testen

Vom Repository-Hauptordner:

```bash
python examples/06_robotics/forward_kinematics_rtr/answer.py
python -m unittest discover -s examples/06_robotics/forward_kinematics_rtr -p "test_*.py"
```

Alternativ im Beispielordner:

```bash
python answer.py
python -m unittest test_answer.py
```

## Hinweise für Lehrkräfte

Gib den Lernenden die Aufgabenbeschreibung und die Tests; `answer.py` dient als
Musterlösung für Lehrkräfte. Als Start genügt die Funktionssignatur mit `pass`
und die Imports `import math` und `import numpy as np`.
Beim Ändern der Geometrie müssen die Konstanten,
die Testdaten und die Aufgabenbeschreibung gemeinsam angepasst werden.

Die Testwerte unterscheiden sich vom Beispielaufruf. Bekannte Achsstellungen
machen Vorzeichenfehler sichtbar; schräge Stellungen prüfen die Verkettung der
Bewegungen. `assertAlmostEqual()` berücksichtigt Rundungsfehler von Gleitkommazahlen.
Auch bei `d = 0` bleibt der TCP um 1 mm vom Ursprung entfernt.

Die Musterlösung verwendet wie `RTR_planar.py` die Verkettung
`T = T0 @ T1 @ T2` und eine Funktion `rotation(angle_deg)`. Das Referenzbeispiel
transformiert den Greiferursprung `[0, 0, 1]` sowie Punkte auf dessen Achsen
für eine Zeichnung. Hier wird der geforderte lokale TCP `[0, 1, 1]`
transformiert. Eine grafische Darstellung ist für diese Aufgabe nicht erforderlich.

Zum Vergleich können Lernende die TCP-Koordinaten auch direkt berechnen:
`x = d * cos(r1) - 1 * sin(r1 + r2)` und
`y = d * sin(r1) + 1 * cos(r1 + r2)` (Winkel im Bogenmaß).
Die Tests vergleichen allgemeine Stellungen mit der Matrixrechnung der
Referenzfunktion. Zusätzlich prüfen feste erwartete Koordinaten bekannte
Achsstellungen, den TCP-Versatz und die Ausfahrgrenzen.

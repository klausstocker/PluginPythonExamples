# Normalenvektor einer Werkstückfläche

## Lernziel

Aus drei räumlichen Punkten zwei Kantenvektoren bestimmen, ihr Kreuzprodukt
berechnen und einen Vektor normieren. Die Orientierung einer Flächennormale
und entartete Dreiecke erkennen. Die Aufgabe knüpft an Norm, Skalarprodukt
und Kreuzprodukt aus `test.py` im Unterricht an.

## Aufgabe

Drei Punkte beschreiben eine ebene Werkstückfläche. Ein Roboterwerkzeug soll
senkrecht zu dieser Fläche ausgerichtet werden. Implementiere mit NumPy:

```python
def surface_normal(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> np.ndarray | None:
    ...
```

`a`, `b` und `c` sind eindimensionale NumPy-Arrays mit jeweils drei
Weltkoordinaten in mm. Verwende ein rechtshändiges Koordinatensystem.
Passende Datentypen und Arrayformen werden vorausgesetzt.

Gib einen Einheitsnormalenvektor als eindimensionales NumPy-Array der Form
`(3,)` zurück. Seine Richtung ist durch die Reihenfolge `AB × AC` festgelegt:
Bei Vertauschung von B und C kehrt sich das Vorzeichen um. Der Normalenvektor
ist einheitenlos und hat die Länge 1.

Verwende `np.cross()` und `np.linalg.norm()`. Berechne zunächst das Kreuzprodukt
der beiden Kantenvektoren. Ist dessen Länge höchstens `1e-12` mm², behandle
das Dreieck als entartet und gib `None` zurück. Das umfasst insbesondere
zusammenfallende oder kollineare Punkte. Die Grenze ist eine feste absolute
Toleranz für diese Aufgabe.

Enthält eine Eingabe `nan`, `inf` oder `-inf`, gib ebenfalls `None` zurück.
Verändere die übergebenen Arrays nicht. Runde innerhalb der Funktion nicht
und gib dort nichts mit `print()` aus. NumPy steht zur Verfügung.

Beispiel: Für `a = np.array([1.0, 2.0, 3.0])`,
`b = np.array([4.0, 2.0, 3.0])` und `c = np.array([1.0, 6.0, 3.0])`
ist das Ergebnis `np.array([0.0, 0.0, 1.0])`.

## Dateien

- `answer.py`: Musterlösung mit Kreuzprodukt, Normierung und Beispielaufruf.
- `test_answer.py`: Referenz über die Komponentenformel und neun Tests.
- `Frage_surface_normal.lto`: LeTTo-Frage mit Aufgabenstellung,
  Funktionsstarter und den Tests ohne lokalen Teststart.

## Voraussetzungen

Python 3.10 oder neuer und NumPy aus der repositoryweiten `requirements.txt`.
Installation im Repository-Hauptordner: `python -m pip install -r requirements.txt`.
Vorausgesetzt werden Funktionen, Vektordifferenzen, Kreuzprodukt, Skalarprodukt
und Vektorlänge. Der Ordner ist eigenständig; `examples/common.py` und ein
lokales `dataset.py` werden für diese Funktionsaufgabe nicht benötigt.

## Ausführen und testen

Im Beispielordner:

```bash
python answer.py
python -m unittest test_answer.py
```

Vom Repository-Hauptordner:

```bash
python -m unittest discover -s examples/06_robotics/surface_normal -p "test_*.py"
```

## Hinweise für Lehrkräfte

Die Punktreihenfolge bestimmt die Richtung eindeutig. Ohne diese Festlegung
wären beide entgegengesetzten Einheitsnormalen geometrisch richtig.
Eine Flächennormale allein legt noch keine vollständige Werkzeugorientierung
fest: Die Drehung um die Normalenrichtung bleibt frei.

Die Referenz berechnet das Kreuzprodukt unabhängig über seine Komponenten.
Bekannte Koordinatenebenen und eine schräge Ebene liefern feste Erwartungswerte.
Weitere Tests prüfen die Länge 1, Orthogonalität zu beiden Kanten, Orientierung,
Translations- und Skalierungsverhalten, Entartung, die Toleranzgrenze und
unveränderte Eingaben. Der Vergleich verwendet absolute Toleranz `1e-10`.

Die Entartungsgrenze bezieht sich auf den Betrag des Kreuzprodukts, also die
doppelte Dreiecksfläche. Sie ist keine Winkeltoleranz und hängt vom Maßstab
des Dreiecks ab. Für Messdaten wäre eine an den Maßstab angepasste Behandlung
eine mögliche Erweiterung. Hier bleibt die absolute Grenze Teil der Aufgabe.

Der Export folgt der bearbeiteten RTR-Vorlage mit Funktionsbewertung ohne
zusätzliche Datensatzwerte und ohne vorgeschriebene Bildschirmausgabe.
Die vollständige Musterlösung bleibt in `answer.py`. NumPy muss im Ziel
verfügbar sein. Ein lokaler Exporttest ersetzt keinen Import in LeTTo.

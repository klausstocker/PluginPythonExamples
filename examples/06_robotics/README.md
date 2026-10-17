# 6. Robotik

Selbstständige Beispiele zu Berechnungen und Bewegungen von Robotern.

## Beispiele

1. [Inverse Kinematik eines planaren Zweiachsroboters](inverse_kinematics_2d/README.md): Aus einer Zielposition `(x, y)` die Gelenkwinkel `(alpha, beta)` berechnen.
2. [Vorwärtskinematik eines planaren RTR-Roboters](forward_kinematics_rtr/README.md): Aus Basiswinkel, Ausfahrweg und Handgelenkwinkel die TCP-Position und Greiferorientierung berechnen.
3. [Vorwärtskinematik eines planaren Zweiachsroboters](forward_kinematics_2d/README.md): Aus den beiden Gelenkwinkeln die Endpunktposition `(x, y)` berechnen.
4. [Inverse Kinematik eines planaren RTR-Roboters](inverse_kinematics_rtr/README.md): Aus TCP-Position und Greiferorientierung den Basiswinkel, Ausfahrweg und Handgelenkwinkel berechnen.
5. [Vorwärtskinematik eines planaren TRR-Roboters](forward_kinematics_trr/README.md): Eine Translation entlang der Welt-x-Achse und zwei anschließende Drehungen verketten.
6. [Vorwärtskinematik eines planaren RRT-Roboters](forward_kinematics_rrt/README.md): Zwei Drehungen und eine anschließende Translation entlang der lokalen x-Achse verketten.
7. [Drehung um einen beliebigen Punkt](rotate_about_point/README.md): Einen Werkstückpunkt mit homogenen Matrizen um ein frei gewähltes Zentrum drehen.
8. [Normalenvektor einer Werkstückfläche](surface_normal/README.md): Aus drei räumlichen Punkten eine orientierte Einheitsnormale berechnen.

## Tests

Die Testbefehle stehen im jeweiligen Beispiel-README. Alle Beispiele:

```bash
python -m unittest test_all_examples.py
```

Für dieses Kapitel wird Python 3.10 oder neuer benötigt. Die Beispiele mit
homogenen Transformationsmatrizen und Flächennormalen verwenden zusätzlich NumPy aus der
repositoryweiten `requirements.txt`.

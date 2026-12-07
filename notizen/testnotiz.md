---
titel: "Testnotiz: Hallo Welt in Python und C++"
untertitel: "Prüfung der Build-Kette Markdown → LaTeX → PDF"
tags:
  - test
  - pandoc
  - python
  - cpp
---

# Einleitung

**KI:** Claude Opus 5.5, überarbeitet von Claude Fable 5.2, von Jan Unger gepromptet und korrigiert · **Version:** 2026-11-27

Ein „Hallo Welt“-Programm ist das kleinste vollständige Programm einer Sprache: Es gibt einen Text aus und zeigt dabei, wie Quelltext übersetzt oder interpretiert wird (Grundlagen in [[Grundlagen der Programmierung#Algorithmen|Grundlagen der Programmierung]]). In Python schreibt `print()` seine Argumente in den Textstrom `file`, ohne diese Angabe nach `sys.stdout` (Python Software Foundation 2026, Abschn. print). In C++ steuert das Objekt `std::cout` aus `<iostream>` die Ausgabe über den Standardstrom `stdout` von C (cppreference.com o. J.).

# Begriffe

Jedes „Hallo Welt“-Programm setzt zwei Begriffe voraus:

> Ein Algorithmus ist eine endliche Menge genau beschriebener Anweisungen, die unter Verwendung vorgegebener Anfangsdaten in einer genau festgelegten Reihenfolge ausgeführt werden müssen, um die Lösung eines Problems in endlich vielen Schritten zu ermitteln.
>
> — Kaiser & Guddat (2014, S. 24)

> Ein Programm ist eine eindeutige, formalisierte Beschreibung von Algorithmen und Datenstrukturen, die durch einen automatischen Übersetzungsprozess auf einem Computer ablauffähig ist.
>
> — Kaiser & Guddat (2014, S. 30)

Das „Hallo Welt“-Programm ist danach ein Algorithmus mit genau einer Anweisung: Gib den Text aus.

# Quelltext

## Python

```python
# hallo.py – Ausgabe auf die Standardausgabe
def main() -> None:
    print("Hallo Welt!")


if __name__ == "__main__":
    main()
```

Aufruf im Terminal:

```bash
python3 hallo.py   # übersetzt beim Start in Bytecode und führt ihn aus
```

## C++

```cpp
// hallo.cpp – Ausgabe über den Ausgabestrom std::cout
#include <iostream>

int main()
{
    std::cout << "Hallo Welt!" << '\n';
    return 0;  // 0 meldet dem Betriebssystem: erfolgreich beendet
}
```

Übersetzen und starten:

```bash
g++ -std=c++17 -Wall -Wextra -o hallo hallo.cpp && ./hallo   # && startet ./hallo nur, wenn das Übersetzen fehlerfrei war
```

Als Markdown-Notiz festgehalten:

```markdown
# Hallo Welt
Ausgabe von `hallo.py` und `hallo`: **Hallo Welt!**
```

## Ausgabe im Terminal

Beide Programme liefern dieselbe Ausgabe:

![Terminal-Sitzung: Python direkt, C++ nach dem Übersetzen](images/hallo-welt-terminal.svg){width=70%}

## Ablauf im Überblick

![Ablauf vom Quelltext zur Ausgabe in C++ (Compiler, Linker) und Python (Interpreter)](images/hallo-welt-ablauf.svg){width=100%}

# Python und C++ im Vergleich

Merkmale [KI-Ergänzung]:

| Merkmal            | Python                | C++                         |
|:-------------------|:----------------------|:----------------------------|
| Ausführung         | Interpreter           | Compiler + Linker           |
| Typisierung        | dynamisch             | statisch                    |
| Dateiendung        | `.py`                 | `.cpp`                      |
| Ausgabebefehl      | `print()`             | `std::cout <<`              |
| Zeilen „Hallo Welt“ | 1 (minimal)          | 5 (minimal)                 |

Messwerte (Claude 2026, Messreihe 1):

| Programm      | Dateigröße | Startzeit      | Speicher        |
|:--------------|-----------:|---------------:|----------------:|
| `hallo.py`    | \qty{132}{\byte}       | \qty{28}{\milli\second}  | \qty{8,0}{\mebi\byte}  |
| `hallo` (C++) | \qty{17,6}{\kilo\byte} | \qty{3,5}{\milli\second} | \qty{0,63}{\mebi\byte} |

: Startzeit: Median aus 30 Starts; Speicher: größter belegter Arbeitsspeicher

# Werkzeuge und Ablauf

Werkzeuge:

- Editor oder IDE
- Übersetzer
  - C++: Compiler `g++` mit Linker
  - Python: Interpreter `python3`

Schritte:

1. Quelltext schreiben
2. Übersetzen (nur C++)
3. Programm starten
4. Ausgabe prüfen

Erledigt:

- [x] Python-Version ausgeben
- [x] C++-Version übersetzen
- [ ] Ausgabe in eine Datei umleiten

# Formeln

Die Laufzeit der Ausgabe wächst linear mit der Textlänge $n$, \(T(n) = \mathcal{O}(n)\).

Gaußsche Summenformel:

$$
\sum_{k=1}^{n} k = \frac{n\,(n+1)}{2}
$$

Ohmsches Gesetz und Leistung:

$$
\begin{aligned}
U &= R \cdot I \\
P &= U \cdot I = \frac{U^2}{R}
\end{aligned}
$$

Mit $U = \qty{12}{\volt}$ und $R = 4{,}7\,\mathrm{k}\Omega$ folgen $I \approx \qty{2,55}{\milli\ampere}$ und $P \approx \qty{30,6}{\milli\watt}$.

Determinante und bestimmtes Integral:

$$
\mathbf{A} = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}, \qquad
\det \mathbf{A} = -2, \qquad
\int_0^{\pi} \sin x \,\mathrm{d}x = 2
$$

# Merkpunkte

> [!note] Unterschied im Ablauf
>
> - Python übersetzt beim Start selbst in Bytecode, ein eigener Übersetzungsschritt entfällt.
> - C++ erzeugt vorab ein eigenständiges Programm in Maschinencode.

> [!warning] Achtung
>
> Fehlt in C++ das `#include <iostream>`, bricht der Compiler mit `use of undeclared identifier 'std'` ab (Claude 2026, Messreihe 2).

> [!tip] Tipp
>
> `g++ -Wall -Wextra` meldet mehr Warnungen und findet so Fehler früher.

# Aufgabe

## Aufgabe A1

Ändere beide Programme so, dass sie „Hallo Jan!“ ausgeben. Welche Zeile ändert sich jeweils?

<details>
<summary>Lösung</summary>

In Python ändert sich nur das Argument von `print()`:

```python
print("Hallo Jan!")
```

In C++ ändert sich die Zeichenkette hinter `std::cout <<`; danach muss neu übersetzt werden.

</details>

# Literaturverzeichnis

Claude (2026): *Hallo Welt in Python und C++.* Messung der KI Claude Opus 5.5 (Anthropic). Messreihe 1: Dateigröße (`stat`), Startzeit (`time.perf_counter`, Median aus 30 Starts) und größter belegter Arbeitsspeicher (`resource.getrusage`, `ru_maxrss`) von `hallo.py` und `hallo`. Messreihe 2: Übersetzen ohne `#include <iostream>`. Intel Core i5-10600, macOS 26.7.3, Python 3.14.10, Apple clang 21.0.0. 27.11.2026.

cppreference.com (o. J.): *std::cout, std::wcout.* Online unter [cppreference.com](https://en.cppreference.com/w/cpp/io/cout). Abgerufen am 27.11.2026.

Kaiser, U.; Guddat, M. (2014): *C/C++. Das umfassende Lehrbuch.* 5. Aufl. Bonn: Galileo Press. ISBN 978-3-8362-2757-5.

Python Software Foundation (2026): *Built-in functions.* Python 3.15.2 documentation, Stand 27.11.2026. Online unter [docs.python.org](https://docs.python.org/3/library/functions.html). Abgerufen am 27.11.2026.

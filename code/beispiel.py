def mittlere_geschwindigkeit(strecke_m: float, zeit_s: float) -> float:
    """Gibt die mittlere Geschwindigkeit in Metern pro Sekunde zurück."""
    # Ungültige Zeiten abfangen, bevor geteilt wird
    if zeit_s <= 0:
        raise ValueError("Die Zeit muss grösser als null sein")
    return strecke_m / zeit_s


print(mittlere_geschwindigkeit(12.5, 2.5))  # Ergebnis für das Beispiel: 5.0

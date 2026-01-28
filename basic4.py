import math
from dataclasses import dataclass, asdict
from typing import List, Optional

@dataclass
class Star:
    name: str
    mass_solar: float
    lum_solar: float

@dataclass
class Body:
    system: str
    name: str
    kind: str  # "planet" or "moon"
    mass_earth: float
    radius_earth: float
    a_au: float          # for moons: use AU equivalent or leave None and store km separately
    e: float

def earth_flux_ratio(lum_solar: float, a_au: float) -> float:
    """Stellar flux relative to Earth."""
    return lum_solar / (a_au ** 2)

def hill_radius_au(a_au: float, m_planet_earth: float, m_star_solar: float) -> float:
    """Hill radius in AU (approx)."""
    M_earth_in_Msun = 3.003e-6
    m_planet_solar = m_planet_earth * M_earth_in_Msun
    return a_au * (m_planet_solar / (3.0 * m_star_solar)) ** (1.0 / 3.0)

# ---- Your 4 starter systems ----
systems = {
    "Balmorra": Star("Balmorra A", mass_solar=0.85, lum_solar=0.45),
    "Voss":     Star("Voss A",     mass_solar=0.92, lum_solar=0.75),
    "Taris":    Star("Taris A",    mass_solar=1.15, lum_solar=1.60),
    "Rishi":    Star("Rishi A",    mass_solar=1.00, lum_solar=1.00),
}

planets: List[Body] = [
    Body("Balmorra", "Balmorra", "planet", mass_earth=1.05, radius_earth=1.02, a_au=0.67, e=0.02),
    Body("Voss",     "Voss",     "planet", mass_earth=1.10, radius_earth=1.03, a_au=1.03, e=0.04),
    Body("Taris",    "Taris",    "planet", mass_earth=1.25, radius_earth=1.07, a_au=1.27, e=0.01),
    Body("Rishi",    "Rishi",    "planet", mass_earth=0.95, radius_earth=0.99, a_au=0.92, e=0.05),
]

print("=== Quick sanity ===")
for p in planets:
    s = systems[p.system]
    flux = earth_flux_ratio(s.lum_solar, p.a_au)
    hz_eq = math.sqrt(s.lum_solar)
    rh = hill_radius_au(p.a_au, p.mass_earth, s.mass_solar)
    print(f"{p.system:8}  Star L={s.lum_solar:.2f}  a={p.a_au:.2f} AU  Flux={flux:.2f}xEarth  HZeq={hz_eq:.2f} AU  Hill~{rh*1.496e8:.2f} million km")

# Optional: write a simple CSV you can copy into your workflow
import csv
with open("accurate_kotor_bodies.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(asdict(planets[0]).keys()))
    w.writeheader()
    for p in planets:
        w.writerow(asdict(p))

print("\nWrote accurate_kotor_bodies.csv")

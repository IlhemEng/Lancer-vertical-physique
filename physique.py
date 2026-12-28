import math


class LancerVertical:
    def __init__(self, v0: float, g: float = 9.81):
        if v0 <= 0:
            raise ValueError("v0 doit être strictement positif.")
        if g <= 0:
            raise ValueError("g doit être strictement positif.")
        self._v0 = float(v0)
        self._g = float(g)

    @property
    def v0(self) -> float:
        return self._v0

    @property
    def g(self) -> float:
        return self._g

    def temps_montee(self) -> float:
        return self._v0 / self._g

    def hauteur_maximale(self) -> float:
        return (self._v0 ** 2) / (2 * self._g)

    def temps_vol_total(self) -> float:
        return 2 * self.temps_montee()

    def vitesse_impact(self) -> float:
        return -self._v0

    def __repr__(self) -> str:
        return f"LancerVertical(v0={self._v0}, g={self._g})"


if __name__ == "__main__":
    lancer = LancerVertical(v0=15.0, g=9.81)
    t_montee = lancer.temps_montee()
    h_max = lancer.hauteur_maximale()
    t_vol = lancer.temps_vol_total()
    v_impact = lancer.vitesse_impact()

    print(f"t_montee = {t_montee:.4f} s")
    print(f"h_max    = {h_max:.4f} m")
    print(f"t_vol    = {t_vol:.4f} s")
    print(f"v_impact = {v_impact:.4f} m/s")

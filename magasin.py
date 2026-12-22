# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================

# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================



from abc import ABC, abstractmethod


class RegistreVentes:
    """Registre unique contenant l'ensemble des ventes."""

    _instance: "RegistreVentes | None" = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._ventes = []
        return cls._instance

    def enregistrer(self, employe_nom: str, montant: float, categorie: str) -> None:
        self._ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})

    def total_par_categorie(self) -> dict[str, float]:
        totaux: dict[str, float] = {}
        for vente in self._ventes:
            categorie = vente["categorie"]
            totaux[categorie] = totaux.get(categorie, 0.0) + vente["montant"]
        return totaux

    def historique(self) -> list[dict[str, str | float]]:
        return [vente.copy() for vente in self._ventes]

    def ventes_par_employe(self, employe_nom: str) -> float:
        return sum(
            vente["montant"] for vente in self._ventes
            if vente["employe"] == employe_nom
        )

    def transactions_par_employe(self, employe_nom: str) -> int:
        return sum(
            1 for vente in self._ventes
            if vente["employe"] == employe_nom
        )


class ComposantVentes(ABC):
    """Interface commune aux feuilles et composites de ventes."""

    @abstractmethod
    def ventes_totales(self) -> float:
        raise NotImplementedError

    @abstractmethod
    def nombre_transactions(self) -> int:
        raise NotImplementedError


class CompositeVentes(ComposantVentes):
    """Implémentation partagée des opérations d'un composite."""

    def __init__(self, nom: str):
        self._nom = nom
        self._enfants: list[ComposantVentes] = []

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter(self, composant: ComposantVentes) -> None:
        self._enfants.append(composant)

    def ventes_totales(self) -> float:
        return sum(enfant.ventes_totales() for enfant in self._enfants)

    def nombre_transactions(self) -> int:
        return sum(enfant.nombre_transactions() for enfant in self._enfants)

    def _afficher_enfants(self, indent: int) -> None:
        for enfant in self._enfants:
            enfant.afficher(indent + 1)


# ============================================================
# Employe
# ============================================================

class Employe(ComposantVentes):
    def __init__(self, nom: str):
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        return RegistreVentes().ventes_par_employe(self._nom)

    def nombre_transactions(self) -> int:
        return RegistreVentes().transactions_par_employe(self._nom)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


# ============================================================
# Succursale
# ============================================================

class Succursale(CompositeVentes):
    def __init__(self, nom: str):
        super().__init__(nom)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏬 Succursale : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        self._afficher_enfants(indent)


# ============================================================
# Region
# ============================================================

class Region(CompositeVentes):
    def __init__(self, nom: str):
        super().__init__(nom)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🗺️ Région : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        self._afficher_enfants(indent)


# ============================================================
# Compagnie
# ============================================================

class Compagnie(CompositeVentes):
    def __init__(self, nom: str):
        super().__init__(nom)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏢 Compagnie : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        self._afficher_enfants(indent)


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    registre = RegistreVentes()
    # Ventes
    registre.enregistrer("Alice", 59.99, "Jeux vidéo")
    registre.enregistrer("Alice", 24.50, "Cartes à collectionner")
    registre.enregistrer("Bob",   89.99, "Jeux vidéo")
    registre.enregistrer("Carol", 44.00, "Jeux de société")
    registre.enregistrer("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter(alice)
    montreal.ajouter(bob)

    laval = Succursale("Laval")
    laval.ajouter(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter(montreal)
    quebec.ajouter(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {registre.total_par_categorie()}")

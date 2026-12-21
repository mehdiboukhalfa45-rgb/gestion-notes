"""Fonctions de calcul pour la gestion de notes."""


def moyenne(notes):
    """Retourne la moyenne d'une liste de notes (0 si la liste est vide)."""
    if not notes:
        return 0
    return sum(notes) / len(notes)


def moyenne_ponderee(notes, coefficients):
    """Retourne la moyenne pondérée de notes selon leurs coefficients."""
    if len(notes) != len(coefficients) or not notes:
        raise ValueError("Notes et coefficients doivent avoir la même taille (non vide).")
    return sum(n * c for n, c in zip(notes, coefficients)) / sum(coefficients)

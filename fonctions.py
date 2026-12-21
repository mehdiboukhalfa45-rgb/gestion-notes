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


def mention(moy):
    """Retourne la mention correspondant à une moyenne sur 20."""
    if moy >= 16:
        return "Très bien"
    if moy >= 14:
        return "Bien"
    if moy >= 12:
        return "Assez bien"
    if moy >= 10:
        return "Passable"
    return "Insuffisant"


def meilleure_note(notes):
    """Retourne la meilleure note, ou None si la liste est vide."""
    return max(notes) if notes else None

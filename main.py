"""Programme principal : saisie des notes et affichage du bilan."""
from fonctions import moyenne_ponderee, moyenne, mention, meilleure_note


def saisir_matieres():
    """Demande à l'utilisateur les matières, notes et coefficients."""
    matieres = {}
    while True:
        nom = input("Matière (vide pour terminer) : ").strip()
        if not nom:
            break
        try:
            note = float(input(f"  Note de {nom} (/20) : "))
            coef = float(input(f"  Coefficient de {nom} : "))
        except ValueError:
            print("  Valeur invalide, matière ignorée.")
            continue
        if not 0 <= note <= 20 or coef <= 0:
            print("  Note hors de [0, 20] ou coefficient <= 0, matière ignorée.")
            continue
        matieres[nom] = (note, coef)
    return matieres


def afficher_bilan(matieres):
    """Affiche le bilan complet."""
    notes = [n for n, _ in matieres.values()]
    coefs = [c for _, c in matieres.values()]
    moy = moyenne_ponderee(notes, coefs)
    print("\n--- Bilan ---")
    for nom, (note, coef) in matieres.items():
        print(f"{nom:<15} {note:>5.2f}/20  (coef {coef:g})")
    print(f"Moyenne simple    : {moyenne(notes):.2f}")
    print(f"Moyenne pondérée  : {moy:.2f}")
    print(f"Meilleure note    : {meilleure_note(notes):.2f}")
    print(f"Mention           : {mention(moy)}")


if __name__ == "__main__":
    donnees = saisir_matieres()
    if donnees:
        afficher_bilan(donnees)
    else:
        print("Aucune matière saisie.")

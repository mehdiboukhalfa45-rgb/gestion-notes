"""Tests unitaires (lancer avec : python -m unittest)."""
import unittest
from fonctions import moyenne, moyenne_ponderee, mention, meilleure_note


class TestFonctions(unittest.TestCase):
    def test_moyenne(self):
        self.assertEqual(moyenne([10, 20]), 15)
        self.assertEqual(moyenne([]), 0)

    def test_moyenne_ponderee(self):
        self.assertAlmostEqual(moyenne_ponderee([10, 20], [1, 3]), 17.5)
        with self.assertRaises(ValueError):
            moyenne_ponderee([10], [1, 2])

    def test_mention(self):
        self.assertEqual(mention(17), "Très bien")
        self.assertEqual(mention(10), "Passable")
        self.assertEqual(mention(5), "Insuffisant")

    def test_meilleure_note(self):
        self.assertEqual(meilleure_note([8, 15, 12]), 15)
        self.assertIsNone(meilleure_note([]))


if __name__ == "__main__":
    unittest.main()

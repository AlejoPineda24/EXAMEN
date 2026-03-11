import unittest
from src.funciones import calcular_prom_notas


class TestPromNotas(unittest.TestCase):

    def test_vacio(self):
        self.assertEqual(calcular_prom_notas([]), 0)

    def test_notas_bajas(self):
        self.assertEqual(calcular_prom_notas([0, 0, 0]), 0)

    def test_notas_altas(self):
        self.assertEqual(calcular_prom_notas([5, 4, 4]), 4.33)


if __name__ == "__main__":
    unittest.main()
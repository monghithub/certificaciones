import unittest

from avisador import Avisador


class CanalFalso:
    """Doble de prueba: guarda lo enviado en lugar de enviarlo."""

    def __init__(self) -> None:
        self.enviados: list[str] = []

    def enviar(self, destino: str, texto: str) -> None:
        self.enviados.append(f"{destino}: {texto}")


class AvisadorTest(unittest.TestCase):
    def test_avisa_a_cada_cliente(self) -> None:
        canal = CanalFalso()
        avisados = Avisador(canal).avisar_retraso(["ana", "luis"], 2)
        self.assertEqual(2, avisados)
        self.assertEqual("ana: Tu pedido llega con 2 días de retraso", canal.enviados[0])

    def test_sin_clientes_no_envia_nada(self) -> None:
        canal = CanalFalso()
        Avisador(canal).avisar_retraso([], 2)
        self.assertEqual([], canal.enviados)

    def test_rechaza_dias_no_positivos(self) -> None:
        avisador = Avisador(CanalFalso())
        with self.assertRaises(ValueError):
            avisador.avisar_retraso(["ana"], 0)


if __name__ == "__main__":
    unittest.main()

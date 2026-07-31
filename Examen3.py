import math

# =====================================================================
# CÓDIGO REFRACTORIZADO Y DEFENSIVO (SUT)
# =====================================================================
def calcular_precio_final(precio, descuento):
    """
    Calcula el precio final aplicando un porcentaje de descuento.
    Incluye validación estricta de tipos de datos, finitud numérica y rangos.
    """
    # 1. Validación de tipos (excluye booleanos explicitamente porque bool hereda de int)
    if type(precio) not in (int, float) or type(descuento) not in (int, float):
        return "Datos inválidos"

    # 2. Validación de valores especiales (NaN, +Inf, -Inf)
    if not math.isfinite(precio) or not math.isfinite(descuento):
        return "Datos inválidos"

    # 3. Validación de rangos de negocio
    if precio < 0 or descuento < 0 or descuento > 100:
        return "Datos inválidos"

    # 4. Cálculo final
    resultado = precio - (precio * (descuento / 100.0))
    return float(resultado)


# =====================================================================
# SUITE DE PRUEBAS DE CAJA NEGRA
# =====================================================================
class TestCajaNegraAvanzado(unittest.TestCase):

    # -----------------------------------------------------------------
    # 1. PRUEBAS DE FUNCIONALIDAD NORMAL Y CLASES VÁLIDAS (ECP / TC)
    # -----------------------------------------------------------------
    def test_tc01_descuento_estandar_enteros(self):
        """TC-01: Precio y descuento enteros estándar dentro de rango."""
        self.assertEqual(calcular_precio_final(100, 20), 80.0)

    def test_tc02_descuento_estandar_flotantes(self):
        """TC-02: Precio y descuento con valores decimales/flotantes."""
        self.assertAlmostEqual(calcular_precio_final(99.99, 15.5), 84.49155, places=5)

    # -----------------------------------------------------------------
    # 2. PRUEBAS DE VALORES LÍMITE (BVA) Y FRONTERAS PRECISAS
    # -----------------------------------------------------------------
    def test_tc03_limite_precio_cero(self):
        """TC-03: Límite inferior de precio = 0."""
        self.assertEqual(calcular_precio_final(0, 50), 0.0)

    def test_tc04_limite_descuento_cero_porciento(self):
        """TC-04: Límite inferior de descuento = 0%."""
        self.assertEqual(calcular_precio_final(150.50, 0), 150.50)

    def test_tc05_limite_descuento_cien_porciento(self):
        """TC-05: Límite superior de descuento = 100%."""
        self.assertEqual(calcular_precio_final(500, 50), 0.0)

    def test_tc06_bva_precio_sub_cero(self):
        """TC-06: BVA Precio ligeramente menor a cero (-0.000001)."""
        self.assertEqual(calcular_precio_final(-0.000001, 10), "Datos inválidos")

    def test_tc07_bva_descuento_sub_cero(self):
        """TC-07: BVA Descuento ligeramente menor a cero (-0.000001)."""
        self.assertEqual(calcular_precio_final(100, -0.000001), "Datos inválidos")

    def test_tc08_bva_descuento_sobre_cien(self):
        """TC-08: BVA Descuento ligeramente superior a cien (100.000001)."""
        self.assertEqual(calcular_precio_final(1000, 100.000001), "Datos inválidos")

    # -----------------------------------------------------------------
    # 3. PRUEBAS DE ROBUSTEZ Y PRUEBAS ADVERSARIAS 
    # -----------------------------------------------------------------
    def test_tc09_tipo_cadena_en_precio(self):
        """TC-09: Control de tipo String en parámetro precio."""
        self.assertEqual(calcular_precio_final("100", 200), "Datos inválidos")

    def test_tc10_tipo_cadena_en_descuento(self):
        """TC-10: Control de tipo String en parámetro descuento."""
        self.assertEqual(calcular_precio_final(100, "20%"), "Datos inválidos")

    def test_tc11_tipo_none(self):
        """TC-11: Control de valor NoneType."""
        self.assertEqual(calcular_precio_final(None, 10), "Datos inválidos")
        self.assertEqual(calcular_precio_final(100, None), "Datos inválidos")

    def test_tc12_tipo_booleano(self):
        """TC-12: Control de tipos booleanos (True/False)."""
        self.assertEqual(calcular_precio_final(True, 20), "Datos inválidos")
        self.assertEqual(calcular_precio_final(100, False), "Datos inválidos")

    def test_tc13_estructuras_de_datos(self):
        """TC-13: Control de colecciones (Listas, Tuplas, Diccionarios)."""
        self.assertEqual(calcular_precio_final([100], 10), "Datos inválidos")
        self.assertEqual(calcular_precio_final(100, {'desc': 10}), "Datos inválidos")

    # -----------------------------------------------------------------
    # 4. PRUEBAS DE VALORES NO FINITOS (IEEE 754 SPECIAL FLOATS)
    # -----------------------------------------------------------------
    def test_tc14_valores_nan(self):
        """TC-14: Inyección de NaN (Not a Number)."""
        self.assertEqual(calcular_precio_final(float('nan'), 20), "Datos inválidos")
        self.assertEqual(calcular_precio_final(100, float('nan')), "Datos inválidos")

    def test_tc15_valores_infinito(self):
        """TC-15: Inyección de Infinito (+Inf y -Inf)."""
        self.assertEqual(calcular_precio_final(float('inf'), 10), "Datos inválidos")
        self.assertEqual(calcular_precio_final(1000, float('-inf')), "Datos inválidos")


if __name__ == '__main__':
    unittest.main(verbosity=2)
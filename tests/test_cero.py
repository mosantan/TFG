import numpy as np
import algoritmos

# test de prueba inicial para ver que está todo bien instalado y que se reconoce
# algoritmos como un paquete y no como carpeta simple

# Función de prueba (debe empezar por test_ para que pytest la detecte)

def test_humo():
    assert np.array([1, 2]).size == 2 and algoritmos is not None  # Verifica que todo funciona sin errores


# En la terminal ejecutar python -m pytest para comprobar si funciona
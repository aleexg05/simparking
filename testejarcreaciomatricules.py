import os

from simulaciodades.simulaciodadestest import generar_matricules_png


# Carpeta arrel del projecte.
carpeta_projecte = os.path.dirname(os.path.abspath(__file__))

# Fitxer que conté les matrícules.
fitxer_matricules = os.path.join(
    carpeta_projecte,
    'simulaciodades',
    'data',
    'matricules.txt'
)

# Carpeta on es desaran les imatges generades.
directori_sortida = os.path.join(
    carpeta_projecte,
    'matriculestest'
)

# Carpeta que conté les imatges dels frontals.
carpeta_frontals = os.path.join(
    carpeta_projecte,
    'simulaciodades',
    'matricules',
    'frontal'
)

# Comprovem que existeix el fitxer de matrícules.
if not os.path.isfile(fitxer_matricules):
    raise FileNotFoundError(
        f"No s'ha trobat el fitxer de matrícules: {fitxer_matricules}"
    )

# Generem les imatges de les matrícules.
generar_matricules_png(
    fitxer_matricules,
    True,
    directori_sortida,
    carpeta_frontals
)

print(f"Imatges generades a: {directori_sortida}")
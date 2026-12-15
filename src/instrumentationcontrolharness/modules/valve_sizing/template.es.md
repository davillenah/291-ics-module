# Introducción

Este documento presenta el dimensionamiento de @@VALVES@@ válvulas de control en servicio de líquido: el coeficiente de caudal que necesita cada una en su caudal máximo y mínimo, y la medida del catálogo @@CATALOGUE@@ que lo aloja.

# Datos de diseño

Cada válvula se declara con su servicio, la densidad del líquido y la caída de presión asignada a la válvula en el caudal máximo y en el mínimo. La medida se elige para que el caudal máximo no supere el @@HIGHEST@@ % del Cv nominal, y se controla que el mínimo no quede por debajo del @@LOWEST@@ % (@@OPENING_SOURCE@@).

# Metodología general de cálculo

El coeficiente de caudal se obtiene de su definición, el caudal de agua en m³/h que pasa con 1 bar de caída de presión:

$$K_v = Q\,\sqrt{\frac{\rho/\rho_0}{\Delta p}} \qquad C_v = 1{,}156\,K_v$$

Donde:

- $Q$: caudal del líquido, en m³/h.
- $\rho$: densidad del líquido, en kg/m³; $\rho_0 = 1000$ kg/m³, la del agua de referencia.
- $\Delta p$: caída de presión en la válvula, en bar.
- $C_v$: coeficiente en galones estadounidenses por minuto con 1 psi de caída, por conversión de unidades.

Se adopta la menor medida del catálogo cuyo Cv nominal, afectado por la apertura máxima, aloja el Cv requerido en el caudal máximo. La apertura se estima como la fracción del Cv nominal, que corresponde a una característica lineal.

# Desarrollo del cálculo

@@TABLE@@

# Resultados

@@SIZED@@ de @@VALVES@@ válvulas tienen una medida del catálogo dentro del rango de apertura declarado.

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- Definición de los coeficientes de caudal Kv y Cv.
- Catálogo de válvulas, densidades, caídas de presión y rango de apertura declarados por el proyecto.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son las válvulas con su servicio, densidad, caudales y caídas de presión, el catálogo con el Cv nominal de cada medida y el rango de apertura.

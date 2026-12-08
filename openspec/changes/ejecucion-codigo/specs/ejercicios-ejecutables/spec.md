## ADDED Requirements

### Requirement: Ejercicios de escribir código
El sistema SHALL ofrecer ejercicios de tipo `ejecutar` en los que el usuario escribe código a partir de una plantilla y la consola lo comprueba contra las pruebas declaradas por el autor.

#### Scenario: Solución correcta
- **WHEN** el usuario envía un código que pasa todas las pruebas
- **THEN** el ejercicio se marca como correcto y se muestra la explicación

#### Scenario: Solución incorrecta
- **WHEN** el código falla alguna prueba
- **THEN** el ejercicio se marca como incorrecto y se muestran las pruebas visibles que han fallado, sin revelar las ocultas

### Requirement: Ejecución aislada
El código del usuario SHALL ejecutarse aislado de la consola, sin acceso a red ni a sus datos, con límites de tiempo, memoria y tamaño de salida.

#### Scenario: Bucle infinito
- **WHEN** el código no termina dentro del límite de tiempo
- **THEN** la ejecución se interrumpe, el ejercicio se marca como incorrecto y la consola sigue respondiendo

### Requirement: Solución de referencia comprobada
El validador SHALL ejecutar la solución de referencia de cada ejercicio `ejecutar` y fallar si no pasa todas sus pruebas.

#### Scenario: Pruebas mal escritas
- **WHEN** la solución de referencia no pasa una prueba
- **THEN** el validador informa del ejercicio y de la prueba que falla

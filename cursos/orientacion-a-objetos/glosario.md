# Glosario: Programación orientada a objetos

Términos del curso en orden alfabético, con sus variantes en inglés y en español. **Fichero generado** con `python scripts/generar_glosario.py` a partir de `glosario.yaml`: no lo edites a mano; edita el YAML y vuelve a generarlo. Los servicios se ordenan sin los prefijos «Amazon» y «AWS» (Amazon S3 aparece en la S).

Total: 95 términos.

## Símbolos

- **\_\_eq\_\_ y \_\_hash\_\_**. *Concepto.* Métodos especiales de Python para la igualdad (==) y el hash. Definir \_\_eq\_\_ sin \_\_hash\_\_ deja la clase sin hash, y sus objetos no pueden ir en conjuntos ni como claves.
  - Referencia: <https://docs.python.org/3/reference/datamodel.html#object.__hash__>

## A

- **Acción de limpieza** (Cleaner, weakref.finalize, finalize). *Técnica.* Código que se ejecuta cuando un objeto se libera (Cleaner en Java, weakref.finalize en Python), como red de seguridad si nadie llamó a close(). No sustituye a cerrar de forma explícita.
  - Referencia: <https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ref/Cleaner.html>
- **Acoplamiento**. *Métrica.* Grado en que una clase depende de los detalles de otras. Con bajo acoplamiento, cambiar una clase obliga a tocar pocas más.
  - Referencia: <https://dev.java/learn/language/oop/classes/>
- **Agregación**. *Concepto.* Asociación de tipo «todo-parte» en la que las partes existen por su cuenta y pueden pertenecer a varios todos, como un equipo y sus miembros.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-classes/>
- **Agregado** (agregados, raíz del agregado). *Concepto.* Grupo de entidades y valores que se tratan como una unidad, con una entidad raíz que es la única puerta de entrada y protege los invariantes del conjunto.
  - Referencia: <https://dev.java/learn/language/oop/records/>
- **Alias de referencias**. *Concepto.* Situación en la que dos variables apuntan al mismo objeto. Un cambio hecho a través de una se ve desde la otra.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#a-word-about-names-and-objects>
- **Anotación de Java** (anotaciones de Java). *Concepto.* Metadato que se pega a clases, métodos o campos (@Override, @Columna). Con RetentionPolicy.RUNTIME se puede leer al ejecutar con reflexión.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/annotations/>
- **Antipatrón** (antipatrones). *Concepto.* Solución frecuente que parece razonable pero causa más problemas de los que resuelve, como el objeto dios o el modelo anémico.
  - Referencia: <https://dev.java/learn/language/oop/classes/>
- **Asociación**. *Concepto.* Relación en la que un objeto conoce a otro y le envía mensajes, sin que ninguno dependa del otro para existir.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-classes/>
- **Atributo** (atributos, campo, campos). *Concepto.* Variable que pertenece a un objeto y guarda parte de su estado. En Java se llama campo (\*field\*); en Python, atributo de instancia.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-classes/>

## B

- **Borrado de tipos** (type erasure). *Concepto.* En Java, el compilador comprueba los parámetros de tipo y después los elimina: en ejecución, Pila<String> y Pila<Integer> son la misma clase.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/generics/erasure.html>

## C

- **Cierre léxico** (cierres léxicos, closure). *Concepto.* Función que recuerda variables del entorno en que se creó. En Java, las variables capturadas deben ser efectivamente finales.
  - Referencia: <https://docs.python.org/3/howto/functional.html>
- **Clase** (clases). *Concepto.* Definición de un tipo de objeto, con sus atributos y métodos. A partir de una clase se crean tantas instancias como haga falta.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-classes/>
- **Clase abstracta** (clases abstractas). *Concepto.* Clase que no se puede instanciar y puede dejar métodos sin implementar para sus subclases. En Java se marca con abstract; en Python hereda de ABC y usa @abstractmethod.
  - Usar cuando: Varias subclases comparten código y solo difieren en algunos pasos.
  - No usar cuando: Solo quieres fijar un contrato sin código común; usa una interfaz o un protocolo.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/IandI/abstract.html>
- **Clase sellada** (sealed, clases selladas, interfaz sellada). *Concepto.* En Java (desde 17), clase o interfaz que enumera con permits las únicas subclases permitidas. Con un switch de patrones, el compilador exige cubrirlas todas.
  - Usar cuando: El conjunto de variantes es cerrado y conocido (formas, estados, resultados).
  - No usar cuando: Terceros deben poder añadir variantes; usa una interfaz abierta.
  - Referencia: <https://openjdk.org/jeps/409>
- **Cohesión**. *Métrica.* Grado en que lo que hay dentro de una clase trabaja junto con un mismo propósito. Alta cohesión: sus métodos usan sus atributos y cambian por el mismo motivo.
  - Referencia: <https://dev.java/learn/language/oop/classes/>
- **Coincidencia de patrones** (pattern matching, match). *Técnica.* Comprobar la forma de un valor y extraer sus partes en un solo paso: switch con patrones de tipo y de record en Java 21+, y match en Python 3.10+.
  - Referencia: <https://openjdk.org/jeps/441>
- **Comodín de tipo** (comodines, wildcard, ? extends, ? super). *Concepto.* En Java, ? en un tipo genérico. ? extends T admite subtipos de T para leer (covarianza); ? super T admite supertipos para escribir (contravarianza).
  - Usar cuando: Un método lee o escribe en colecciones de tipos relacionados.
  - No usar cuando: El método lee y escribe a la vez en la misma colección; usa un tipo concreto.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/generics/wildcards.html>
- **Comportamiento de un objeto**. *Concepto.* Lo que un objeto sabe hacer, expresado en sus métodos. Puede consultar o cambiar su estado y pedir cosas a otros objetos.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Composición**. *Concepto.* Relación «todo-parte» fuerte en la que el todo crea y posee sus partes, que no tienen sentido fuera de él, como un pedido y sus líneas.
  - Usar cuando: La parte solo existe dentro del todo o quieres reutilizar comportamiento sin heredar.
  - No usar cuando: Las partes se comparten entre varios objetos; es una agregación o una asociación.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-classes/>
- **Constructor** (constructores). *Concepto.* Código que se ejecuta al crear un objeto para darle un estado inicial válido. En Java tiene el nombre de la clase; en Python es el método `\_\_init\_\_`.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/calling-methods-constructors/>
- **Conteo de referencias**. *Técnica.* Técnica de CPython: cada objeto cuenta cuántas referencias apuntan a él y se libera en cuanto llega a cero. No libera ciclos, de los que se encarga el módulo gc.
  - Referencia: <https://docs.python.org/3/library/gc.html>
- **Contrato** (contratos, precondición, postcondición). *Concepto.* Lo que un método exige (precondiciones), lo que garantiza al terminar (postcondiciones) y lo que el objeto mantiene siempre (invariantes).
  - Referencia: <https://dev.java/learn/language/oop/inheritance/polymorphism/>
- **Copia defensiva** (copias defensivas). *Técnica.* Copiar un objeto mutable al recibirlo o al devolverlo, para que nadie de fuera pueda cambiar el estado interno a través de una referencia compartida.
  - Usar cuando: Un objeto recibe o expone listas, fechas u otros objetos mutables.
  - No usar cuando: Lo recibido ya es inmutable (List.copyOf, tuple, frozenset); copiarlo no aporta.
  - Referencia: <https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html>

## D

- **dataclass** (dataclasses). *Concepto.* Decorador de Python que genera \_\_init\_\_, \_\_repr\_\_ y \_\_eq\_\_ a partir de los atributos anotados. Con frozen=True impide asignar y genera \_\_hash\_\_.
  - Usar cuando: Clases que sobre todo guardan datos.
  - No usar cuando: La clase tiene reglas complejas de construcción o mucho comportamiento; escríbela a mano.
  - Referencia: <https://docs.python.org/3/library/dataclasses.html>
- **Decorador (patrón)** (patrón decorador). *Técnica.* Patrón que añade comportamiento a un objeto envolviéndolo en otro con la misma interfaz. No confundir con los decoradores de Python (@), aunque se parecen en la idea.
  - Usar cuando: Quieres combinar comportamientos opcionales sin crear una subclase por combinación.
  - No usar cuando: Solo hay una variante; añádela a la clase.
  - Referencia: <https://dev.java/learn/language/oop/interfaces/>
- **Delegación** (delegar). *Técnica.* Reutilizar comportamiento guardando un objeto y pasándole el trabajo, en lugar de heredar de su clase. Es la forma habitual de composición.
  - Usar cuando: Quieres reutilizar parte del comportamiento de otra clase sin aceptar toda su interfaz.
  - No usar cuando: El objeto es de verdad un caso particular del otro y debe poder usarse en su lugar; hereda.
  - Referencia: <https://dev.java/learn/language/oop/inheritance/>
- **Depurador** (depuradores). *Técnica.* Herramienta que detiene un programa en un punto (punto de ruptura) para inspeccionar variables y avanzar paso a paso. Python incluye `pdb`; Java, `jdb`, y los IDE ofrecen el suyo.
  - Usar cuando: El estado de un objeto no es el que esperas y no sabes en qué paso cambia.
  - No usar cuando: Basta ver un valor una vez; un `print` o un registro es más rápido.
  - Referencia: <https://docs.python.org/3/library/pdb.html>
- **Descriptor** (descriptores). *Técnica.* Objeto de Python con \_\_get\_\_, \_\_set\_\_ o \_\_delete\_\_ que, puesto como atributo de clase, controla el acceso a ese atributo en las instancias. property está hecho con descriptores.
  - Usar cuando: Varios atributos comparten la misma regla de validación o cálculo.
  - No usar cuando: Es un solo atributo; usa una property.
  - Referencia: <https://docs.python.org/3/howto/descriptor.html>
- **Despacho dinámico**. *Concepto.* Elección, al ejecutar, del método que corresponde a la clase real del objeto que recibe el mensaje, no al tipo declarado de la variable.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/IandI/polymorphism.html>
- **Despacho múltiple** (despacho simple). *Concepto.* Elección del método según el tipo real de varios argumentos. Java y Python solo hacen despacho simple (por el receptor); el múltiple se simula con doble despacho o con despacho por tipo.
  - Referencia: <https://docs.python.org/3/library/functools.html#functools.singledispatch>
- **Doble de prueba** (dobles de prueba, canal falso). *Técnica.* Objeto que sustituye a una dependencia real en una prueba (por ejemplo, un canal que guarda los mensajes en lugar de enviarlos).
  - Usar cuando: La dependencia es lenta, tiene efectos externos o es difícil de preparar.
  - No usar cuando: La dependencia es un objeto de valor o rápida y sin efectos; usa la real.
  - Referencia: <https://docs.python.org/3/library/unittest.mock.html>
- **Doble despacho**. *Técnica.* Técnica para elegir el método por el tipo real de dos objetos con dos llamadas virtuales seguidas: forma.aceptar(visitante) y visitante.visitar(this).
  - Referencia: <https://dev.java/learn/language/oop/interfaces/>
- **Duck typing**. *Concepto.* Estilo de Python en el que importa si un objeto tiene los métodos que se usan, no de qué clase es: «si camina como un pato y grazna como un pato, es un pato».
  - Referencia: <https://docs.python.org/3/glossary.html#term-duck-typing>

## E

- **Encapsulación**. *Técnica.* Ocultar el estado interno de un objeto y permitir cambiarlo solo a través de sus métodos, para que el objeto pueda mantener sus reglas.
  - Usar cuando: El objeto tiene reglas sobre sus datos (invariantes) que nadie de fuera debe poder saltarse.
  - No usar cuando: Es un simple contenedor de datos sin reglas; usa un record o una dataclass.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html>
- **Entidad** (entidades). *Concepto.* Objeto con identidad que se mantiene aunque cambien sus datos, como un cliente o un pedido. Se compara por su identificador, no por sus valores.
  - Referencia: <https://dev.java/learn/language/oop/records/>
- **equals y hashCode** (equals, hashCode). *Concepto.* Métodos de Object en Java que definen la igualdad de valor y el número para tablas hash. Si dos objetos son iguales según equals, deben dar el mismo hashCode.
  - Referencia: <https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html>
- **Estado de un objeto**. *Concepto.* Valores de los atributos de un objeto en un momento dado. Cambia cuando el objeto ejecuta métodos que lo modifican.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Estrategia** (patrón estrategia). *Técnica.* Patrón que encapsula un algoritmo intercambiable detrás de una interfaz, para elegir cuál usar sin cambiar a quien lo usa.
  - Usar cuando: Hay varias formas de hacer lo mismo y se elige al ejecutar.
  - No usar cuando: Solo hay una forma y no se prevé otra; una función basta.
  - Referencia: <https://dev.java/learn/language/oop/interfaces/>
- **Excepción comprobada** (excepciones comprobadas, checked exception). *Concepto.* En Java, excepción que el compilador obliga a capturar o declarar con throws (subclases de Exception que no lo son de RuntimeException). Python no tiene esta distinción.
  - Referencia: <https://dev.java/learn/language/annotations-exceptions/exceptions/>

## F

- **Fábrica** (patrón fábrica, método de fábrica). *Técnica.* Patrón que aparta la decisión de qué clase concreta crear: quien pide el objeto no usa new ni conoce la clase.
  - Usar cuando: La clase concreta depende de datos (una configuración, un nombre).
  - No usar cuando: Siempre se crea la misma clase; un constructor basta.
  - Referencia: <https://dev.java/learn/language/oop/interfaces/>

## G

- **Genéricos** (genérico, genérica, parámetro de tipo). *Concepto.* Clases y métodos con parámetros de tipo (Pila<T>, Pila[T]) que trabajan con cualquier tipo manteniendo la comprobación de tipos.
  - Referencia: <https://dev.java/learn/language/fp/generics/>

## H

- **Herencia**. *Técnica.* Relación por la que una subclase recibe los atributos y métodos de su superclase y puede añadir o cambiar comportamiento. Expresa «es un».
  - Usar cuando: La subclase es de verdad un caso particular de la superclase y puede usarse en su lugar.
  - No usar cuando: Solo quieres reutilizar código; usa composición.
  - Referencia: <https://dev.java/learn/language/oop/inheritance/>
- **Herencia frágil**. *Concepto.* Problema de heredar de una clase cuyo funcionamiento interno no controlas: un cambio o un detalle de la superclase rompe la subclase, como un método masivo que no pasa por el que sobrescribiste.
  - Referencia: <https://dev.java/learn/language/oop/inheritance/>

## I

- **Identidad de un objeto**. *Concepto.* Propiedad por la que un objeto es distinto de cualquier otro aunque tengan el mismo estado. Se compara con `==` en Java y con `is` en Python.
  - Referencia: <https://docs.python.org/3/reference/datamodel.html#objects-values-and-types>
- **Inmutabilidad** (inmutable, inmutables). *Concepto.* Propiedad de un objeto cuyo estado no cambia después de construirlo. Para «cambiarlo» se crea otro objeto con los valores nuevos.
  - Usar cuando: El objeto representa un valor, se comparte entre partes del programa o se usa como clave.
  - No usar cuando: El objeto debe evolucionar con identidad propia (una cuenta, un pedido); usa una entidad con métodos que validen.
  - Referencia: <https://dev.java/learn/language/oop/records/>
- **Instancia** (instancias). *Concepto.* Objeto concreto creado a partir de una clase. Cada instancia tiene su propio estado.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#instance-objects>
- **Interfaz** (interfaces, interface). *Concepto.* Contrato que enumera métodos sin fijar cómo se hacen. Una clase de Java declara que lo cumple con implements y puede cumplir varios.
  - Usar cuando: Quieres que clases sin relación se puedan usar igual.
  - No usar cuando: Hay código común que repartir; añade una clase abstracta.
  - Referencia: <https://dev.java/learn/language/oop/interfaces/>
- **Interfaz funcional** (interfaces funcionales). *Concepto.* En Java, interfaz con un solo método abstracto (Runnable, Function, Predicate). Una lambda o una referencia a método la implementa.
  - Referencia: <https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/package-summary.html>
- **Invariante** (invariantes). *Concepto.* Condición que el estado de un objeto cumple siempre que se observa desde fuera, como «el saldo nunca es negativo». La comprueban el constructor y los métodos que cambian el estado.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-classes/>
- **Inyección de dependencias**. *Técnica.* Dar a un objeto sus dependencias desde fuera (normalmente en el constructor) en lugar de que las cree él, para poder cambiarlas, también en las pruebas.
  - Usar cuando: Una clase necesita colaboradores que pueden cambiar o que hay que sustituir al probar.
  - No usar cuando: La dependencia es un detalle interno que nunca cambia, como una lista propia.
  - Referencia: <https://dev.java/learn/language/oop/interfaces/>

## L

- **Lambda** (lambdas, expresión lambda). *Concepto.* Función anónima que se escribe en línea (x -> x \* 2 en Java, lambda x: x \* 2 en Python). En Java implementa una interfaz funcional.
  - Referencia: <https://dev.java/learn/language/fp/lambdas/>
- **Ley de Deméter** (Deméter). *Técnica.* Regla de diseño: un método solo habla con su propio objeto, sus atributos, sus parámetros y los objetos que crea, no con los objetos que estos devuelven (evita cadenas como a.b().c().d()).
  - Usar cuando: Una cadena de llamadas atraviesa varios objetos para llegar a un dato.
  - No usar cuando: La cadena recorre objetos de valor o una API fluida pensada para encadenar; no hay acoplamiento que evitar.
  - Referencia: <https://dev.java/learn/language/oop/classes/>

## M

- **Mensaje** (mensajes). *Concepto.* Petición que un objeto hace a otro para que ejecute uno de sus métodos. En Java y Python se escribe como una llamada `objeto.metodo(argumentos)`.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Metaclase** (metaclases). *Técnica.* Clase cuyas instancias son clases (en Python, type por defecto). Permite intervenir al crear una clase. Para casi todo bastan \_\_init\_subclass\_\_ o un decorador de clase.
  - Usar cuando: Necesitas cambiar cómo se construye la propia clase y lo demás no basta.
  - No usar cuando: Basta registrar o validar subclases; usa \_\_init\_subclass\_\_ o un decorador de clase.
  - Referencia: <https://docs.python.org/3/reference/datamodel.html#metaclasses>
- **Método** (métodos). *Concepto.* Función definida en una clase que trabaja sobre una instancia. Recibe el objeto de forma implícita (`this` en Java) o explícita (`self` en Python).
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/defining-methods/>
- **Método default** (métodos default, default). *Concepto.* Método con cuerpo en una interfaz de Java (desde Java 8). Si una clase hereda el mismo default de dos interfaces, debe sobrescribirlo y puede elegir con Interfaz.super.metodo().
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/IandI/defaultmethods.html>
- **Miembro de clase** (miembros de clase, static, atributo de clase, método de clase, métodos de clase). *Concepto.* Atributo o método que pertenece a la clase y no a cada instancia. En Java se marca con static; en Python son los atributos definidos en la clase y los métodos con @classmethod o @staticmethod.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/javaOO/classvars.html>
- **Mixin** (mixins). *Técnica.* Clase pequeña que aporta un comportamiento a otras por herencia múltiple y no se usa sola, como un ReprMixin que añade \_\_repr\_\_.
  - Usar cuando: Varias clases sin relación comparten un comportamiento pequeño y sin estado.
  - No usar cuando: El comportamiento necesita estado propio o es grande; usa composición.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#multiple-inheritance>
- **Modelo anémico** (anémico). *Concepto.* Antipatrón en que las clases del dominio solo tienen datos (getters y setters) y las reglas viven en servicios aparte, lejos de los datos que protegen.
  - Referencia: <https://dev.java/learn/language/oop/classes/>
- **Modificador de acceso** (modificadores de acceso, visibilidad). *Concepto.* Palabra de Java que fija desde dónde se puede usar un miembro: private (solo la clase), sin modificador (el paquete), protected (paquete y subclases) y public (cualquiera). Python no tiene modificadores, solo convenciones.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html>
- **MRO** (orden de resolución de métodos). *Concepto.* Method resolution order: lista de clases en que Python busca un método, calculada con el algoritmo C3. super() sigue el MRO, no la superclase directa.
  - Referencia: <https://docs.python.org/3/howto/mro.html>

## N

- **Name mangling**. *Concepto.* En Python, un atributo con dos guiones bajos delante (\_\_x) se renombra a \_Clase\_\_x para evitar choques con subclases. No es una protección de acceso.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#private-variables>
- **null y None**. *Concepto.* Valor que indica que una variable no apunta a ningún objeto (`null` en Java, `None` en Python). Enviarle un mensaje provoca `NullPointerException` en Java y `AttributeError` en Python.
  - Referencia: <https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/NullPointerException.html>

## O

- **Objeto** (objetos). *Concepto.* Unidad del programa con estado (sus datos), comportamiento (lo que sabe hacer) e identidad (es ese y no otro, aunque haya otro igual).
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Objeto de valor** (objetos de valor, value object). *Concepto.* Objeto definido solo por sus valores, sin identidad propia: dos objetos de 5 € son intercambiables. Suele ser inmutable y comparar por valor.
  - Referencia: <https://dev.java/learn/language/oop/records/>
- **Objeto dios** (clase dios, god object). *Concepto.* Antipatrón: una clase que sabe y hace demasiado, de la que dependen casi todas las demás.
  - Referencia: <https://dev.java/learn/language/oop/classes/>
- **Observador** (patrón observador). *Técnica.* Patrón en el que un objeto avisa a sus suscriptores cuando ocurre algo, sin conocerlos.
  - Usar cuando: Varias partes deben reaccionar a un evento sin que el emisor dependa de ellas.
  - No usar cuando: Hay un único receptor fijo; una llamada directa es más clara.
  - Referencia: <https://dev.java/learn/language/oop/interfaces/>

## P

- **Patrón de diseño** (patrones de diseño, patrón). *Técnica.* Solución con nombre para un problema de diseño que se repite, descrita de forma que se pueda adaptar. El catálogo clásico es el de Gamma, Helm, Johnson y Vlissides (1994).
  - Referencia: <https://dev.java/learn/language/oop/classes/>
- **Pide, no preguntes** (Tell, don't ask). *Técnica.* Idea de diseño: en lugar de pedir datos a un objeto para decidir fuera, pídele que haga el trabajo o que responda la pregunta concreta, porque tiene los datos.
  - Referencia: <https://dev.java/learn/language/oop/classes/>
- **Polimorfismo**. *Concepto.* Capacidad de tratar objetos de clases distintas a través de una misma interfaz, de modo que cada uno responde al mensaje a su manera.
  - Referencia: <https://dev.java/learn/language/oop/inheritance/polymorphism/>
- **Principio de sustitución de Liskov** (Liskov, sustitución de Liskov). *Técnica.* Un subtipo debe poder usarse en cualquier lugar donde se espera su tipo base sin romper lo que este promete: no exige más en las entradas ni garantiza menos en las salidas.
  - Usar cuando: Decides si una subclase es de verdad un caso particular de su superclase.
  - No usar cuando: La relación es solo de reutilizar código; compón en lugar de heredar.
  - Referencia: <https://dev.java/learn/language/oop/inheritance/polymorphism/>
- **Programación estructurada**. *Técnica.* Estilo que organiza el programa en secuencias, condiciones, bucles y funciones, con los datos separados del código que los usa.
  - Usar cuando: Scripts y programas pequeños con pocos datos compartidos.
  - No usar cuando: Muchas funciones tocan los mismos datos y sus reglas se dispersan; agrúpalos en objetos.
  - Referencia: <https://docs.python.org/3/tutorial/controlflow.html>
- **Programación orientada a objetos** (POO, orientación a objetos). *Técnica.* Forma de organizar un programa en objetos que reúnen datos y el código que trabaja con ellos, y que colaboran enviándose mensajes.
  - Usar cuando: El dominio tiene entidades con estado que cambian con el tiempo y conviene proteger sus reglas.
  - No usar cuando: El problema es una transformación de datos sin estado; basta una función o un estilo funcional.
  - Referencia: <https://dev.java/learn/language/oop/classes/>
- **Propiedad de Python** (property). *Técnica.* Atributo calculado con @property que se lee y asigna como un atributo normal pero ejecuta métodos, por ejemplo para validar el valor.
  - Usar cuando: Necesitas validar o calcular un atributo sin cambiar cómo lo usa el código cliente.
  - No usar cuando: El cálculo es lento o tiene efectos; usa un método con nombre de verbo.
  - Referencia: <https://docs.python.org/3/builtins/functions.html#property>
- **Protocolo de Python** (Protocol, protocolos). *Concepto.* Clase de typing.Protocol que describe los métodos que debe tener un objeto. Cualquier clase con esos métodos lo cumple sin declararlo (subtipado estructural).
  - Referencia: <https://peps.python.org/pep-0544/>
- **Prueba unitaria** (pruebas unitarias). *Técnica.* Prueba automática de una clase o un método aislados, rápida y sin dependencias externas. En Java se suele escribir con JUnit; en Python, con unittest o pytest.
  - Referencia: <https://docs.junit.org/current/user-guide/>

## R

- **Recolección de basura** (recolector de basura, garbage collector). *Concepto.* Liberación automática de la memoria de los objetos que ya no se pueden alcanzar. Java usa recolectores con trazado; CPython cuenta referencias y añade un recolector de ciclos.
  - Referencia: <https://docs.oracle.com/en/java/javase/25/gctuning/>
- **record** (records). *Concepto.* Clase de Java (desde Java 16) para datos inmutables: declara sus componentes y el compilador genera constructor, accesores, equals, hashCode y toString.
  - Usar cuando: Modelas un objeto de valor o datos que viajan entre capas.
  - No usar cuando: Necesitas estado que cambie o herencia de implementación; usa una clase normal.
  - Referencia: <https://dev.java/learn/language/oop/records/>
- **Referencia** (referencias). *Concepto.* Valor que señala a un objeto. Una variable de tipo objeto guarda una referencia, no el objeto, así que asignarla a otra variable no copia el objeto.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-objects/>
- **Referencia débil** (referencias débiles, WeakReference, weakref). *Concepto.* Referencia que no impide liberar el objeto. Sirve para cachés y registros que no deben mantener vivo lo que apuntan.
  - Usar cuando: Quieres asociar datos a objetos sin alargar su vida (cachés, observadores).
  - No usar cuando: Necesitas que el objeto siga vivo; usa una referencia normal.
  - Referencia: <https://docs.python.org/3/library/weakref.html>
- **Reflexión** (reflection). *Técnica.* Inspeccionar y usar al ejecutar las clases, campos y métodos de un programa (getDeclaredFields, invoke). Base de marcos de inyección, serialización y pruebas.
  - Usar cuando: Escribes código genérico que trabaja con clases que no conoce al compilar.
  - No usar cuando: Conoces las clases: llama a sus métodos directamente; la reflexión es lenta, frágil y salta la encapsulación.
  - Referencia: <https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/reflect/package-summary.html>
- **Representación textual** (toString, \_\_repr\_\_, \_\_str\_\_). *Concepto.* Texto que describe un objeto. En Java lo da toString(); en Python, \_\_repr\_\_ (para programadores) y \_\_str\_\_ (para usuarios; si falta, se usa \_\_repr\_\_).
  - Referencia: <https://docs.python.org/3/reference/datamodel.html#object.__repr__>

## S

- **Sobrecarga** (sobrecargar). *Técnica.* En Java, varios métodos con el mismo nombre y distintos parámetros; el compilador elige uno según los tipos declarados. Python no la tiene y usa valores por defecto o singledispatchmethod.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/javaOO/methods.html>
- **Sobrescritura** (sobrescribir, override). *Técnica.* Redefinir en una subclase un método heredado con la misma firma para cambiar su comportamiento. En Java se marca con @Override.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/IandI/override.html>
- **SOLID**. *Técnica.* Cinco principios de diseño orientado a objetos: responsabilidad única, abierto/cerrado, sustitución de Liskov, segregación de interfaces e inversión de dependencias. Se tratan a fondo en «Informática Básica».
  - Referencia: <https://dev.java/learn/language/oop/classes/>
- **Subtipado estructural**. *Concepto.* Un tipo es subtipo de otro si tiene sus métodos, sin declararlo. Es el modelo de los protocolos de Python y del duck typing.
  - Referencia: <https://peps.python.org/pep-0544/>
- **Subtipado nominal**. *Concepto.* Un tipo es subtipo de otro porque lo declara (extends, implements). Es el modelo de Java y de las clases de Python.
  - Referencia: <https://dev.java/learn/language/oop/interfaces/>
- **super**. *Concepto.* Forma de llamar desde una subclase al constructor o a un método de su superclase. En Java, super(...) y super.metodo(); en Python, super().\_\_init\_\_(...) y super().metodo().
  - Referencia: <https://docs.python.org/3/builtins/functions.html#super>
- **Superclase** (superclases, clase base, subclase, subclases). *Concepto.* Clase de la que hereda otra (la subclase). En Java se indica con extends; en Python, entre paréntesis tras el nombre de la clase.
  - Referencia: <https://dev.java/learn/language/oop/inheritance/>

## T

- **this y self**. *Concepto.* Referencia al objeto que está ejecutando el método. En Java es la palabra reservada `this` y es implícita; en Python es el primer parámetro del método, llamado `self` por convención.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#random-remarks>
- **try-with-resources y with** (try-with-resources, gestor de contexto). *Técnica.* Construcciones que cierran un recurso al salir del bloque, haya error o no: try-with-resources con AutoCloseable en Java y with con un gestor de contexto (\_\_enter\_\_ y \_\_exit\_\_) en Python.
  - Usar cuando: El objeto abre algo que hay que cerrar: ficheros, conexiones, bloqueos.
  - No usar cuando: El objeto no reserva nada que haya que liberar.
  - Referencia: <https://docs.python.org/3/reference/datamodel.html#context-managers>

## U

- **UML**. *Técnica.* Lenguaje unificado de modelado. Su diagrama de clases dibuja cada clase con sus atributos y métodos y las relaciones entre clases con líneas y símbolos. Lo mantiene el OMG.
  - Referencia: <https://www.omg.org/spec/UML/>

## V

- **Varianza** (covarianza, contravarianza, invarianza, covariante, contravariante, invariante de tipo). *Concepto.* Cómo se relacionan los tipos genéricos según sus parámetros. Covariante: Lista de Perro sirve como de Animal (solo lectura). Contravariante: al revés (solo escritura). Invariante: ni una ni otra.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/generics/inheritance.html>
- **Visitante** (patrón visitante, visitor). *Técnica.* Patrón que añade operaciones a una jerarquía cerrada sin tocar sus clases: cada operación es un visitante con un método por clase.
  - Usar cuando: La jerarquía es estable y se añaden operaciones a menudo.
  - No usar cuando: Se añaden clases a menudo; cada clase nueva obliga a tocar todos los visitantes.
  - Referencia: <https://dev.java/learn/language/oop/interfaces/>

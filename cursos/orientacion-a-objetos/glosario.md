# Glosario: Programación orientada a objetos

Términos del curso en orden alfabético, con sus variantes en inglés y en español. **Fichero generado** con `python scripts/generar_glosario.py` a partir de `glosario.yaml`: no lo edites a mano; edita el YAML y vuelve a generarlo. Los servicios se ordenan sin los prefijos «Amazon» y «AWS» (Amazon S3 aparece en la S).

Total: 17 términos.

## A

- **Alias de referencias**. *Concepto.* Situación en la que dos variables apuntan al mismo objeto. Un cambio hecho a través de una se ve desde la otra.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#a-word-about-names-and-objects>
- **Atributo** (atributos, campo, campos). *Concepto.* Variable que pertenece a un objeto y guarda parte de su estado. En Java se llama campo (*field*); en Python, atributo de instancia.
  - Referencia: <https://dev.java/learn/classes-objects/creating-classes/>

## C

- **Clase** (clases). *Concepto.* Definición de un tipo de objeto, con sus atributos y métodos. A partir de una clase se crean tantas instancias como haga falta.
  - Referencia: <https://dev.java/learn/classes-objects/creating-classes/>
- **Comportamiento de un objeto**. *Concepto.* Lo que un objeto sabe hacer, expresado en sus métodos. Puede consultar o cambiar su estado y pedir cosas a otros objetos.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Constructor** (constructores). *Concepto.* Código que se ejecuta al crear un objeto para darle un estado inicial válido. En Java tiene el nombre de la clase; en Python es el método `__init__`.
  - Referencia: <https://dev.java/learn/classes-objects/calling-methods-constructors/>

## D

- **Depurador** (depuradores). *Técnica.* Herramienta que detiene un programa en un punto (punto de ruptura) para inspeccionar variables y avanzar paso a paso. Python incluye `pdb`; Java, `jdb`, y los IDE ofrecen el suyo.
  - Usar cuando: El estado de un objeto no es el que esperas y no sabes en qué paso cambia.
  - No usar cuando: Basta ver un valor una vez; un `print` o un registro es más rápido.
  - Referencia: <https://docs.python.org/3/library/pdb.html>

## E

- **Estado de un objeto**. *Concepto.* Valores de los atributos de un objeto en un momento dado. Cambia cuando el objeto ejecuta métodos que lo modifican.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>

## I

- **Identidad de un objeto**. *Concepto.* Propiedad por la que un objeto es distinto de cualquier otro aunque tengan el mismo estado. Se compara con `==` en Java y con `is` en Python.
  - Referencia: <https://docs.python.org/3/reference/datamodel.html#objects-values-and-types>
- **Instancia** (instancias). *Concepto.* Objeto concreto creado a partir de una clase. Cada instancia tiene su propio estado.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#instance-objects>

## M

- **Mensaje** (mensajes). *Concepto.* Petición que un objeto hace a otro para que ejecute uno de sus métodos. En Java y Python se escribe como una llamada `objeto.metodo(argumentos)`.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Método** (métodos). *Concepto.* Función definida en una clase que trabaja sobre una instancia. Recibe el objeto de forma implícita (`this` en Java) o explícita (`self` en Python).
  - Referencia: <https://dev.java/learn/classes-objects/defining-methods/>

## N

- **null y None**. *Concepto.* Valor que indica que una variable no apunta a ningún objeto (`null` en Java, `None` en Python). Enviarle un mensaje provoca `NullPointerException` en Java y `AttributeError` en Python.
  - Referencia: <https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/NullPointerException.html>

## O

- **Objeto** (objetos). *Concepto.* Unidad del programa con estado (sus datos), comportamiento (lo que sabe hacer) e identidad (es ese y no otro, aunque haya otro igual).
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>

## P

- **Programación estructurada**. *Técnica.* Estilo que organiza el programa en secuencias, condiciones, bucles y funciones, con los datos separados del código que los usa.
  - Usar cuando: Scripts y programas pequeños con pocos datos compartidos.
  - No usar cuando: Muchas funciones tocan los mismos datos y sus reglas se dispersan; agrúpalos en objetos.
  - Referencia: <https://docs.python.org/3/tutorial/controlflow.html>
- **Programación orientada a objetos** (POO, orientación a objetos). *Técnica.* Forma de organizar un programa en objetos que reúnen datos y el código que trabaja con ellos, y que colaboran enviándose mensajes.
  - Usar cuando: El dominio tiene entidades con estado que cambian con el tiempo y conviene proteger sus reglas.
  - No usar cuando: El problema es una transformación de datos sin estado; basta una función o un estilo funcional.
  - Referencia: <https://dev.java/learn/oop/>

## R

- **Referencia** (referencias). *Concepto.* Valor que señala a un objeto. Una variable de tipo objeto guarda una referencia, no el objeto, así que asignarla a otra variable no copia el objeto.
  - Referencia: <https://dev.java/learn/classes-objects/creating-objects/>

## T

- **this y self**. *Concepto.* Referencia al objeto que está ejecutando el método. En Java es la palabra reservada `this` y es implícita; en Python es el primer parámetro del método, llamado `self` por convención.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#random-remarks>

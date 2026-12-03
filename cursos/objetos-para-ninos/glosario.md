# Glosario: Programación con objetos para niños

Términos del curso en orden alfabético, con sus variantes en inglés y en español. **Fichero generado** con `python scripts/generar_glosario.py` a partir de `glosario.yaml`: no lo edites a mano; edita el YAML y vuelve a generarlo. Los servicios se ordenan sin los prefijos «Amazon» y «AWS» (Amazon S3 aparece en la S).

Total: 31 términos.

## A

- **Alias**. *Concepto.* Segunda etiqueta que señala a un objeto que ya tenía otra. Si cambias el objeto por una etiqueta, lo ves cambiado por la otra, porque solo hay un objeto.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#a-word-about-names-and-objects>
- **Atributo** (atributos). *Concepto.* Caja que va dentro de cada objeto y guarda algo que el objeto sabe, como el nombre o las vidas de un gato. Se lee con un punto: misi.vidas. Símbolo del curso: 🎒.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-classes/>

## B

- **Bucle** (bucles). *Concepto.* Orden que repite otras órdenes. Con for, un número de veces; con while, mientras algo sea verdad. Un while que nunca cambia nada no termina: se para con Ctrl+C.
  - Referencia: <https://docs.python.org/3/tutorial/controlflow.html#for-statements>

## C

- **camelCase y snake\_case** (camelCase, snake\_case). *Técnica.* Formas de juntar palabras en un nombre. Java usa camelCase (ponerBola) y Python, snake\_case (poner\_bola). Los moldes empiezan con mayúscula en los dos.
  - Referencia: <https://peps.python.org/pep-0008/#naming-conventions>
- **Clase (molde)** (clase, clases, molde, moldes). *Concepto.* El molde para fabricar objetos. Dice qué sabrán y qué sabrán hacer, pero no es ningún objeto en concreto. Se escribe con class y su nombre empieza por mayúscula. Símbolo del curso: 🍪.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/class.html>
- **Comportamiento**. *Concepto.* Lo que un objeto sabe hacer: sus métodos. Algunos cambian su estado y otros solo lo consultan.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Constructor** (constructores). *Concepto.* Método especial que se ejecuta solo al fabricar un objeto, para prepararlo. En Java se llama como el molde; en Python, \_\_init\_\_.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/defining-constructors/>

## D

- **Decisión con if** (if, else). *Concepto.* Orden que hace algo solo si se cumple una condición. Con else, hace otra cosa si no se cumple. If significa «si» y else, «si no».
  - Referencia: <https://docs.python.org/3/tutorial/controlflow.html#if-statements>
- **Depurador** (debugger). *Técnica.* Herramienta de los editores de código que para el programa en una línea y deja mirar dentro de cada objeto. En inglés, debugger.
  - Referencia: <https://docs.python.org/3/library/pdb.html>
- **Devolver un resultado (return)**. *Concepto.* Con return, una función o un método entrega un resultado a quien lo llamó. En Java, void delante del nombre significa que no devuelve nada.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/defining-methods/>

## E

- **Estado**. *Concepto.* Lo que un objeto sabe en un momento: los valores de sus atributos. Cambia con el tiempo, por ejemplo cuando el robot anda y gasta batería.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Etiqueta (referencia)** (etiqueta, etiquetas, referencia, referencias). *Concepto.* Con objetos, una variable no guarda el objeto: es una etiqueta que lo señala. Dos etiquetas pueden señalar al mismo objeto. Símbolo del curso: 🏷️.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-objects/>

## F

- **Función** (funciones). *Concepto.* Unas órdenes agrupadas con un nombre, como una receta. Se usa (se «llama») escribiendo su nombre con paréntesis: saludar().
  - Referencia: <https://docs.python.org/3/tutorial/controlflow.html#defining-functions>

## I

- **Identidad**. *Concepto.* Que cada objeto es él mismo y no otro, aunque haya otro igual, como dos ositos de peluche idénticos. «¿Es el mismo objeto?» se pregunta con == en Java y con is en Python.
  - Referencia: <https://docs.python.org/3/reference/datamodel.html#objects-values-and-types>
- **Instancia** (instancias). *Concepto.* Otra palabra para un objeto fabricado con un molde. Misi es una instancia de la clase Gato.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#instance-objects>

## L

- **Lenguaje de programación** (lenguajes de programación). *Concepto.* Idioma especial para escribir órdenes al ordenador. En este curso usas dos: Java y Python.
  - Referencia: <https://dev.java/learn/first-steps/first-java-code/getting-started/>

## M

- **Mensaje** (mensajes). *Concepto.* Petición que se le hace a un objeto para que haga algo. Se escribe con un punto: toby.sentarse(). Quien lo recibe decide cómo cumplirlo. Símbolo del curso: ✉️.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Mensaje chivato** (mensajes chivatos). *Técnica.* Un println o print que pones un momento para ver qué recibe un método o cómo está un objeto. Cuando encuentras el fallo, se borra.
  - Usar cuando: Un programa no da error pero no hace lo que esperas.
  - No usar cuando: El fallo ya está arreglado: bórralo para no llenar la pantalla. Para mirar sin tocar el código, usa el depurador.
  - Referencia: <https://docs.python.org/3/library/functions.html#print>
- **Mensaje de error** (mensajes de error). *Concepto.* Lo que muestra el ordenador cuando no entiende una orden o algo sale mal. Dice la línea del fallo y qué pasa, normalmente en inglés. Léelo con calma: casi siempre te dice dónde mirar.
  - Referencia: <https://docs.python.org/3/tutorial/errors.html>
- **Método** (métodos). *Concepto.* Función escrita dentro de un molde: algo que el objeto sabe hacer. Puede usar y cambiar los atributos de su objeto. Símbolo del curso: 🎮.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/defining-methods/>

## N

- **new**. *Concepto.* Palabra de Java para fabricar un objeto con un molde: new Gato("Misi"). En Python no hace falta: basta con Gato("Misi").
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-objects/>
- **null y None** (null, None, etiqueta vacía). *Concepto.* La etiqueta vacía: no señala a ningún objeto. Java dice null y Python, None. Pedirle algo provoca un error (NullPointerException en Java, AttributeError en Python).
  - Referencia: <https://docs.python.org/3/library/constants.html#None>

## O

- **Objeto** (objetos). *Concepto.* Una pieza del programa que junta lo que sabe (sus datos) y lo que sabe hacer (sus acciones), como un juguete con sus botones. Símbolo del curso: 🧸.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>

## P

- **Parámetro** (parámetros). *Concepto.* Ingrediente que recibe una función o un método entre paréntesis. En saludar("Lía"), el parámetro nombre recibe "Lía".
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/calling-methods-constructors/>
- **Pista de tipo** (pistas de tipo, pistas de tipos). *Concepto.* En Python, nota que dice qué tipo de dato se espera: nombre: str o -> None. Python no la necesita para funcionar, pero ayuda a leer el código.
  - Referencia: <https://docs.python.org/3/library/typing.html>
- **Programa** (programas). *Concepto.* Lista de órdenes para el ordenador, escrita en un lenguaje de programación. El ordenador las hace una detrás de otra, de arriba abajo.
  - Referencia: <https://docs.python.org/3/tutorial/introduction.html>

## S

- **Símbolos del curso** (leyenda). *Concepto.* 🍪 molde (clase), 🧸 objeto, 🎒 lo que sabe (atributo), 🎮 lo que hace (método), 🏷️ etiqueta (variable), ✉️ mensaje, 🔒/🔓 secreto/a la vista (privado/público), 👪 familia (herencia), 📜 lista de promesas (interfaz), 🤝 conoce a (asociación), 🧱 está hecho de (composición).
  - Referencia: <https://dev.java/learn/language/oop/classes/>

## T

- **Texto con f**. *Técnica.* En Python, un texto con f delante permite meter variables entre llaves: f"Hola, {nombre}". Evita los + y los str().
  - Referencia: <https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals>
- **this y self** (this, self). *Concepto.* Palabras que significan «yo mismo»: el objeto que ha recibido el mensaje. En Python, self se escribe siempre; en Java, this casi nunca hace falta.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#random-remarks>
- **Tipo de dato** (tipos de datos, tipos de dato). *Concepto.* Clase de dato que guarda una caja: número entero (int), texto (String en Java, str en Python), número con decimales (double, float) o sí o no (boolean, bool).
  - Referencia: <https://dev.java/learn/language/constructs/basics/primitive-types/>

## V

- **Variable** (variables). *Concepto.* Caja con nombre que guarda un dato que puede cambiar, como los puntos de un juego. Con objetos, la variable es una etiqueta que señala al objeto.
  - Referencia: <https://dev.java/learn/language/constructs/basics/variables/>

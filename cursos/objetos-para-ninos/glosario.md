# Glosario: Programación con objetos para niños

Términos del curso en orden alfabético, con sus variantes en inglés y en español. **Fichero generado** con `python scripts/generar_glosario.py` a partir de `glosario.yaml`: no lo edites a mano; edita el YAML y vuelve a generarlo. Los servicios se ordenan sin los prefijos «Amazon» y «AWS» (Amazon S3 aparece en la S).

Total: 62 términos.

## Símbolos

- **@Override**. *Técnica.* Etiqueta de Java encima de un método sobrescrito. Java comprueba que de verdad sobrescribe un método de la madre y avisa si te equivocas de nombre.
  - Referencia: <https://dev.java/learn/language/oop/inheritance/overriding/>

## A

- **Agregación**. *Concepto.* Relación «tiene»: un objeto guarda otros que vienen de fuera y pueden irse, como un equipo y sus robots.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Alias**. *Concepto.* Segunda etiqueta que señala a un objeto que ya tenía otra. Si cambias el objeto por una etiqueta, lo ves cambiado por la otra, porque solo hay un objeto.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#a-word-about-names-and-objects>
- **Asociación («conoce a»)** (conoce a). *Concepto.* Relación en la que un objeto solo sabe dónde está otro, y cada uno vive por su cuenta, como Lía y su bici. Símbolo del curso: 🤝.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Atributo** (atributos). *Concepto.* Caja que va dentro de cada objeto y guarda algo que el objeto sabe, como el nombre o las vidas de un gato. Se lee con un punto: misi.vidas. Símbolo del curso: 🎒.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-classes/>
- **Atributo del molde (static)** (static, atributos de clase, atributo de clase). *Concepto.* Atributo que no es de cada objeto sino del molde: hay uno solo para todos, como la pizarra de la clase. Java: static. Python: dentro de la clase, fuera de \_\_init\_\_.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables>

## B

- **Bucle** (bucles). *Concepto.* Orden que repite otras órdenes. Con for, un número de veces; con while, mientras algo sea verdad. Un while que nunca cambia nada no termina: se para con Ctrl+C.
  - Referencia: <https://docs.python.org/3/tutorial/controlflow.html#for-statements>

## C

- **camelCase y snake\_case** (camelCase, snake\_case). *Técnica.* Formas de juntar palabras en un nombre. Java usa camelCase (ponerBola) y Python, snake\_case (poner\_bola). Los moldes empiezan con mayúscula en los dos.
  - Referencia: <https://peps.python.org/pep-0008/#naming-conventions>
- **Clase (molde)** (clase, clases, molde, moldes). *Concepto.* El molde para fabricar objetos. Dice qué sabrán y qué sabrán hacer, pero no es ningún objeto en concreto. Se escribe con class y su nombre empieza por mayúscula. Símbolo del curso: 🍪.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/class.html>
- **Clase abstracta (molde a medio hacer)** (clases abstractas, molde a medio hacer, moldes a medio hacer). *Concepto.* Molde que no fabrica objetos: tiene métodos terminados y otros solo anunciados, que las hijas tienen que completar. Java: abstract. Python: hija de ABC con @abstractmethod.
  - Usar cuando: Las hijas comparten código ya escrito, pero cada una tiene que completar algo.
  - No usar cuando: Solo quieres decir qué hay que saber hacer, sin código común: usa una interfaz.
  - Referencia: <https://dev.java/learn/language/oop/inheritance/abstract-classes/>
- **Clase hija (subclase)** (subclase, subclases, clases hijas). *Concepto.* Molde que hereda de otro. En Java se escribe con extends y en Python con la madre entre paréntesis.
  - Referencia: <https://dev.java/learn/language/oop/inheritance/>
- **Clase madre (superclase)** (superclase, clase padre). *Concepto.* El molde del que hereda otro. También se llama clase padre o superclase.
  - Referencia: <https://dev.java/learn/language/oop/inheritance/>
- **Comportamiento**. *Concepto.* Lo que un objeto sabe hacer: sus métodos. Algunos cambian su estado y otros solo lo consultan.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Composición («está hecho de»)** (está hecho de, está hecha de). *Concepto.* Relación en la que un objeto crea sus partes, que no tienen sentido sin él: la bici está hecha de ruedas. Símbolo del curso: 🧱.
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
- **Duck typing**. *Concepto.* En Python vale cualquier objeto que sepa hacer lo que se le pide, sea de la familia que sea: «si hace cuac como un pato, es un pato». Duck significa «pato».
  - Referencia: <https://docs.python.org/3/glossary.html#term-duck-typing>

## E

- **Encapsulación** (encapsular). *Concepto.* Guardar en secreto lo que sabe un objeto y dejar a la vista solo sus botones (métodos). Así nadie de fuera puede romper sus reglas.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-classes/>
- **Estado**. *Concepto.* Lo que un objeto sabe en un momento: los valores de sus atributos. Cambia con el tiempo, por ejemplo cuando el robot anda y gasta batería.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Etiqueta (referencia)** (etiqueta, etiquetas, referencia, referencias). *Concepto.* Con objetos, una variable no guarda el objeto: es una etiqueta que lo señala. Dos etiquetas pueden señalar al mismo objeto. Símbolo del curso: 🏷️.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-objects/>
- **extends**. *Concepto.* Palabra de Java para decir de quién es hija una clase: class Perro extends Animal. Significa «amplía».
  - Referencia: <https://dev.java/learn/language/oop/inheritance/what-is-inheritance/>

## F

- **Función** (funciones). *Concepto.* Unas órdenes agrupadas con un nombre, como una receta. Se usa (se «llama») escribiendo su nombre con paréntesis: saludar().
  - Referencia: <https://docs.python.org/3/tutorial/controlflow.html#defining-functions>

## G

- **Getter y setter** (getter, setter, getters, setters). *Técnica.* Métodos para mirar (getter, de get, «obtener») y para cambiar con permiso (setter, de set, «poner») un atributo secreto. El setter comprueba las reglas antes de guardar.
  - Usar cuando: Alguien de fuera necesita ver o cambiar ese dato y tiene sentido.
  - No usar cuando: El dato solo debe cambiar con una acción con sentido, como meter o sacar monedas: usa ese método en lugar de un setter.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/defining-methods/>
- **Guion bajo en Python**. *Técnica.* En Python, un nombre que empieza por guion bajo, como \_monedas, significa «interno, no lo toques desde fuera». Es un acuerdo entre programadores: el lenguaje no lo impide.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#private-variables>

## H

- **Herencia** (heredar, hereda, heredan). *Concepto.* Relación «es un» entre moldes: la clase hija recibe todo lo que tiene la madre y puede añadir o cambiar cosas. Símbolo del curso: 👪.
  - Usar cuando: La frase «la hija es una madre» suena bien: un perro es un animal.
  - No usar cuando: La frase suena mal (una bici no es una rueda): usa «está hecho de» (composición).
  - Referencia: <https://dev.java/learn/language/oop/inheritance/>

## I

- **Identidad**. *Concepto.* Que cada objeto es él mismo y no otro, aunque haya otro igual, como dos ositos de peluche idénticos. «¿Es el mismo objeto?» se pregunta con == en Java y con is en Python.
  - Referencia: <https://docs.python.org/3/reference/datamodel.html#objects-values-and-types>
- **Igualdad** (equals). *Concepto.* Que dos objetos guardan lo mismo, aunque sean dos. Se pregunta con equals en Java y con == en Python. No es lo mismo que la identidad.
  - Referencia: <https://docs.python.org/3/reference/datamodel.html#object.__eq__>
- **instanceof e isinstance** (instanceof, isinstance). *Técnica.* Preguntan si un objeto es de una familia: toby instanceof Animal en Java e isinstance(toby, Animal) en Python.
  - Referencia: <https://docs.python.org/3/builtins/functions.html#isinstance>
- **Instancia** (instancias). *Concepto.* Otra palabra para un objeto fabricado con un molde. Misi es una instancia de la clase Gato.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#instance-objects>
- **Interfaz (lista de promesas)** (interfaces, lista de promesas, listas de promesas, interface, implements). *Concepto.* Lista de métodos que un objeto promete tener, sin decir cómo. Cualquier molde puede cumplirla. En Java se escribe interface y se firma con implements. Símbolo del curso: 📜.
  - Usar cuando: Objetos de familias distintas tienen que saber hacer lo mismo, como un pájaro y un avión que vuelan.
  - No usar cuando: Quieres compartir código ya escrito entre hijas: usa una clase abstracta.
  - Referencia: <https://dev.java/learn/language/oop/interfaces/defining-interfaces/>
- **Invariante** (invariantes). *Concepto.* Regla de un objeto que tiene que cumplirse todo el rato, como «la hucha no tiene monedas negativas». La cuidan el constructor y cada método.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html>

## L

- **Lenguaje de programación** (lenguajes de programación). *Concepto.* Idioma especial para escribir órdenes al ordenador. En este curso usas dos: Java y Python.
  - Referencia: <https://dev.java/learn/first-steps/first-java-code/getting-started/>
- **Lista** (listas). *Concepto.* Una fila de etiquetas, una detrás de otra. Java: List.of(...) o new ArrayList<>() con add. Python: corchetes [ ] y append. Se recorre con for.
  - Referencia: <https://docs.python.org/3/tutorial/introduction.html#lists>

## M

- **Mensaje** (mensajes). *Concepto.* Petición que se le hace a un objeto para que haga algo. Se escribe con un punto: toby.sentarse(). Quien lo recibe decide cómo cumplirlo. Símbolo del curso: ✉️.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>
- **Mensaje chivato** (mensajes chivatos). *Técnica.* Un println o print que pones un momento para ver qué recibe un método o cómo está un objeto. Cuando encuentras el fallo, se borra.
  - Usar cuando: Un programa no da error pero no hace lo que esperas.
  - No usar cuando: El fallo ya está arreglado: bórralo para no llenar la pantalla. Para mirar sin tocar el código, usa el depurador.
  - Referencia: <https://docs.python.org/3/builtins/functions.html#print>
- **Mensaje de error** (mensajes de error). *Concepto.* Lo que muestra el ordenador cuando no entiende una orden o algo sale mal. Dice la línea del fallo y qué pasa, normalmente en inglés. Léelo con calma: casi siempre te dice dónde mirar.
  - Referencia: <https://docs.python.org/3/tutorial/errors.html>
- **Método** (métodos). *Concepto.* Función escrita dentro de un molde: algo que el objeto sabe hacer. Puede usar y cambiar los atributos de su objeto. Símbolo del curso: 🎮.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/defining-methods/>

## N

- **new**. *Concepto.* Palabra de Java para fabricar un objeto con un molde: new Gato("Misi"). En Python no hace falta: basta con Gato("Misi").
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-objects/>
- **null y None** (null, None, etiqueta vacía). *Concepto.* La etiqueta vacía: no señala a ningún objeto. Java dice null y Python, None. Pedirle algo provoca un error (NullPointerException en Java, AttributeError en Python).
  - Referencia: <https://docs.python.org/3/builtins/constants.html#None>

## O

- **Object y object** (Object). *Concepto.* La clase de arriba del todo en el árbol de familia: todas las clases descienden de ella. En Java se escribe Object y en Python, object.
  - Referencia: <https://dev.java/learn/language/oop/inheritance/objects/>
- **Objeto** (objetos). *Concepto.* Una pieza del programa que junta lo que sabe (sus datos) y lo que sabe hacer (sus acciones), como un juguete con sus botones. Símbolo del curso: 🧸.
  - Referencia: <https://docs.oracle.com/javase/tutorial/java/concepts/object.html>

## P

- **Parámetro** (parámetros). *Concepto.* Ingrediente que recibe una función o un método entre paréntesis. En saludar("Lía"), el parámetro nombre recibe "Lía".
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/calling-methods-constructors/>
- **Pista de tipo** (pistas de tipo, pistas de tipos). *Concepto.* En Python, nota que dice qué tipo de dato se espera: nombre: str o -> None. Python no la necesita para funcionar, pero ayuda a leer el código.
  - Referencia: <https://docs.python.org/3/library/typing.html>
- **Polimorfismo**. *Concepto.* El mismo mensaje, y cada objeto responde a su manera: a «¡a hablar!», el perro ladra y el gato maúlla. Permite añadir moldes nuevos sin cambiar el código que envía el mensaje.
  - Referencia: <https://dev.java/learn/language/oop/inheritance/polymorphism/>
- **Programa** (programas). *Concepto.* Lista de órdenes para el ordenador, escrita en un lenguaje de programación. El ordenador las hace una detrás de otra, de arriba abajo.
  - Referencia: <https://docs.python.org/3/tutorial/introduction.html>
- **Propiedad (@property)** (@property, propiedades). *Técnica.* En Python, @property hace que un método se use como un atributo, sin paréntesis. Con @nombre.setter se puede cambiar con permiso; sin él, solo se puede mirar.
  - Referencia: <https://docs.python.org/3/builtins/functions.html#property>
- **Protocolo (Protocol)** (Protocol, protocolos). *Concepto.* La lista de promesas de Python: una clase hija de Protocol con los métodos que hay que tener. Los moldes no tienen que firmarla: si tienen los métodos, cumplen.
  - Referencia: <https://docs.python.org/3/library/typing.html#typing.Protocol>

## R

- **record y @dataclass** (record, @dataclass, dataclass). *Técnica.* Moldes de datos: comparan por lo que guardan, crean el constructor solos y se presentan con todos sus datos. record en Java y @dataclass en Python.
  - Usar cuando: Objetos que son sobre todo datos y se comparan por ellos: un cromo, un punto, un color.
  - No usar cuando: Cosas con su propia vida, como una mascota o un robot: usa un molde normal.
  - Referencia: <https://dev.java/learn/language/oop/records/>

## S

- **Secreto y a la vista (private)** (private, privado, privada). *Concepto.* En Java, private hace que solo el propio molde pueda tocar un atributo o un método 🔒. Lo que no es privado se puede usar desde fuera 🔓. Para que Java lo vigile, el molde va en su propio fichero.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/creating-classes/>
- **Símbolos del curso** (leyenda). *Concepto.* 🍪 molde (clase), 🧸 objeto, 🎒 lo que sabe (atributo), 🎮 lo que hace (método), 🏷️ etiqueta (variable), ✉️ mensaje, 🔒/🔓 secreto/a la vista (privado/público), 👪 familia (herencia), 📜 lista de promesas (interfaz), 🤝 conoce a (asociación), 🧱 está hecho de (composición).
  - Referencia: <https://dev.java/learn/language/oop/classes/>
- **Sobrecarga**. *Concepto.* En Java, varios métodos con el mismo nombre y distintos ingredientes en el mismo molde: saludar() y saludar(nombre). Python no la tiene: usa valores por defecto.
  - Referencia: <https://dev.java/learn/language/oop/classes-objects/defining-methods/>
- **Sobrescribir** (sobrescritura, sobrescribe). *Concepto.* Volver a escribir en la clase hija un método de la madre, con el mismo nombre y los mismos ingredientes, para que lo haga a su manera.
  - Referencia: <https://dev.java/learn/language/oop/inheritance/overriding/>
- **super**. *Concepto.* Palabra para usar lo de la clase madre: super(nombre) llama a su constructor y super.metodo() (super().metodo() en Python) a uno de sus métodos.
  - Referencia: <https://docs.python.org/3/builtins/functions.html#super>

## T

- **Texto con f**. *Técnica.* En Python, un texto con f delante permite meter variables entre llaves: f"Hola, {nombre}". Evita los + y los str().
  - Referencia: <https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals>
- **this y self** (this, self). *Concepto.* Palabras que significan «yo mismo»: el objeto que ha recibido el mensaje. En Python, self se escribe siempre; en Java, this casi nunca hace falta.
  - Referencia: <https://docs.python.org/3/tutorial/classes.html#random-remarks>
- **Tipo de dato** (tipos de datos, tipos de dato). *Concepto.* Clase de dato que guarda una caja: número entero (int), texto (String en Java, str en Python), número con decimales (double, float) o sí o no (boolean, bool).
  - Referencia: <https://dev.java/learn/language/constructs/basics/primitive-types/>
- **toString y \_\_str\_\_** (toString, \_\_str\_\_). *Técnica.* Método que convierte un objeto en texto para mostrarlo. Se sobrescribe para que el objeto se presente bien: toString() en Java y \_\_str\_\_ en Python.
  - Referencia: <https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html#toString()>

## U

- **UML**. *Técnica.* Dibujo con reglas fijas que usan los programadores para mostrar moldes y relaciones. En inglés, lenguaje de modelado unificado. - es secreto, + es a la vista, ▷ es herencia y ◆ es «está hecho de».
  - Referencia: <https://www.omg.org/spec/UML/>

## V

- **Valor por defecto** (valores por defecto). *Técnica.* En Python, el valor que toma un ingrediente si no se lo das: def saludar(self, nombre: str = ""). Sustituye a la sobrecarga de Java.
  - Referencia: <https://docs.python.org/3/tutorial/controlflow.html#default-argument-values>
- **Variable** (variables). *Concepto.* Caja con nombre que guarda un dato que puede cambiar, como los puntos de un juego. Con objetos, la variable es una etiqueta que señala al objeto.
  - Referencia: <https://dev.java/learn/language/constructs/basics/variables/>

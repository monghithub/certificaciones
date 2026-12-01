# Cifrado simétrico

## Objetivos de aprendizaje

- **2.1** Cifrar y descifrar con un algoritmo de cifrado autenticado (AES-GCM).
- **2.2** Explicar qué aporta la autenticación y qué son los datos asociados.
- **2.3** Evitar los dos errores clásicos: reutilizar el nonce y usar el modo ECB.
- **2.4** Derivar y guardar claves sin inventar nada.

Las pruebas usan la biblioteca `cryptography` 50.0 de Python. La regla de todo el tema es **no implementar algoritmos propios**: se usan las construcciones de alto nivel de una biblioteca revisada.

## Cifrado autenticado

En el cifrado **simétrico**, la misma clave cifra y descifra. El algoritmo por defecto hoy es **AES-GCM**, o ChaCha20-Poly1305 en equipos sin aceleración de AES. Los dos son de **cifrado autenticado** (AEAD): además de ocultar el contenido, detectan cualquier modificación.

```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

clave = AESGCM.generate_key(bit_length=256)
aes = AESGCM(clave)
nonce = os.urandom(12)                          # 96 bits, nuevo para cada mensaje
cifrado = aes.encrypt(nonce, b"tarjeta 4111 1111 1111 1111", b"cliente=42")
aes.decrypt(nonce, cifrado, b"cliente=42")      # b'tarjeta 4111 1111 1111 1111'
```

```text
longitud: texto 27 | cifrado 43 (16 bytes más de etiqueta)
descifrar con un bit cambiado        → InvalidTag
descifrar con otros datos asociados  → InvalidTag
```

```mermaid
flowchart LR
    T["<b>Texto en claro</b>"]
    K[("<b>Clave</b><br/>256 bits, secreta")]
    N["<b>Nonce</b><br/>96 bits, uno por mensaje"]
    AD["<b>Datos asociados</b><br/>cliente=42, sin cifrar"]
    G["<b>AES-GCM</b>"]
    C["<b>Cifrado + etiqueta</b><br/>16 bytes de autenticación"]
    T --> G
    K --> G
    N --> G
    AD --> G
    G --> C
    class T,AD dato
    class K aviso
    class N componente
    class G proceso
    class C idea
    class N foco
```

```nodos
T:
  titulo: Texto en claro
  texto: Lo que se quiere proteger.
K:
  titulo: Clave
  texto: Secreta, aleatoria y de 256 bits. Se guarda fuera del código y de la base de datos que protege.
  seccion: 23-criptografia-aplicada/05-aleatoriedad-y-secretos#gestionar-los-secretos
N:
  concepto: nonce
AD:
  titulo: Datos asociados
  texto: No se cifran, pero quedan autenticados. Si cambian, el descifrado falla. Sirven para atar el cifrado a su contexto, como el cliente al que pertenece.
G:
  concepto: cifrado-autenticado
C:
  titulo: Resultado
  texto: Se guarda junto con el nonce, que no es secreto.
```

El nonce **no es secreto**: se guarda junto al cifrado. Lo que no puede hacerse es **repetirlo** con la misma clave.

## Autenticación y datos asociados

Sin autenticación, un atacante puede cambiar bits del cifrado y cambiar el texto descifrado sin que nadie se entere. Con AES-GCM, la **etiqueta** de 16 bytes lo detecta: un solo bit cambiado dio `InvalidTag`.

Los **datos asociados** (*AAD*) no se cifran, pero entran en la etiqueta. Si un campo cifrado de la fila del cliente 42 se copia a la fila del cliente 43, al descifrarlo con `cliente=43` como datos asociados falla. Así el cifrado queda atado a su contexto.

## Dos errores clásicos

**Reutilizar el nonce.** AES-GCM cifra combinando el texto con un flujo que depende de la clave y del nonce. Con el mismo nonce y la misma clave, los dos mensajes usan el mismo flujo:

```text
p1 = "transferir 100 EUR a Ana "
p2 = "transferir 900 EUR a Luis"
c1 XOR c2 == p1 XOR p2: True
quien conoce p1 obtiene p2: b'transferir 900 EUR a Luis'
```

Además, con un nonce repetido en GCM, un atacante puede llegar a falsificar etiquetas. Con nonces aleatorios de 96 bits, el NIST limita a 2^32 los mensajes por clave para que la probabilidad de repetir sea despreciable; más allá, hay que rotar la clave.

**El modo ECB.** Cifra cada bloque de 16 bytes por separado, así que bloques iguales dan resultados iguales. Con tres bloques idénticos y uno distinto:

```text
ECB: ['19ecd638', '19ecd638', '19ecd638', '5fc2663a']
GCM: ['107ec2b6', '81a69536', 'ab29aba1', '88f2b45b']
```

ECB revela qué partes de los datos se repiten, y por eso una imagen cifrada con ECB sigue dejando ver su silueta. No hay ningún caso de uso en que convenga.

## Claves

- **Genera las claves al azar** con la biblioteca (`AESGCM.generate_key`) o con un generador criptográfico (lección 5). Una contraseña no es una clave.
- **Si partes de una contraseña**, deriva la clave con una función lenta como argon2id o scrypt (lección 1). Si partes de otro secreto ya aleatorio, usa **HKDF** (RFC 5869) para obtener claves distintas para cada uso.
- **Separa la clave de los datos**: si la clave está en la misma base de datos que lo cifrado, quien roba una roba la otra (lección 5).

## Puntos clave

- Usa cifrado autenticado: AES-GCM o ChaCha20-Poly1305, desde una biblioteca revisada.
- La etiqueta detecta cualquier modificación; los datos asociados atan el cifrado a su contexto.
- El nonce no es secreto, pero no se repite nunca con la misma clave: la repetición revela los mensajes.
- Con nonces aleatorios de 96 bits, rota la clave antes de 2^32 mensajes.
- No uses ECB: bloques iguales dan cifrados iguales.
- Genera las claves al azar; deriva con argon2id o scrypt si partes de una contraseña, y con HKDF si partes de otro secreto.

## Referencias

- cryptography, [Authenticated encryption](https://cryptography.io/en/latest/hazmat/primitives/aead/).
- NIST, [SP 800-38D: Galois/Counter Mode](https://csrc.nist.gov/pubs/sp/800/38/d/final).
- IETF, [RFC 5869: HKDF](https://www.rfc-editor.org/rfc/rfc5869.html).
- OWASP, [Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html).

# Reescribir la historia

## Objetivos de aprendizaje

- **3.1** Explicar qué hace un rebase y por qué cambia los hashes.
- **3.2** Ordenar una rama antes de integrarla con amend, fixup y rebase interactivo.
- **3.3** Aplicar la regla de oro: no reescribir commits que otros ya usan.
- **3.4** Publicar una rama reescrita sin borrar el trabajo de otros, con `--force-with-lease` y `--force-if-includes`.

Todo se ha comprobado con Git 2.53, incluido un remoto local con dos clones, uno de Ana y otro de Luis.

## Rebase

`git rebase main` toma los commits de tu rama que no están en `main` y los **vuelve a aplicar** sobre la punta de `main`, uno a uno. Como cambia el padre de cada commit, cada uno es un **objeto nuevo con otro hash**:

```text
antes   = a3355e3e4b331299c0699d387e380b4af62afe4b   D1, sobre C1
después = 190ae92604cab0f8b055ee027d83db4d9f1c146f   D1, sobre la punta de main
```

```mermaid
flowchart LR
    subgraph ANTES["<b>Antes</b>"]
        A0["<b>C1</b>"] --> A1["<b>Merge</b><br/>punta de main"]
        A0 --> AD["<b>D1 a3355e3</b><br/>rama tema"]
    end
    subgraph DESP["<b>Después del rebase</b>"]
        B0["<b>C1</b>"] --> B1["<b>Merge</b><br/>punta de main"] --> BD["<b>D1 190ae92</b><br/>commit nuevo"]
    end
    ANTES ~~~ DESP
    class A0,A1,B0,B1 componente
    class AD aviso
    class BD proceso
    class BD foco
```

```nodos
ANTES:
  titulo: Antes
  texto: La rama tema salía de C1, un commit anterior a la punta de main.
A0:
  titulo: C1
  texto: Base original de la rama.
A1:
  titulo: Punta de main
  texto: main había avanzado con una fusión.
AD:
  titulo: D1 original
  texto: Sigue en el repositorio, recuperable con el reflog, pero ninguna rama lo apunta tras el rebase.
DESP:
  concepto: rebase
B0:
  titulo: C1
  texto: Igual que antes.
B1:
  titulo: Punta de main
  texto: La nueva base de la rama.
BD:
  titulo: D1 nuevo
  texto: El mismo cambio, con otro padre y por tanto otro hash. Para Git es otro commit.
```

El resultado es una historia **lineal**, sin commits de fusión, que se lee como si hubieras empezado tu trabajo después de lo último de `main`. El precio es que esos commits ya no son los que tenías.

`git pull --rebase` hace lo mismo con la rama remota: en lugar de crear un commit de fusión cada vez que actualizas, coloca tus commits locales encima de los que han llegado.

## Ordenar una rama antes de integrarla

| Herramienta | Para qué |
|---|---|
| `git commit --amend` | Rehacer el último commit: añadir un fichero olvidado o corregir el mensaje |
| `git commit --fixup=<commit>` | Crear un commit «arreglo de…» para fundirlo después con otro |
| `git rebase -i main` | Reordenar, fundir (`squash`, `fixup`), reescribir mensajes (`reword`) o quitar (`drop`) commits |
| `git rebase -i --autosquash main` | Lo mismo, colocando cada `fixup!` detrás de su commit |

Un caso real: después de «Añade IVA» se corrige un error de «Añade total». Con `--fixup`, la rama quedó así:

```text
54e365d fixup! Añade total
948d5ad Añade IVA
c1074b6 Añade total
```

Tras `git rebase -i --autosquash`, el arreglo se fundió en su commit:

```text
8b3cfd8 Añade IVA
c6ba96a Añade total
```

Quien revise la rama verá dos commits con sentido, no un «arreglo» suelto. Fíjate en que los dos hashes han cambiado.

## La regla de oro

Reescribir crea commits nuevos y abandona los antiguos. Si **otra persona** ya tiene los antiguos (porque los subiste a una rama compartida), su historia y la tuya divergen, y al integrarlas aparecen commits duplicados o trabajo perdido.

| Situación | ¿Reescribir? |
|---|---|
| Commits solo en tu equipo | Sí, con libertad |
| Rama tuya subida para una solicitud de cambios, que nadie más usa | Sí, con `--force-with-lease` y avisando si hay revisores |
| `main` o cualquier rama compartida | No. Para deshacer, `git revert` (lección 5) |

## Publicar una rama reescrita sin pisar a nadie

Tras un rebase, `git push` se rechaza, porque el remoto tiene commits que tu rama ya no contiene. `git push --force` lo sustituye todo, **incluido** lo que haya subido otra persona entretanto.

La prueba: Luis sube un commit a `main`; Ana, que no lo ha traído, quiere forzar el suyo.

```text
$ git push origin main
 ! [rejected]  main -> main (fetch first)

$ git push --force-with-lease origin main
 ! [rejected]  main -> main (stale info)
```

`--force-with-lease` solo fuerza si la rama remota sigue donde Ana la vio por última vez. Como Luis la había movido, lo rechazó. Pero después Ana hizo un `git fetch` **sin integrar** lo de Luis:

```text
$ git fetch
$ git push --force-with-lease origin main
 + 1fcae23...4ad925c main -> main (forced update)      ← el commit de Luis desapareció del remoto
```

El `fetch` actualizó la referencia `origin/main`, y para `--force-with-lease` eso cuenta como «ya lo he visto». Por eso existe **`--force-if-includes`**: además exige que tu rama **contenga** lo que trajiste. Repitiendo la situación:

```text
$ git fetch
$ git push --force-with-lease --force-if-includes origin main
 ! [rejected]  main -> main (remote ref updated since checkout)
```

Para usarlo siempre: `git config --global push.useForceIfIncludes true`, y forzar solo con `--force-with-lease`.

## Puntos clave

- Un rebase vuelve a aplicar tus commits sobre otra base: son commits nuevos con otros hashes.
- `--amend`, `--fixup` y `rebase -i --autosquash` dejan una rama limpia antes de revisarla.
- No reescribas commits que otros ya tienen; en ramas compartidas, deshaz con `git revert`.
- `git push --force` puede borrar el trabajo de otros.
- `--force-with-lease` protege, salvo que hayas hecho `fetch` sin integrar; en ese caso solo protege `--force-if-includes`.
- Configura `push.useForceIfIncludes` y no uses nunca `--force` a secas.

## Referencias

- Git, [git-rebase](https://git-scm.com/docs/git-rebase).
- Git, [git-push](https://git-scm.com/docs/git-push), opciones `--force-with-lease` y `--force-if-includes`.
- Git, [git-commit](https://git-scm.com/docs/git-commit), opciones `--amend` y `--fixup`.

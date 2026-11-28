# Producto y madurez

## Objetivos de aprendizaje

- **2.1** Tratar la plataforma como un producto.
- **2.2** Describir las responsabilidades del equipo de plataforma.
- **2.3** Usar el modelo de madurez de la CNCF.
- **2.4** Reconocer antipatrones.

## La plataforma como producto

Los equipos de desarrollo son **clientes**. El equipo de plataforma:

1. **Investiga** lo que necesitan y planifica una hoja de ruta.
2. **Da a conocer** la plataforma y defiende su valor.
3. **Gestiona las interfaces**: portal, API, documentación, plantillas y línea de órdenes.

Si hay que obligar a usarla, probablemente no resuelve un problema real.

## El modelo de madurez

La CNCF evalúa cinco aspectos en cuatro niveles:

| Aspecto | 1. Provisional | 2. Operativo | 3. Escalable | 4. Optimizado |
|---|---|---|---|---|
| Inversión | Voluntaria o temporal | Equipo dedicado | Como producto | Ecosistema capacitado |
| Adopción | Errática | Por empuje externo | Por atracción | Participativa |
| Interfaces | Procesos a medida | Herramientas estándar | Autoservicio | Servicios integrados |
| Operación | A petición | Seguimiento central | Habilitada de forma central | Servicios gestionados |
| Medición | Puntual | Recogida constante | Conclusiones | Cuantitativa y cualitativa |

Cada aspecto puede estar en un nivel distinto. El nivel 4 **no es un objetivo obligatorio**: se sube donde compensa.

```mermaid
flowchart LR
    A["<b>Provisional</b>"]
    B["<b>Operativo</b>"]
    C["<b>Escalable</b>"]
    D["<b>Optimizado</b>"]
    A --> B
    B --> C
    C --> D
    class A,B,C,D capa
    class C foco
```

```nodos
A:
  titulo: Provisional
  texto: Esfuerzos voluntarios, cada cual a su manera.
B:
  titulo: Operativo
  texto: Hay un equipo dedicado y herramientas estándar, y se empuja a usarlas.
C:
  titulo: Escalable
  texto: Se gestiona como producto y los equipos la eligen porque les sirve.
D:
  titulo: Optimizado
  texto: Los propios usuarios contribuyen y las capacidades se integran.
```

## Antipatrones

| Antipatrón | Qué hacer |
|---|---|
| Construir sin preguntar | Entrevistar a los usuarios |
| Cambiar de nombre al equipo de operaciones | Cambiar la forma de trabajar |
| Un portal bonito sin autoservicio detrás | Automatizar primero |
| Obligar a usarla | Hacer que el camino fácil sea el mejor |
| Querer cubrirlo todo | Empezar por un caso y ampliarlo |

## Puntos clave

- Los desarrolladores son clientes: se investiga y se comunica.
- El modelo de la CNCF tiene cinco aspectos y cuatro niveles.
- Cada aspecto avanza a su ritmo y no hace falta llegar al máximo.
- La adopción por atracción es mejor señal que la obligatoria.

## Referencias

- CNCF, [modelo de madurez](https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/) y [libro blanco](https://tag-app-delivery.cncf.io/whitepapers/platforms/).

# Qué es FinOps

## Objetivos de aprendizaje

- **1.1** Explicar qué problema resuelve FinOps.
- **1.2** Aplicar sus seis principios.
- **1.3** Distinguir las fases del ciclo.
- **1.4** Identificar los papeles implicados y los dominios.

## El problema

Antes, comprar un servidor pasaba por una aprobación. En la nube, cualquier persona de ingeniería puede crear gasto en segundos, y la factura llega después, con miles de líneas. **FinOps** es un marco operativo y una práctica cultural para **maximizar el valor de negocio** de la tecnología y crear responsabilidad económica con la colaboración de ingeniería, finanzas y negocio.

No consiste en gastar menos a toda costa: a veces gastar más es la decisión correcta, si aporta más valor.

## Los seis principios

| Principio | Qué implica |
|---|---|
| Los equipos tienen que colaborar | Ingeniería, finanzas y negocio trabajan con los mismos datos |
| El valor de negocio guía las decisiones | Se decide por valor, no solo por coste |
| Cada cual se responsabiliza de su uso | Quien crea el gasto lo ve y lo gestiona |
| Los datos son accesibles, a tiempo y correctos | Sin datos no hay decisiones |
| FinOps se impulsa de forma centralizada | Un equipo central da normas y herramientas |
| Se aprovecha el modelo de coste variable | Se paga por uso, y se ajusta |

## Las fases

El ciclo tiene tres fases que se recorren una y otra vez:

```mermaid
flowchart LR
    I["<b>Inform</b><br/>visibilidad y asignación"]
    O["<b>Optimize</b><br/>tarifas y uso"]
    P["<b>Operate</b><br/>mejora continua"]
    I --> O
    O --> P
    P --> I
    class I,O,P proceso
    class I foco
```

```nodos
I:
  titulo: Inform
  texto: Saber qué se gasta, quién lo gasta y en qué. Sin esta fase, optimizar es adivinar.
O:
  titulo: Optimize
  texto: Reducir el desperdicio y conseguir mejores tarifas.
P:
  titulo: Operate
  texto: Convertirlo en costumbre, con objetivos, automatización y gobierno.
```

## Personas y dominios

Los papeles centrales son el profesional de FinOps, ingeniería, finanzas, dirección, compras y producto. Colaboran además áreas como seguridad o sostenibilidad.

| Dominio | Para qué |
|---|---|
| Entender el uso y el coste | Datos, asignación, informes y anomalías |
| Cuantificar el valor de negocio | Planificar, prever, presupuestar y economía unitaria |
| Optimizar el uso y el coste | Arquitectura, uso, tarifas, licencias y sostenibilidad |
| Gestionar la práctica | Gobierno, formación, herramientas y repercusión |

El marco ya no es solo para la nube pública: sus **categorías de tecnología** incluyen IA, software como servicio, plataformas de datos, nube privada, licencias y centros de datos.

## Puntos clave

- FinOps maximiza el valor de la tecnología, no solo reduce costes.
- Seis principios: colaboración, valor, responsabilidad, datos, impulso central y coste variable.
- Tres fases en ciclo: Inform, Optimize y Operate.
- Cuatro dominios agrupan sus capacidades.
- Abarca también IA, software como servicio y centros de datos.

## Referencias

- FinOps Foundation, [marco](https://www.finops.org/framework/), [principios](https://www.finops.org/framework/principles/), [fases](https://www.finops.org/framework/phases/) y [papeles](https://www.finops.org/framework/personas/).

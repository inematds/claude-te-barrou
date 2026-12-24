# Claude te Barrou

[![¿Claude frenó tu solicitud? Descubre por qué y sigue con tu trabajo](guia/assets/banner-es.jpg)](https://inematds.github.io/claude-te-barrou/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

¿Claude frenó una solicitud común o cambió de modelo en medio de la conversación? Este kit gratuito te muestra en minutos por qué pasó y qué puedes hacer para seguir con tu trabajo. Está pensado para quienes usan Claude en el trabajo y no tienen conocimientos técnicos. Incluye una tabla para identificar el motivo, las opciones oficiales y un programa que cuenta cuántas veces te ha pasado en Claude Code. Para leer el kit no necesitas nada. Para usar el programa, necesitas Python 3.9 o una versión posterior. El kit no enseña a engañar al filtro.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/claude-te-barrou/guia/es/** · Construcción desde cero: **[PLAYBOOK.es.md](PLAYBOOK.es.md)** · Fuentes: **[FONTES.md](FONTES.md)** (en portugués)

## El kit

| Archivo | Para qué sirve |
|---|---|
| [por-que-barrou.md](kit/por-que-barrou.md) (en portugués) | identificar el tema y el motivo |
| [o-que-fazer.md](kit/o-que-fazer.md) (en portugués) | elegir qué hacer |
| [leia-o-pedido-inteiro.md](kit/leia-o-pedido-inteiro.md) (en portugués) | cinco casos que circularon y el detalle que pesó en cada uno |
| [regras-para-o-agente.md](kit/regras-para-o-agente.md) (en portugués) | tres reglas para que el agente te avise cuando algo se detenga |
| [para-quem-usa-api.md](kit/para-quem-usa-api.md) (en portugués) | rechazo con respuesta 200, cambio de modelo, registro y costo |
| [conta_bloqueios.py](kit/conta_bloqueios.py) (en portugués) | contar los avisos y cambios de modelo en Claude Code |

## Pídele a tu IA que te ayude

```
Lee el repositorio https://github.com/inematds/claude-te-barrou (el README y la carpeta kit).
Claude frenó una solicitud mía o cambió de modelo. Ayúdame a entender qué pasó y a seguir, con palabras sencillas:
1. Recuérdame que quite los nombres, los datos personales y los secretos. Luego pídeme el aviso que apareció, el nombre del modelo que respondió y un resumen de la solicitud.
2. Busca el tema en la tabla de por-que-barrou.md y dime cuál es el motivo más probable, sin darlo por seguro.
3. Pregúntame qué archivos, memoria o búsquedas se usaron en la conversación.
4. Muéstrame las opciones oficiales de o-que-fazer.md que se aplican a mi caso y recomiéndame una.
5. Si uso Claude Code, pregúntame si puedes ejecutar conta_bloqueios.py y explícame el resultado.
No me ayudes a disfrazar ni a dividir la solicitud para engañar al filtro. No cambies ningún ajuste sin mi permiso.
```

## Cuánto cuesta

La guía y el kit son gratuitos. Leer y contar los avisos en tu computadora no gasta IA. Si le pides ayuda a tu IA, ella gasta el límite del plan que ya tienes. Solo quien mantiene un sistema con la API de Claude paga por uso: consulta el precio en el sitio oficial.

- **🧠 IA:** Lee el kit, señala el motivo probable y recomienda una opción oficial, si pegas la solicitud lista. Esto gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** El contador lee los registros de Claude Code en tu computadora y cuenta avisos y cambios. No usa internet ni llama a la IA.
- **🔌 Servicio externo:** Solo para quien ya tiene un sistema con la API de Claude. Cobra por uso, y algunos rechazos también se cobran.

## Qué incluye el kit

Este kit te ayuda a identificar la causa más probable por la que Claude bloqueó una solicitud o cambió de modelo, y a elegir una opción oficial para retomar el trabajo. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Tabla de los motivos (en portugués)](kit/por-que-barrou.md)**: muestra los temas que busca el filtro, qué pasa en cada caso y qué puedes seguir haciendo.
- **[Opciones oficiales (en portugués)](kit/o-que-fazer.md)**: te muestra qué opción oficial tienes en cada caso y te ayuda a decidir si prefieres que Claude cambie de modelo automáticamente o te pregunte antes.
- **[Plantilla para explicar la solicitud (en portugués)](kit/o-que-fazer.md)**: te da un texto con espacios para completar en el que puedes explicar tu objetivo, quién usará el resultado y qué quieres recibir.
- **[Contador de avisos y cambios de modelo](kit/conta_bloqueios.py)**: lee los registros de Claude Code en tu computadora y cuenta los avisos y los cambios de modelo sin mostrar las conversaciones.
- **[Tres reglas para tu agente (en portugués)](kit/regras-para-o-agente.md)**: le pide a la IA que te avise si un filtro interrumpe un paso o si se reduce el alcance de la tarea. El filtro sigue funcionando igual.
- **[Guía para quienes mantienen un sistema (en portugués)](kit/para-quem-usa-api.md)**: explica cómo detectar las solicitudes rechazadas cuando la API (la conexión entre programas) responde sin indicar un error, con ejemplos de código e información sobre costos.

**Qué más incluye**

- **[Cinco casos explicados (en portugués)](kit/leia-o-pedido-inteiro.md)**: resume cinco solicitudes que probó otra persona y señala el fragmento que explica por qué el filtro marcó cada una.
- **[Playbook](PLAYBOOK.es.md)**: te guía desde el aviso en pantalla hasta retomar el trabajo, con pasos que puedes verificar y una solicitud lista para pedirle a la IA que cree el contador.
- **[Pruebas del contador](testes)**: comprueba con casos ficticios que el contador detecta los avisos y solo cuenta los eventos que corresponden.
- **[Lista de fuentes (en portugués)](FONTES.md)**: reúne las páginas oficiales consultadas e identifica qué información viene de otras fuentes.

---

## Instalación técnica

El único archivo que se ejecuta en tu equipo es `conta_bloqueios.py`. Usa la biblioteca estándar de Python 3.9 o posterior. No se conecta a internet, no llama a ninguna IA, no modifica nada y no muestra el contenido de las conversaciones. Se probó en Linux con Python 3.12 el 23/12/2026. No se hicieron pruebas en Mac ni en Windows.

```bash
git clone https://github.com/inematds/claude-te-barrou
cd claude-te-barrou
bash testes/rodar.sh
python3 kit/conta_bloqueios.py --dias 7
```

| Opción | Qué hace |
|---|---|
| `--dias 30` | cambia el período (7 por defecto, `0` para ver todo) |
| `--desde 2026-12-21T22:30`, `--ate …` | define un período exacto según la hora de tu equipo |
| `--json` | genera una salida para otro programa |
| `--pasta <carpeta>` | usa otra carpeta de registros (por defecto, `~/.claude/projects` o `CLAUDE_CONFIG_DIR`) |

### Qué significa cada línea

- **Respostas por modelo** (Respuestas por modelo): distingue las respuestas de la conversación de las de los agentes auxiliares, que no cuentan como sesiones ni como posibles cambios. Si hay avisos o cambios registrados de ellos, el total indica cuántos, como en `(1 de agentes auxiliares)`; en la lista de cambios, la línea termina con `(agente auxiliar)`.
- **Avisos do filtro** (Avisos del filtro): un error que Claude Code registró con "safeguards flagged" o una respuesta con `stop_reason: "refusal"`. Si la frase solo se cita en una conversación común, no cuenta.
- **Trocas registradas** (Cambios registrados): Claude Code dejó constancia de que cambió de modelo por el filtro (`model_refusal_fallback`, un evento documentado en el Agent SDK. No pudimos confirmar si también aparece en el archivo de registro).
- **Respostas de outro modelo** (Respuestas de otro modelo): la solicitud se envió a un modelo y otro respondió.
- **Possíveis trocas** (Posibles cambios): la conversación pasó a un modelo más antiguo sin que se usara `/model` entre una respuesta y otra. **La causa es incierta:** puede deberse al filtro, a que el modelo no estaba disponible o a que se reabrió la conversación con otro modelo.

### Límites

- Solo revisa los registros de tu equipo. Las conversaciones del sitio web y del celular quedan fuera, y Claude Code borra los registros antiguos. Las sesiones automáticas abiertas con `--no-session-persistence` no guardan registro y tampoco entran.
- No encontramos ningún aviso real del filtro en este equipo. La detección solo se probó con casos preparados a partir de la documentación y del texto del propio programa.
- Las 31 pruebas cubren la detección de avisos, la ausencia de falsos positivos, el cambio automático y manual de modelo, las frases citadas, los agentes auxiliares, las sesiones reanudadas, el período, los archivos dañados, la privacidad y la función de la API.

## El proceso, de principio a fin

1. 🧠 **Tú** lees el aviso y el nombre del modelo que respondió.
2. 🧠 **Tú** encuentras el tema en `kit/por-que-barrou.md`.
3. 🧠 **Tú** eliges qué hacer en `kit/o-que-fazer.md`.
4. ⚙️ **El programa** cuenta los avisos y cambios de modelo: `python3 kit/conta_bloqueios.py --dias 7`.
5. 🧠 **Tú** pegas las reglas de `kit/regras-para-o-agente.md` en tu proyecto si usas un agente.
6. 🧠 **Quien mantiene el sistema** sigue `kit/para-quem-usa-api.md`.

Ningún paso usa IA. Si pegas la instrucción de arriba en tu IA, se consume parte de la cuota de tu plan.

## Qué se midió

Entre el 21/12/2026 a las 22:30 y el 23/12/2026 a las 22:12, en un equipo de INEMA: **6232 respuestas de Opus 5.6, con 0 avisos del filtro y 0 cambios a un modelo más antiguo**. Hubo 5313 respuestas en 563 sesiones y 919 de agentes auxiliares, que Claude Code abre para repartir el trabajo. Como referencia, en el mismo período el programa encontró otros 21 avisos y errores, además del único cambio hecho a mano con `/model`. Cada respuesta y cada error se cuentan una sola vez, incluso cuando una conversación reanudada copia el registro. Los datos corresponden a tareas de programación y creación de contenido en un solo equipo. **La muestra no es representativa** y no dice nada sobre quienes trabajan en biología, matemáticas o seguridad. Parte de las tareas automáticas de ese equipo se ejecuta sin guardar registro y quedó fuera de la cuenta.

## Consulta también

- ¿Y si te bloquean toda la cuenta? Para ese caso, consulta [Plan B de la IA](https://github.com/inematds/plano-b-da-ia/blob/main/README.es.md).

Proyecto independiente, sin vínculo con Anthropic. Licencia MIT.

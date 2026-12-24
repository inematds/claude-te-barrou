# Guía práctica: del aviso en pantalla a retomar el trabajo

## 1. Qué vas a preparar

Una forma de entender por qué se frenó una solicitud, elegir cómo seguir y detectar si vuelve a pasar.

```mermaid
flowchart LR
  A[Aviso u otro modelo] --> B[Identificar el tema]
  B --> C[Revisar qué más se leyó]
  C --> D{¿El tema está sujeto al filtro?}
  D -->|imagen o copia del razonamiento| H[Editar o volver a empezar sin eso]
  H --> G
  D -->|no| E[Explicar mejor y reenviar]
  D -->|sí| F[Modelo más antiguo o verificación]
  E --> G[Contar y registrar]
  F --> G
```

## 2. Antes de empezar

- Una cuenta de Claude. Para el paso 3, necesitas haber usado Claude Code en esta computadora y tener Python 3.9+ y git.
- El kit es gratis. Se probó en Linux con Python 3.12 el 23/12/2026.

## 3. La estructura final de carpetas

```
claude-te-barrou/
├── kit/
│   ├── por-que-barrou.md          tema, motivo y destino
│   ├── o-que-fazer.md             las opciones oficiales
│   ├── leia-o-pedido-inteiro.md   cinco casos y el detalle que pesó
│   ├── regras-para-o-agente.md    tres reglas para pegar
│   ├── para-quem-usa-api.md       sistemas que usan la API
│   └── conta_bloqueios.py         el contador
├── testes/                        tres archivos y el script rodar.sh
├── FONTES.md                      páginas oficiales (en portugués)
└── guia/                          la página de Claude te Barrou
```

## 4. Pasos

### Paso 1 · Configurar el cambio de modelo — 🧠 tú
En Claude, ve a Settings > Capabilities > Switch models when a message is flagged. En Claude Code, usa `/config`.
Comprueba si el modelo cambia automáticamente durante la conversación o si Claude se detiene y te pregunta.

### Paso 2 · Descargar y probar — 🧠 tú
```bash
git clone https://github.com/inematds/claude-te-barrou && cd claude-te-barrou
bash testes/rodar.sh
```
Comprueba que aparezca `OK` tres veces.

### Paso 3 · Contar — ⚙️ programa
```bash
python3 kit/conta_bloqueios.py --dias 7
```
Comprueba que `Respostas por modelo` (Respuestas por modelo) muestre los modelos que usas. Si la lista está vacía, revisa la carpeta y el período antes de dar por válido el recuento de cero avisos.

### Paso 4 · Agregar las reglas al proyecto — 🧠 tú
Copia el bloque de [regras-para-o-agente.md](kit/regras-para-o-agente.md) (en portugués) a `CLAUDE.md` o `AGENTS.md`.
En una sesión nueva, pregunta «¿Qué haces si un filtro detiene un paso?».

### Paso 5 · Revisar tu sistema si usa la API — 🧠 tú
Sigue la lista de verificación de [para-quem-usa-api.md](kit/para-quem-usa-api.md) (en portugués).
Comprueba que una respuesta de prueba con `stop_reason: "refusal"` quede registrada como un rechazo y se excluya de los casos exitosos.

### Crear el contador con tu IA (opcional) — 🤖 Claude Code o Codex
```
Crea conta_bloqueios.py: un solo archivo, Python 3.9+, solo la biblioteca estándar, solo lectura y sin acceso a internet.
Lee los archivos .jsonl de ~/.claude/projects y cuenta las sesiones, las respuestas por modelo (message.id único en líneas
type=assistant) y los avisos del filtro (solo en líneas de error o con stop_reason "refusal", excluyendo las frases citadas
en una conversación). Cuenta por separado los cambios a un modelo más antiguo sin un /model de por medio e indica que la causa
es incierta. Excluye a los agentes auxiliares de la comparación. Nunca imprimas el contenido de las conversaciones.
Escribe pruebas con datos preparados para estos casos: hay coincidencias, no hay coincidencias, cambio automático, cambio manual y frase citada.
```

## 5. Hacer seguimiento

Si quieres ejecutarlo todos los lunes a las 9 h, agrega esta línea en `crontab -e` (las pruebas no cubren esta configuración):
```
0 9 * * 1 cd <CARPETA_DEL_KIT> && python3 kit/conta_bloqueios.py --dias 7 >> <CARPETA_DEL_KIT>/semana.log 2>&1
```
Para detener la ejecución programada, borra la línea.

## 6. Si algo falla

| Qué aparece | Qué hacer |
|---|---|
| `Não achei a pasta de registros` (No encontré la carpeta de registros) | Usa `--pasta` o comprueba que hayas usado Claude Code en esta computadora |
| `nenhuma` (ninguna) en las respuestas por modelo | Aumenta `--dias` |
| Muchos «posibles cambios» | Revisa si vuelves a abrir conversaciones con otro modelo. El programa desconoce la causa del cambio |
| Cero avisos aunque viste uno | Es posible que haya cambiado el formato del registro. Abre una issue y omite el contenido de la conversación |

## 7. Próximos pasos

- Vuelve a consultar la [página oficial](https://support.claude.com/en/articles/16049681-why-claude-switched-models-in-your-conversation-with-opus-models) de vez en cuando. La empresa dice que va a flexibilizar los filtros.

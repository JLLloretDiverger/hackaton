# 🤖 Agentes Challenge

¡Bienvenido a la prueba de Agentes! Aquí no buscamos un simple script de ida y vuelta; queremos ver cómo diseñas un sistema donde el modelo toma decisiones, usa herramientas (tools) y orquesta múltiples pasos para resolver un problema complejo.

Se pueden usar herramientas (Cursor, Claude Code, etc.) y frameworks o SDKs  (no tenéis que programar el código de como funciona un agente). El objetivo es que os centréis en la **lógica, los roles y el flujo de trabajo**.

## 🎯 Instrucciones

Elige **UNO** de los siguientes cuatro casos de uso y desarrolla tu solución. 

Para obtener el badge "AI Ready", debes cumplir con el **MVP (Mínimo Producto Viable)** del caso que elijas. Todo lo que construyas por encima de eso (los Puntos Extra) servirá para destacar en la evaluación final.

---

### Caso 1: El Creador de Presentaciones (PPT Agent)
Crea un sistema de agentes que, dado un tema (un documento/documentación de proyecto, un informe/s o una lista de noticias/temas que se quiera hablar), sea capaz de estructurar y diseñar una presentación.

* **MVP (Para el Badge):**
    * El sistema debe contar con al menos dos roles (ej. un Investigador/Estructurador y un Diseñador de Slides).
    * El output final debe ser un documento estructurado (Markdown o JSON) que incluya: el título de cada slide, los *bullet points* de contenido y un **prompt detallado** describiendo la imagen ideal para acompañar esa slide. 
    * Debe cubrir el 80% de las ideas principales que se hablen en el tema original.
    * 📄 Puedes usar el archivo de ejemplo `tema_presentacion.md` incluido en esta carpeta como input de prueba.
* **🌟 Puntos Extra:**
    * Un agente evaluador que juzgue el resultado final (en caso de no existir) con una rubrica (calidad, coherencia, cobertura del tema) y genere una puntuación con justificación antes de entregar el output
    * Que el script genere físicamente el archivo `.pptx` estructurado.
    * Que el sistema incluya una tool de generación de imágenes (API) y descargue/inserte las imágenes reales en la presentación o las guarde en una carpeta.

### Caso 2: Deep Research para Informe de Cliente
Crea un sistema de agentes que redacte un informe final a medida para un cliente. No queremos un informe genérico de Wikipedia; el sistema debe cruzar información externa con directrices internas.

* **MVP (Para el Badge):**
    * El sistema debe usar una **herramienta de búsqueda en internet** (como la integrada en el SDK de Google) para investigar sobre un tema.
    * Debe inyectar y procesar contexto interno (puedes usar el archivo `notas_reunion_cliente.md` incluido en esta carpeta, o crear tu propio documento con instrucciones del cliente).
    * El informe debe tener secciones mínimas obligatorias: Índice de contenidos, resumen ejecutivo, hallazgos principales (no es un nombre literal en este caso, esta sección expande los contenidos) y conclusiones o acciones a tomar dependiendo del tipo de informe.
    * El output debe ser un informe cohesionado que mezcle las fuentes y especificidades del cliente de forma coherente.
* **🌟 Puntos Extra:**
    * Implementar un agente "Revisor" o "QA" que lea el borrador, critique si se desvía de las notas de la reunión, y obligue al redactor a iterar una segunda versión.
    * Incluir citas o referencias reales a las fuentes encontradas en internet o documentos del cliente.
    * Pueda generar tablas y/o diagramas

### Caso 3: Asistente de Bandeja de Entrada (Inbox Triage)
Crea un sistema que lea el correo electrónico y actúe como un asistente ejecutivo, organizando el caos diario.

* **MVP (Para el Badge):**
    * Conecta el sistema al archivo `inbox.json` incluido en esta carpeta con correos simulados.
    * Los agentes deben leer los correos y clasificar la información para generar un resumen claro: Tareas de la semana, emails pendientes de responder, menciones no resueltas y tareas.
* **🌟 Puntos Extra:**
    * Lea el archivo `calendar.json` (también incluido) para ver reuniones programadas y detecte si hay algún conflicto entre las tareas pendientes y las reuniones programadas.
    * Que el sistema redacte automáticamente "Borradores de respuesta" sugeridos para los correos marcados como pendientes.
    * Que el sistema asigne un nivel de prioridad (Alta/Media/Baja) a las tareas basándose en el tono o urgencia del remitente.

### Caso 4: Documentador Automático de Proyectos
Crea un sistema de agentes que, dado un repositorio de código, entienda qué hace y genere la documentación base del proyecto.

* **MVP (Para el Badge):**
    * El sistema debe ser capaz de leer múltiples archivos locales (te recomendamos usar un repo sencillo, como el de vuestra primera práctica de AI-Ready).
    * Debe generar un documento/documentos de: arquitectura general, flujos de ejecución, descripción de funcionalidades principales y readme de cómo ejecutar el proyecto.
* **🌟 Puntos Extra:**
    * Que el agente genere código para diagramas (por ejemplo, output en sintaxis Mermaid.js para pintar diagramas de flujo).
    * Que un agente "Auditor" identifique posibles puntos de mejora en el código o vulnerabilidades básicas y las añada como un anexo a la documentación.
    * Que dé una puntuación acerca del nivel de deuda técnica de proyecto

---

## 🚀 Recordatorios Finales

* **Empieza por el MVP:** Asegura la funcionalidad mínima para conseguir el badge antes de liarte con las integraciones complejas de los puntos extra.
* **Documenta cómo ejecutarlo:** Incluye en tu código o en un pequeño archivo cómo debemos lanzar tu script (ej. `python main.py`).
* **API Keys:** Si usas herramientas de terceros, asegúrate de que cargan las keys desde un archivo `.env`. ¡No subas tus keys al repositorio en el commit final!


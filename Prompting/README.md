# 📝 Prompting Challenge

¡Bienvenido a la prueba de Prompting! Aquí no buscamos que integres librerías complejas ni construyas pipelines elaborados; queremos ver si eres capaz de resolver un problema real **diseñando, encadenando y refinando las instrucciones** que le das al modelo.

Se pueden usar herramientas (Cursor, Claude Code, etc.) y cualquier SDK o librería para llamar a la API. El objetivo es que os centréis en **la calidad y estructura de los prompts**, no en el código que los rodea.

---

## 🎯 El Reto: Clasificación + Extracción en Cadena sobre Reseñas

Trabajaréis con el archivo `dataset_sample.csv` incluido en esta carpeta: **150 reseñas reales de productos** extraídas del dataset público Amazon Reviews, con título y descripción de cada reseña.

El reto consiste en construir un **pipeline de 3 prompts encadenados**, donde la salida de cada uno alimenta al siguiente:

---

### Prompt 1 — Clasificación de Sentimiento

Dado el texto de la reseña (`titulo` + `descripcion`), el modelo debe clasificarla en una de estas tres categorías:

```
positivo | negativo | neutro
```

- El prompt debe funcionar bien con reseñas **ambiguas** (elogian un aspecto pero critican otro).
- No vale simplemente pedirle "clasifica el sentimiento": tenéis que diseñar un prompt **robusto, preciso y consistente**.

---

### Prompt 2 — Extracción Condicional de Aspectos

Usando el sentimiento obtenido en el Prompt 1, el modelo debe extraer los **aspectos concretos mencionados** en la reseña:

| Aspecto | Qué captura |
|---|---|
| `producto` | Calidad, características, funcionamiento del artículo |
| `precio` | Relación calidad-precio, caro/barato, oferta |
| `envio` | Tiempos de entrega, packaging, estado al llegar |
| `servicio` | Atención al cliente, vendedor, devoluciones |

> El prompt debe ser **condicional**: el enfoque cambia según el sentimiento. No es lo mismo buscar quejas en una reseña negativa que puntos fuertes en una positiva.

---

### Prompt 3 — Generación de Resumen Estructurado en JSON

Con el sentimiento (Prompt 1) y los aspectos (Prompt 2), el modelo debe generar un **objeto JSON válido y parseable** con esta estructura exacta:

```json
{
  "id": 1,
  "sentimiento": "positivo | negativo | neutro",
  "puntuacion_estimada": 4,
  "aspectos": {
    "producto": "descripción breve o null",
    "precio": "descripción breve o null",
    "envio": "descripción breve o null",
    "servicio": "descripción breve o null"
  },
  "resumen": "Una frase que sintetice la reseña",
  "util_para_negocio": true
}
```

> ⚠️ El prompt debe garantizar que el JSON sea **siempre válido**: sin markdown, sin texto extra antes o después, sin campos inventados.

---

## 📊 Evaluación

|  Métrica | Objetivo                           |
|-------------------------------------------------------------|------------------------------------|
| **Accuracy de sentimiento** vs ground truth (`test_gt.csv`) | > 65%                              |
| **JSON válido** en cada respuesta (parseable sin errores)   | 100%                               |
|  **Coherencia** entre `sentimiento`, `aspectos` y `resumen` | Evaluación manual sobre 10 reseñas |

### ¿Cómo funciona el ground truth?

El archivo `test_gt.csv` contiene el `id` de cada reseña y su columna `C1` (puntuación original 1-5 estrellas del dataset de Amazon). La conversión para comparar con el Prompt 1 es:

| Estrellas (`C1`) | Sentimiento esperado |
|---|---|
| 1 – 2 | `negativo` |
| 3 | `neutro` |
| 4 – 5 | `positivo` |

---

## 🗂️ Archivos disponibles

| Archivo | Descripción |
|---|---|
| `dataset_sample.csv` | 150 reseñas con columnas `id`, `titulo`, `descripcion` — **este es tu input** |

---

## ✅ MVP (Para el Badge)

- [ ] Los **3 prompts funcionan en cadena** (output de uno → input del siguiente).
- [ ] El Prompt 3 genera **JSON válido y parseable** en el 100% de los casos probados(no quiere decir que acierte el 100% de los casos).
- [ ] Testado sobre un **mínimo de 10 reseñas** del dataset con resultados documentados.

## 🌟 Puntos Extra

- Añadir un **Prompt 0** de preprocesado que normalice la reseña antes de clasificar (mayúsculas, typos, lenguaje coloquial).
- Añadir un **Prompt 4** de autoevaluación: el modelo revisa su propio JSON y decide si es coherente o lo regenera.

---

## 🚀 Recordatorios Finales

* **Empieza por el MVP:** Haz que el pipeline funcione end-to-end antes de optimizar prompts individuales.
* **Guarda todas las versiones de tus prompts**, no solo la final. El proceso de iteración es parte de la evaluación.
* **API Keys:** Carga las keys desde un archivo `.env`. ¡No subas tus keys al repositorio en el commit final!


# Agente Conversacional

## 📝 Descripción General

Esta aplicación es un asistente de inteligencia artificial conversacional diseñado para interactuar con datos estructurados y no estructurados mediante lenguaje natural. El sistema incorpora sub-agentes especializados en diferentes tipos de consultas:

- **Sub-agentes SQL**: Ejecutan consultas en bases de datos relacionales y retornan resultados precisos para datos estructurados
- **Sub-agentes RAG (Retrieval-Augmented Generation)**: Generan respuestas contextualizadas recuperando información relevante de documentos y fuentes externas de conocimiento

El sistema soporta respuestas en streaming, mantiene contexto en conversaciones multi-turno y combina recuperación de datos en tiempo real con comprensión del lenguaje natural para ofrecer respuestas precisas y contextualizadas.

> Esta aplicación está diseñada de manera general para conectarse con bases de datos SQL o documentos tipo Markdown. Para dar funcionalidad y pruebas concretas, se ha configurado un contexto musical usando la base de datos de ejemplo Chinook, que contiene información sobre artistas, álbumes, canciones y registros de compras.

## 🎬 Demo

![Demo mostrando la interacción con el agente, consultas SQL y respuestas en streaming](./media/demo.gif)

## 🤖 Modelos de xAI

Esta aplicación utiliza modelos de pago de **xAI** para su funcionamiento:

- **🧠 Asistente Principal y RAG**: `grok-4-fast-reasoning` - Modelo optimizado para razonamiento y generación de respuestas contextuales
  - [Documentación oficial](https://docs.x.ai/docs/models/grok-4-fast-reasoning)

- **💾 Agente SQL**: `grok-code-fast-1` - Modelo especializado en generación y ejecución de consultas SQL
  - [Documentación oficial](https://docs.x.ai/docs/models/grok-code-fast-1)

> **🔑 Requisito de API Key**: Estos modelos requieren una suscripción activa a xAI. Debes obtener una API key y configurarla en el archivo `.env` bajo el nombre `XAI_API_KEY`

## ⚡ Funcionalidades Principales

- **🔍 Sub-Agentes SQL**: Ejecución directa de consultas en bases de datos relacionales usando `grok-code-fast-1`
- **📚 Sub-Agentes RAG**: Generación de respuestas basadas en documentos y fuentes externas de conocimiento usando `grok-4-fast-reasoning`
- **🌊 Respuestas en Streaming**: Visualización de resultados en tiempo real durante la generación
- **💾 Gestión de Contexto**: Memoria de conversación persistente para interacciones multi-turno
- **🔧 Arquitectura Modular**: Diseño extensible para agregar nuevos sub-agentes y fuentes de datos

> **💡 Nota**: Esta aplicación está diseñada para conectarse con bases de datos SQL o documentos Markdown. Para demostración y pruebas, se ha configurado un contexto musical utilizando la base de datos de ejemplo Chinook, que contiene información sobre artistas, álbumes, canciones y registros de compras.

## 🛠️ Herramientas

Para interactuar con el agente se proporciona una aplicación de terminal llamada `test.py` (ver sección de Uso Básico).

## 📋 Requisitos

### 🔧 Prerrequisitos del Sistema
- Docker
- Git LFS
- **Cuenta activa en xAI con API key válida**

### 🔑 Configuración de API Key
Crear un archivo `.env` con la siguiente variable:
```
XAI_API_KEY=tu_api_key
```

### 📦 Dependencias para test.py
- `httpx`
- `rich`
- `prompt_toolkit`

## 🚀 Uso Básico

### 1. 🏗️ Construcción de la Imagen Docker

Ejecutar el siguiente comando para construir la imagen Docker:

```bash
docker build -t agente agent/
```

### 2. 🐳 Ejecución del Contenedor

Iniciar el contenedor con el siguiente comando:

```bash
docker run --rm -p 8000:8000 --env-file .env --name api agente
```

### 3. 💬 Interacción con el Agente

La aplicación incluye una interfaz de terminal que permite comunicarse con la REST API. Para utilizarla:

```bash
python test.py
```

## 📜 Licencia

Este proyecto está bajo la Licencia MIT - consulta el archivo [LICENSE](./LICENSE) para más detalles.

## 🙏 Agradecimientos

### 🧠 Frameworks de IA y Machine Learning
- [Hugging Face](https://huggingface.co/)
- [LangChain](https://www.langchain.com/)
- [LangGraph](https://www.langchain.com/langgraph)
- [FAISS](https://faiss.ai/)

### 🌐 Framework Web
- [FastAPI](https://fastapi.tiangolo.com/)

### 🤖 Proveedor de Modelos
- [xAI](https://x.ai/) por proporcionar los modelos Grok utilizados en esta aplicación

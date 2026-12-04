# API Deployment Journey

## 1. Descripción del Repositorio

**API Deployment Journey** es un proyecto orientado a documentar y poner en práctica diferentes estrategias de despliegue de una API REST, explorando las herramientas, tecnologías e infraestructuras utilizadas en cada escenario.

El proyecto toma como punto de partida una API desarrollada con Flask y utiliza una misma aplicación para experimentar con diferentes alternativas de ejecución y despliegue, desde un entorno local hasta infraestructuras basadas en servicios de nube.

Cada etapa aborda un escenario específico, documentando su arquitectura, configuración, implementación y validación.

## 2. Objetivo del Proyecto

El objetivo principal es comprender y aplicar diferentes enfoques de despliegue de aplicaciones backend, identificando los componentes involucrados y las consideraciones técnicas de cada alternativa.

A través de este recorrido se busca:

- Comprender las diferencias entre los distintos escenarios de despliegue.
- Aplicar herramientas de contenerización y orquestación.
- Explorar alternativas de infraestructura y servicios cloud.
- Documentar las configuraciones y procedimientos necesarios para cada escenario.
- Validar el funcionamiento de la API después de cada implementación.

## 3. API Utilizada

Para desarrollar este recorrido se utiliza una API REST denominada **Evaluación del Riesgo de Infarto de Miocardio**.

La aplicación está desarrollada con Flask e implementa un modelo de Machine Learning basado en Random Forest para realizar predicciones de riesgo. Asimismo, incorpora PostgreSQL para la persistencia de las evaluaciones y una arquitectura en capas para organizar sus componentes.

La API constituye la aplicación base utilizada a lo largo de las diferentes etapas del proyecto.

Para conocer su arquitectura, características técnicas, endpoints y ejemplos de solicitudes, consulta la [Documentación de la API](./API_Documentation.md).

## 4. Etapas de Despliegue

El proyecto se desarrolla progresivamente mediante diferentes etapas, cada una enfocada en una estrategia de despliegue específica.

Las etapas se documentan individualmente, incluyendo su arquitectura, herramientas utilizadas, procedimiento de implementación y pruebas de validación.


> 🚧 Esta sección se irá actualizando a medida que se incorporen nuevos stages.

| #  | Stage                 | Documentation                    | Estado           |
| -- | ------------------------ | ---------------------------------------- | ---------------- |
| 01 | Despliegue Local | [Stage 1 — Despliegue local](./stage-1-local/Stage_1_Documentation.md)| 🟢 Desarrollado |
| 02 | Despliegue Contenedores | [Stage 2 — Despliegue contenedores](./stage-2-contenedores/Stage_2_Documentation.md)| 🟢 Desarrollado |
| 03 | Despliegue Cloud (Amazon EC2) | [Stage 2 — Despliegue Cloud EC2](./stage-3-cloud-ec2/Stage_3_Documentation.md)| 🟢 Desarrollado |

## 5. Estructura de la Documentación

La documentación del proyecto se organiza en dos niveles principales:

- **Documentación de la API:** describe la arquitectura, las características técnicas y el funcionamiento de la aplicación.
- **Documentación por Stage:** explica los procedimientos, configuraciones, arquitecturas y validaciones correspondientes a cada escenario de despliegue.

Esta organización permite mantener una documentación independiente para cada etapa, evitando duplicar información y facilitando la incorporación de nuevas estrategias.

## 6. Autor

**Brayan Neciosup Bolaños**

Data & Cloud Engineer
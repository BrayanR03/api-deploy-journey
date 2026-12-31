
# Stage 2 — Despliegue en Contenedores

## 1. Descripción del Stage

En esta segunda etapa exploraremos diferentes estrategias de despliegue utilizando contenedores Docker, comenzando con una implementación básica e identificando progresivamente las malas prácticas que pueden surgir durante el proceso.

El objetivo es evolucionar desde una contenerización inicial de la aplicación hasta establecer una configuración más organizada y reproducible, aplicando buenas prácticas que sirvan como base para futuros despliegues en la nube.

Para ello, utilizaremos **Docker** como herramienta principal para la construcción de imágenes y ejecución de contenedores.
Si deseas profundizar en los conceptos y funcionalidades de esta tecnología, puedes consultar mi repositorio: [Docker desde cero](https://github.com/BrayanR03/Docker-Desde-Cero).

## 2. Preparación del Proyecto

Para comenzar, debes clonar el repositorio desde GitHub:

```bash
git clone https://github.com/BrayanR03/api-deploy-journey.git
```

Una vez clonado, ingresa a la carpeta correspondiente a esta etapa.

### 2.1. Configuración de UV

El proyecto utiliza **UV** como gestor de paquetes y dependencias de Python.

Para preparar el entorno de ejecución, debes:

1. Tener instalado UV en tu máquina. Puedes consultar su documentación oficial: https://docs.astral.sh/uv/
2. Ejecutar la sincronización de las dependencias del proyecto:

```bash
uv sync
```

Este comando instalará las dependencias definidas en `pyproject.toml` y `uv.lock`, preparando el entorno necesario para trabajar con la aplicación.

### 2.2. Obtención del modelo de Machine Learning

La API requiere disponer del modelo de Machine Learning previamente entrenado y almacenado en formato `.pkl`.

Para obtenerlo:

1. Dirígete a la carpeta `app/static/`.
2. Abre el archivo `model_mi_pkl.txt`.
3. Accede al enlace de Google Drive proporcionado.
4. Descarga el archivo del modelo en formato `.pkl`.
5. Coloca el archivo descargado dentro de `app/static/`.

**Importante:** El archivo descargado debe conservar exactamente su nombre original y ubicarse en `app/static/`, respetando la ruta esperada por la aplicación.

### 2.3. Ejecución en una carpeta independiente (Opcional)

Si deseas trabajar con la API en una carpeta independiente del repositorio original, puedes copiar los siguientes archivos y directorios:

```text
app/
migrations/
pyproject.toml
uv.lock
.python-version
.gitignore
README.md (opcional)
```

De esta manera, dispondrás de una copia independiente de la aplicación, evitando interferencias con otros archivos o componentes del repositorio original.

Considera que esta alternativa requiere conservar todos los recursos necesarios para ejecutar la API, incluyendo el modelo `.pkl` dentro de `app/static/`.

## 3. Docker en el Proyecto

En esta etapa utilizaremos Docker para contenerizar nuestra aplicación y abordar algunas de las limitaciones identificadas durante el despliegue local, principalmente la configuración individual de los entornos de desarrollo y las posibles inconsistencias entre las dependencias instaladas en diferentes máquinas.

A lo largo de esta sección construiremos una imagen para nuestra API, ejecutaremos un primer contenedor e identificaremos las oportunidades de mejora que posteriormente abordaremos mediante Docker Compose.

**Consideración para el entorno de desarrollo:** Este proyecto se desarrolla en Windows, por lo que debes tener instalado y ejecutar Docker Desktop durante los procedimientos de construcción y ejecución de contenedores.

Puedes consultar su instalación y configuración en mi serie: [Docker desde cero](https://github.com/BrayanR03/Docker-Desde-Cero).

### 3.1. Construcción de la imagen mediante Dockerfile

Una imagen Docker es una plantilla que contiene los componentes y las instrucciones necesarias para ejecutar nuestra aplicación.

Para definir cómo se construirá la imagen, crearemos un archivo denominado `Dockerfile`, ubicado en la raíz del proyecto, al mismo nivel que los directorios `app/` y `migrations/`.

Normalmente, cuando trabajamos con proyectos Python, encontramos ejemplos de Dockerfile que utilizan `pip` para instalar las dependencias. Sin embargo, en este proyecto utilizaremos **UV**, por lo que debemos adaptar las instrucciones de construcción de la imagen al gestor de paquetes que hemos definido.

Puedes revisar la primera implementación en el siguiente archivo:

[Docker/Paso-3.1/Dockerfile](../assets/archives/stage-2-contenedores/Docker/Paso-3.1/Dockerfile).

**Consideración sobre Gunicorn:**

Si revisamos el Dockerfile, encontraremos una instrucción similar a:

```dockerfile
CMD ["gunicorn", ...]
```

Esta instrucción define el comando que se ejecutará al iniciar el contenedor. En este caso, utilizamos **Gunicorn** como servidor WSGI de producción para ejecutar nuestra aplicación Flask.

A diferencia del servidor de desarrollo integrado de Flask, Gunicorn permite atender solicitudes HTTP mediante un servidor de aplicaciones adecuado para este tipo de despliegues.

Una vez definido el Dockerfile, construimos nuestra primera imagen mediante el siguiente comando:

```bash
docker build -t image_api_evaluate_mi .
```

Con esto, Docker utilizará las instrucciones del Dockerfile y el contexto de construcción del proyecto para generar la imagen `image_api_evaluate_mi`.

### 3.2. Configuración del archivo .dockerignore

De la misma manera que utilizamos `.gitignore` para excluir archivos y directorios del repositorio Git, Docker dispone de `.dockerignore` para excluir determinados elementos del contexto de construcción de una imagen.

Esto permite evitar que archivos innecesarios o información sensible sean incluidos accidentalmente durante el proceso de construcción.

Como estamos trabajando con UV, podemos tomar como referencia las exclusiones definidas en el `.gitignore` proporcionado por el proyecto y trasladar aquellas que también deban aplicarse al contexto de Docker.

Para esta primera implementación, utilizaremos el siguiente archivo:

[Docker/Paso-3.2/.dockerignore](../assets/archives/stage-2-contenedores/Docker/Paso-3.2/.dockerignore).

**Consideración sobre el modelo de Machine Learning:**

Si revisamos la carpeta `app/static/` del Stage 1, encontraremos un archivo `.txt` que contiene el enlace para descargar el modelo desde Google Drive.

Para esta primera implementación, descargaremos previamente el modelo `.pkl` y lo almacenaremos directamente en `app/static/`, de manera que pueda incluirse durante la construcción de la imagen.

Por este motivo, inicialmente mantendremos una configuración de `.dockerignore` que permita incorporar el modelo a la imagen. Posteriormente, modificaremos esta estrategia para evitar que el archivo `.pkl` forme parte de la imagen construida.

El archivo `.dockerignore` debe ubicarse en la raíz del proyecto, al mismo nivel que el Dockerfile.

### 3.3. Primera ejecución de la aplicación en un contenedor

Una vez construida la imagen, podemos utilizarla para crear y ejecutar un contenedor Docker.

Un contenedor es una instancia ejecutable de una imagen que permite ejecutar nuestra aplicación de forma aislada, utilizando los componentes y dependencias definidos durante la construcción de dicha imagen.

Para iniciar nuestra API, ejecutaremos:

```bash
docker run -d --name container_api_evaluate_mi -p 5000:5000 image_api_evaluate_mi
```

En este comando:

- `-d`: ejecuta el contenedor en segundo plano.
- `--name`: establece un nombre para identificar el contenedor.
- `-p 5000:5000`: establece la correspondencia entre el puerto del host y el puerto del contenedor.
- `image_api_evaluate_mi`: indica la imagen utilizada para crear el contenedor.

**Identificación de las primeras malas prácticas**

Aunque hemos conseguido contenerizar nuestra aplicación, esta primera implementación presenta algunos problemas que debemos identificar antes de continuar:

1. **Exposición de información sensible:** Al no haber incluido `.env` en `.dockerignore`, y siempre que el Dockerfile copie su contenido al sistema de archivos de la imagen, podemos terminar incorporando nuestras variables de entorno y credenciales directamente en ella. Esto representa un riesgo de seguridad, especialmente cuando la imagen se comparte o publica en un registry.

   Puedes revisar el archivo de referencia utilizado en esta implementación: [Docker/Paso-3.3/.env.example](../assets/archives/stage-2-contenedores/Docker/Paso-3.3/.env.example).

2. **Dependencia de una base de datos local:** En esta primera implementación, PostgreSQL continúa ejecutándose fuera de Docker, directamente en nuestra máquina. Para permitir que la aplicación dentro del contenedor se comunique con dicha base de datos, utilizamos `host.docker.internal` como host en la cadena de conexión `DATABASE_URL`.

   Esta configuración permite que el contenedor acceda a un servicio que se encuentra en el host, pero mantiene una dependencia con la infraestructura local del desarrollador.

3. **Contenerización incompleta de la aplicación:** Únicamente hemos contenerizado la API, mientras que PostgreSQL continúa ejecutándose de manera independiente. Por lo tanto, la preparación de la base de datos, la configuración de sus variables de entorno y otros procedimientos siguen dependiendo de configuraciones manuales.

   Esto significa que todavía no contamos con un entorno completamente reproducible mediante contenedores.

### 3.4. Aplicación de buenas prácticas Docker (Iniciales)

Después de identificar las limitaciones de nuestra primera implementación, comenzaremos a incorporar mejoras para organizar el despliegue de los componentes de la aplicación.

**a). Excluir información sensible de la imagen**

El primer cambio consiste en incorporar `.env` dentro de `.dockerignore`.

De esta manera, evitamos que el archivo con nuestras credenciales y configuraciones sensibles sea incorporado al contexto de construcción de la imagen y, siempre que el Dockerfile respete esta exclusión, a su contenido final.

Puedes revisar la configuración aplicada en:

[Docker/Paso-3.4/.dockerignore](../assets/archives/stage-2-contenedores/Docker/Paso-3.4/.dockerignore).

**b). Contenerizar PostgreSQL**

Otra mejora consiste en ejecutar PostgreSQL dentro de un contenedor independiente de nuestra API.

Para ello, no necesitamos construir una imagen de base de datos desde cero. Docker Hub proporciona imágenes oficiales de PostgreSQL que podemos utilizar directamente.

Sin embargo, ahora tenemos dos componentes que deben ejecutarse de manera coordinada:

- Un contenedor para la API.
- Un contenedor para PostgreSQL.

En este escenario, resulta conveniente utilizar **Docker Compose**, una herramienta que permite definir y administrar aplicaciones compuestas por múltiples contenedores mediante un archivo de configuración.

Puedes profundizar en esta herramienta en mi documentación: [Docker Compose](https://github.com/BrayanR03/Docker-Desde-Cero/blob/main/Documentation/04_docker_compose.md).

Para nuestro proyecto, crearemos el archivo `docker-compose.yml` en la raíz, al mismo nivel que `Dockerfile` y `.dockerignore`.

Puedes revisar su implementación en:

[Docker/Paso-3.4/docker-compose.yml](../assets/archives/stage-2-contenedores/Docker/Paso-3.4/docker-compose.yml).

**c). Centralizar las variables de entorno**

Al incorporar Docker Compose, necesitamos establecer cómo se proporcionarán las variables de entorno que requieren tanto la API como PostgreSQL.

Para ello, mantendremos un archivo `.env` en la raíz del proyecto, junto a los archivos de configuración de Docker.

En el caso de la API, podemos utilizar `env_file` dentro de la definición del servicio para proporcionar las variables necesarias durante la ejecución del contenedor.

Por otro lado, para PostgreSQL podemos definir sus variables de entorno directamente en el archivo `docker-compose.yml`, utilizando la interpolación de variables con la sintaxis `${VARIABLE_ENV}`.

De esta manera, evitamos definir las credenciales directamente en el archivo Compose y centralizamos su configuración en `.env`.

Puedes utilizar como referencia el archivo:

[Docker/Paso-3.3/.env.example](../assets/archives/stage-2-contenedores/Docker/Paso-3.3/.env.example).

**Importante:** El archivo `.env` debe mantenerse excluido de Git y no debe incorporarse a la imagen Docker. Su utilización como archivo de configuración de Docker Compose no significa que deba copiarse al interior de los contenedores.

**d). Automatizar la aplicación de migraciones**

Recordemos que nuestra API utiliza Flask-Migrate para gestionar los cambios en el esquema de PostgreSQL.

En el despliegue local, cada desarrollador debía ejecutar manualmente el comando correspondiente para aplicar las migraciones antes de utilizar la API.

Con Docker Compose podemos incorporar esta operación dentro del comando de inicio del servicio de la API.

De esta manera, podemos establecer una secuencia en la que primero se apliquen las migraciones pendientes y posteriormente se inicie Gunicorn para atender las solicitudes.

Esto reduce las operaciones manuales necesarias para preparar el entorno y facilita que diferentes desarrolladores ejecuten la aplicación bajo una configuración común.

Es importante considerar que la base de datos debe encontrarse disponible antes de ejecutar las migraciones. Por ello, la configuración de inicio debe contemplar la disponibilidad de PostgreSQL y no limitarse únicamente a iniciar ambos contenedores simultáneamente.

**e). Centralizar la ejecución de los componentes**

Finalmente, al definir la API, PostgreSQL, las variables de entorno y los comandos de inicialización dentro de Docker Compose, conseguimos centralizar gran parte de la configuración del entorno.

De esta manera, ya no necesitamos ejecutar manualmente cada contenedor ni realizar individualmente todas las operaciones de preparación de la base de datos.

Docker Compose permite administrar estos componentes mediante una única configuración, facilitando la reproducción del entorno en diferentes máquinas.

**f). Subir imagen de API a Docker Hub**

En este caso, para facilitar los stages posteriores, se procederá a subir la imagen de la API para una ejecución rápida al ejecutar en un contenedor nuestra API. Para ello, seguiremos los siguientes pasos:

**i. Construir imagen con tu usuario de Docker Hub:**

```bash
docker build -t usuario_docker_hub/image_api_evaluate_mi .
```

**ii. Iniciar sesión:**

```bash
docker login
```

**iii. Subir imagen:**

```bash
docker push usuario_docker/image_api_evaluate_mi
```
Tu imagen ahora está disponible en la nube y puede descargarse desde cualquier equipo con Docker.

## 4. Ejecución de la API

Una vez definidos el Dockerfile, `.dockerignore`, `.env` y `docker-compose.yml`, podemos iniciar los servicios de nuestra aplicación mediante:

```bash
docker compose up -d
```

Este comando construirá las imágenes necesarias cuando corresponda y creará e iniciará los contenedores definidos en Docker Compose.

### 4.1. Verificación de los contenedores

Para comprobar que los contenedores se encuentran en ejecución, utilizaremos:

```bash
docker ps
```

Deberíamos identificar los servicios correspondientes a la API y PostgreSQL.

### 4.2. Inspección de la base de datos

También podemos acceder al contenedor de PostgreSQL para comprobar que las migraciones se hayan aplicado correctamente.

Ejecuta el siguiente comando, reemplazando los valores según los nombres y credenciales definidos en tu configuración:

```bash
docker exec -it contenedor_id psql -U usuario -d nombre_bd
```

Una vez dentro de PostgreSQL, podemos inspeccionar las tablas existentes:

```sql
\dt
```

Deberíamos encontrar la tabla `evaluations`, correspondiente a la estructura definida mediante las migraciones de nuestra aplicación.

Para consultar sus registros:

```sql
SELECT * FROM evaluations;
```

Finalmente, para salir de la consola de PostgreSQL:

```sql
\q
```

### 4.3. Validación del funcionamiento de la API

Una vez iniciados los servicios, corresponde realizar las pruebas funcionales para comprobar que la aplicación responde correctamente y puede interactuar con PostgreSQL y el modelo de Machine Learning.

Para ello:

1. Ejecuta las solicitudes correspondientes a los endpoints definidos en la documentación de la API.
2. Utiliza los ejemplos de entrada numérica y booleana proporcionados en la sección de datos de prueba.
3. Verifica que las predicciones generadas correspondan con los resultados esperados.
4. Comprueba que las evaluaciones se almacenen correctamente en PostgreSQL.
5. Valida las operaciones de consulta y eliminación de evaluaciones.

Los ejemplos de solicitudes y sus respectivos formatos de entrada se encuentran en la sección **Datos de Prueba** de [API_Documentation.md](../API_Documentation.md).

### 4.4. Evidencias de Ejecución

Las evidencias correspondientes a esta etapa se encuentran en:

```text
assets/
└── images/
    └── stage-2-contenedores/
```

En esta ubicación se presentan capturas de pantalla que permiten visualizar los resultados obtenidos durante las pruebas de funcionamiento de la API contenerizada.

## 5. Resultado del Stage

Al finalizar esta etapa, dispondremos de una aplicación contenerizada compuesta por dos servicios independientes:

- **API:** ejecutada mediante un contenedor Docker, utilizando Gunicorn como servidor WSGI.
- **PostgreSQL:** ejecutado mediante un contenedor independiente, encargado de almacenar las evaluaciones realizadas.

Asimismo, habremos centralizado la configuración de ambos servicios mediante Docker Compose, incorporando la gestión de variables de entorno y la aplicación automatizada de migraciones.

Esta implementación representa una evolución respecto al despliegue local, ya que permite reproducir el entorno de ejecución utilizando una configuración compartida.

En consecuencia, cuando otro desarrollador necesite ejecutar la aplicación, podrá obtener el proyecto y levantar los servicios mediante:

```bash
docker compose up -d
```

En futuras implementaciones, si publicamos las imágenes correspondientes en un registry como Docker Hub o Amazon Elastic Container Registry (ECR), también podremos facilitar su distribución y reutilización sin necesidad de construirlas nuevamente en cada máquina.

## 6. Limitaciones del Despliegue en Contenedores

Aunque la contenerización permite mejorar la organización, el aislamiento y la reproducibilidad del entorno, todavía existen algunas limitaciones que debemos considerar:

- **Disponibilidad local:** Aunque utilizamos contenedores, la aplicación continúa ejecutándose en la infraestructura local del desarrollador. Por lo tanto, este escenario no representa por sí mismo un despliegue público ni proporciona un endpoint accesible desde Internet.

- **Tamaño de la imagen Docker:** En esta primera implementación, el modelo de Machine Learning `.pkl` se incorpora directamente durante la construcción de la imagen de la API. Esto incrementa su tamaño y puede generar costos adicionales de almacenamiento y transferencia cuando las imágenes se distribuyan mediante un registry.

- **Persistencia de PostgreSQL:** La contenerización de la base de datos no garantiza por sí sola la persistencia de la información. Es necesario configurar adecuadamente los volúmenes para conservar los datos cuando los contenedores se eliminen o se vuelvan a crear.

- **Gestión de información sensible:** Aunque hemos excluido `.env` de la imagen y utilizamos variables de entorno para configurar los servicios, este mecanismo no sustituye una solución especializada de gestión de secretos. En escenarios productivos será necesario evaluar alternativas más seguras para administrar credenciales.

- **Disponibilidad y escalabilidad:** Ejecutar los componentes mediante Docker Compose en una máquina local no proporciona automáticamente alta disponibilidad, balanceo de carga ni escalabilidad distribuida. Estas capacidades requieren infraestructura y mecanismos adicionales.

- **Variantes para la función predict_evaluation_model_ml()**: En este caso, nuestra función tiene 2 variantes, la primera variante en [helpers.py](./app/utils/helpers.py)
  que permite realizar predicciones a nivel local. La segunda variante [helpers_v2.py](./app/utils/helpers_v2.py) permite realizar predicciones con el modelo .pkl
  almacenado en Amazon S3. Asimismo, el llamado de esa función en [evaluations_service.py](./app/services/evaluations_service.py) también se modifica.

Estas limitaciones permiten identificar nuevas oportunidades de mejora y justifican la evolución hacia otros escenarios de despliegue, especialmente aquellos que incorporan infraestructura y servicios administrados en la nube.

## 7. Autor

**Brayan Neciosup Bolaños**

Data & Cloud Engineer
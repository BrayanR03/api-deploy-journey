
# Stage 3 — Despliegue Cloud

## 1. Descripción del Stage

En esta tercera etapa exploraremos las formas de despliegue en la nube, en este caso, utilizaremos AWS como cloud provider Además, comenzaré explicando una implementación básica e identificar como mejorarla.

El objetivo es evolucionar desde una implementación base hasta establecer una configuración más escalable y utilizando diferentes servicios.

## 2. AWS en el Proyecto

En este caso, AWS es un cloud provider que ofrece mas de 200 servicios con diferentes objetivos y recursos para crear soluciones 
escalables y altamente disponibles. Para este proyecto de despliegue, usaremos diferentes servicios que solucionarán las limitaciones
encontradas en la etapa anterior.

### 2.1 Amazon S3 para el almacenamiento del ML (.pkl)

Una de las limitaciones de la etapa anterior, era que en la construción de la imagen se incluía el .pkl, el cuál
le daba mas peso a la imagen docker creada. Para ello, utilizaremos S3 un servicio de almacenamiento de objetos en AWS
de forma casi ilimitada.

Accedemos al servicio de Amazon S3 y seleccionamos:

```yml
    S3
      → Buckets
        → Create bucket
```

### a). Configuración del bucket

| Parámetro | Valor |
|---|---|
| Bucket type | `General purpose` |
| Bucket namespace | `Account Regional namespace` |
| Bucket name | `modelo-ml-pkl`|

> El resto de configuraciones se dejan por defecto. Click en `Create bucket` y luego como si fuese una carpeta drive, en la pestaña `Objects`, damos click en Upload y arrastramos el .pkl
del enlace drive [model_mi_pkl.txt](../assets/archives/stage-3-cloud-ec2/model_mi_pkl.txt) el cual debe descargarse previamente y subirle al bucket. Revisar imagen: [subida-modelo-pkl-s3.png](../assets/images/stage-3-cloud-ec2/subida-modelo-pkl-s3.png)

*Más adelante utilizaremos este .pkl almacenado en S3*

---

### 2.2 Amazon EC2 - Implementación base

Amazon EC2 permite aprovisionar máquinas virtuales en la nube con múltiples opciones de configuración. Para esta implementación base, tomaremos como referencia el Stage 2 (Despliegue en contenedores) y ejecutaremos nuestra arquitectura dentro de la instancia EC2.

Este enfoque aplica la estrategia de migración Rehost (Lift and Shift), trasladando directamente el entorno contenedorizado (API + base de datos) desde nuestra máquina local hacia la nube sin modificar la arquitectura de la aplicación. Para lograrlo, seguiremos estos pasos:

#### a). Prerrequisitos

- Cuenta activa en AWS
- API lista para producción con la cadena de conexión de MongoDB Atlas configurada
- Dockerfile preparado en el repositorio
- Credenciales de MongoDB Atlas obtenidas en la Fase 1

---
#### b). Acceder a AWS e iniciar sesión

Lo primero será ingresar al portal de AWS:
👉 https://aws.amazon.com/es/

No profundizaré en el proceso de registro, pero si nunca has creado una cuenta, puedes seguir este video:
📺 https://www.youtube.com/watch?v=gdezpRUOLNs

▶️ Recomendación importante:

* Registra una **tarjeta de crédito o débito** para evitar problemas de verificación.

* Activa el **MFA (autenticación multifactor)** por seguridad.

---

#### c). Buscar el servicio Amazon EC2

Dentro de la consola de AWS, utiliza la barra de búsqueda (la lupa) e ingresa:
**“EC2”**

Selecciona el servicio y luego haz clic en:
👉 **Launch instances**

---

#### d). Configurar la instancia EC2

En este paso configuraremos todos los parámetros necesarios para crear la máquina virtual donde se desplegará la API.

* **i. Name and tags** ➡️ `Name: ec2-deployment-api`

* **ii. Application and OS Images (Amazon Machine Image)** ➡️ `Ubuntu Server`

* **iii. Instance type** ➡️ `t3.micro`

* **iv. Key pair (login)** 
Como no tenemos un par de claves creado, seleccionaremos ➡️ `👉 Create new key pair` y luego completamos el formulario:

    | Key pair name  | Key pair type                 | Private key file format                    
    | -- | ------------------------ | ---------------------------------------- |
    kp-ec2-deployment-api | RSA | **.pem**
  * **✔️ Create key pair**
    >> Este archivo será necesario para conectarnos vía SSH a la instancia. Asimismo, se debe
       almacenar en nuestra maquina local para su uso posterior.
* **v. Network settings**
Para las instancias EC2, se recomienda configurar una red personalizada en lugar de utilizar los valores por defecto. En este paso utilizaré una red previamente definida. Si necesitas crear la tuya, puedes revisar este [capítulo de mi serie de IaC](https://github.com/BrayanR03/Proyecto-IAC-Replicacion-MultiRegion-S3-AWS/blob/main/projects-iac/network-iac-aws/01_introduccion.md) para desplegar los recursos mediante código; aunque cambie el método de aprovisionamiento, los componentes y su configuración subyacente son idénticos.
    | Componente  | Valor |                     
    | -- | ------------------------ | 
    **VPC** | `vpc-22335(vpc-brayan)` |
    **Subnet** | `subnet-2211(us-east-2a)- subnet-public-1` |
    **Availbility zone** | `us-east-2a` |
    **Auto-asign public IP** | `Enabled` |
    **Firewall(security groups)** | `Select existing security group` |
    **Common secutiry groups** | `public-servers-sg` |
  * Click en **Launch instance**

  >>AWS comenzará el proceso de creación. Debemos esperar hasta que el estado cambie de: *Initializing* a **3/3 comprobaciones superadas**

Una vez que esto ocurra, la instancia estará lista para recibir la API y configurar el entorno de ejecución.

---

#### e). Conexión a la instancia EC2 - Windows 11

Desde PowerShell (ejecutado como administrador) accederemos a la carpeta donde esta
almacenada la key pair `kp-ec2-deployment-api` y realizamos los comandos a continuación:

💡Para un mayor control, les recomiendo pegar uno por uno cada comando
```bash
# Sintaxis general:
icacls nombre_key_pair_server_ec2 /inheritance:r

# Ejemplo aplicado al proyecto
icacls kp-ec2-deployment-api.pem /inheritance:r
```
```bash
#Sintaxis general:
icacls nombre_key_pair_server_ec2 /remove "BUILTIN\Administradores"

# Ejemplo aplicado al proyecto
icacls kp-ec2-deployment-api.pem /remove "BUILTIN\Administradores"
```
```bash
#Sintaxis general:
icacls nombre_key_pair_server_ec2 /remove "NT AUTHORITY\SYSTEM"

# Ejemplo aplicado al proyecto
icacls kp-ec2-deployment-api.pem /remove "NT AUTHORITY\SYSTEM"
```
```bash
#Sintaxis general:
icacls nombre_key_pair_server_ec2 /grant:r "$($env:USERNAME):(R)"

# Ejemplo aplicado al proyecto
icacls kp-ec2-deployment-api.pem /grant:r "$($env:USERNAME):(R)"
```
```bash
#Sintaxis general:
ssh -i nombre_key_pair_server_ec2 ubuntu@IP_PUBLICA

# Ejemplo aplicado al proyecto
ssh -i kp-ec2-deployment-api.pem ubuntu@IP_PUBLICA

## Después nos preguntará si queremos continuar la conexión (yes/no) e ingresamos:
yes
```

----

#### f). Instalar dependencias para el entorno de despliegue

Estamos trabajando sobre Ubuntu, por lo que algunos comandos pueden variar frente a otras distribuciones.
A continuación instalaremos Docker y Docker Compose.

**i. Actualizar paquetes del sistema**

```bash
sudo apt update && sudo apt upgrade -y
```

**ii. Instalar dependencias necesarias para Docker**
```bash
sudo apt install ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
```
Agregar el repositorio oficial de Docker:
```bash
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Signed-By: /etc/apt/keyrings/docker.asc
EOF
```
Actualizar nuevamente:
```bash
sudo apt update && sudo apt upgrade -y
```
---

**iii. Instalar Docker y componentes necesarios**
```bash
sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

**iv. Comprobar estado del servicio Docker**
```bash 
sudo systemctl status docker
```

**v. Levantar Docker al iniciar la instancia**
```bash
sudo systemctl start docker
```

**vi. Verificar instalación**
```bash
docker --version
```
---

#### g) Despliegue de la API mediante contenedores

Para desplegar la API junto con su base de datos de forma contenerizada en la instancia, crearemos un directorio dedicado para almacenar la configuración de Docker Compose y las variables de entorno.

**i. Crear el directorio del proyecto y acceder a él**
```bash
mkdir api-evaluate-mi && cd api-evaluate-mi
```

**ii. Crear y configurar el archivo docker-compose.yml**

Creamos el archivo de orquestación en el servidor:
```bash
sudo nano docker-compose.yml
```
Copia el contenido del `docker-compose.yml` utilizado en el Stage 2. Como en este entorno no construiremos la imagen localmente desde un `Dockerfile`, sino que descargaremos la imagen previamente publicada en Docker Hub (*incluye .pkl*), reemplaza la directiva `build` por `image` en el servicio `api_evaluate_mi`:
```yml
services:
  api_evaluate_mi:
    # Reemplazar 'build: .' por la imagen publicada en Docker Hub(*incluye .pkl*):
    image: rcero3/image_api_evaluate_mi_pkl
```
Además, modificaremos en la directiva `ports`:
```yml
services:
  api_evaluate_mi:
    # Reemplazar 5000 inicial por 80 para poder acceder desde internet.
    ports: 
      - 80:5000
```
(Guarda los cambios presionando `Ctrl + O`, `Enter` y sal del editor con `Ctrl + X`).

Finalmente, se agrega la siguiente regla de entrada al grupo de seguridad
`publics-servers-sg` de la instancia ec2(*en mi caso*):

- Tipo: HTTP
- Protocolo: TCP  
- Puerto: 80  
- Origen: 0.0.0.0/0  

Esto permite que la API contenerizada se exponga a internet mediante el puerto 80 desde la instancia ec2.


**iii. Configurar las variables de entorno (`.env`)**

Crea el archivo `.env` necesario para inyectar las credenciales y configuraciones a los servicios de la API y la base de datos:
```bash
sudo nano .env
```
Copia y adapta el contenido del archivo de plantilla [.env.example](./.env.example) con los valores correspondientes para el entorno de producción.

(Guarda los cambios presionando `Ctrl + O`, `Enter` y sal del editor con `Ctrl + X`).

**iv. Levantar los contenedores**

Ejecuta Docker Compose en segundo plano (*detached mode*) para descargar las imágenes e iniciar los servicios:
```bash
sudo docker compose up -d
```

---
#### h) Pruebas de evaluación a la API desplegada

Para validar el funcionamiento del endpoint desplegado en la instancia EC2, realizamos las primeras peticiones HTTP utilizando **Thunder Client**.

Durante la ejecución inicial se presentó un fallo de respuesta:

![Primer error en pruebas con Thunder Client](../assets/images/stage-3-cloud-ec2/primer-error-pruebas.png)

**Causa y resolución del incidente:**
* **Diagnóstico:** El error se origina por insuficiencia de memoria RAM y cómputo en el tipo de instancia seleccionado inicialmente (`t3.micro`, 1 GB RAM) al cargar el modelo de Machine Learning (`.pkl`) en memoria junto con los contenedores de la API y PostgreSQL.
* **Solución:** Escalar verticalmente la instancia hacia un tipo **`t3.large`** (2 vCPU, 8 GB RAM):
  1. Detener (*Stop*) la instancia EC2 desde la consola de AWS.
  2. Modificar el tipo de instancia a `t3.large` y volver a iniciarla (*Start*).
  3. Esperar a que el estado pase de `Pending` a `Running` y supere los **status checks** (`2/2 checks passed`).

> **⚠️ Importante:** Al realizar las peticiones contra la IP pública de la instancia, asegúrate de utilizar el protocolo **`http://`** y no `https://`, debido que el servidor aún no cuenta con un dominio propio ni con un certificado SSL/TLS configurado.

---

## 3. Limitaciones del despliegue en Cloud (Amazon EC2 — *Lift & Shift*)

Aunque hemos logrado desplegar nuestra API y base de datos contenerizadas en una instancia EC2 con Ubuntu, esta estrategia corresponde a una migración tipo **Rehost (*Lift and Shift*)**: únicamente hemos trasladado el entorno de ejecución local hacia una máquina virtual expuesta a internet.

Si bien es funcional para entornos de desarrollo o validación temprana, esta arquitectura presenta limitaciones críticas para entornos productivos:

* **Punto único de fallo (SPOF) y baja disponibilidad:** La API y la base de datos PostgreSQL conviven dentro de una única instancia EC2 en una sola Zona de Disponibilidad (AZ). Si el servidor o los contenedores fallan, todo el sistema queda inoperativo sin recuperación automática.
* **Escalabilidad rígida y manual:** El rendimiento depende estrictamente del tamaño fijo de la instancia (`t3.large`). Ante picos repentinos de tráfico (miles de peticiones simultáneas), la instancia puede saturarse y caer, obligando a detener el servicio para redimensionarla manualmente en lugar de escalar horizontalmente de forma elástica.
* **Acoplamiento del modelo ML (`.pkl`) en la imagen Docker:** El artefacto del modelo (`RandomForestClassifier`) sigue empaquetado dentro de la imagen del contenedor. Actualizar o reentrenar el modelo obliga a reconstruir toda la imagen en Docker Hub y redesplegar el contenedor de la API, en lugar de desacoplarlo hacia un almacenamiento de objetos como **Amazon S3**.
* **Base de datos sin gestión administrada:** Ejecutar PostgreSQL dentro de un contenedor en EC2 traslada toda la responsabilidad operativa al desarrollador (respaldos automáticos, parches de seguridad, replicación y durabilidad de volúmenes EBS), careciendo de las ventajas de un servicio gestionado como **Amazon RDS**.
* **Falta de cifrado en tránsito (HTTPS) y gestión de secretos:** El tráfico viaja sin cifrar por HTTP directo hacia la IP pública y las credenciales residen en un archivo `.env` plano dentro del servidor, en lugar de utilizar **AWS Certificate Manager (ACM)** junto a un balanceador de carga y **AWS Secrets Manager** o **Parameter Store**.

---

## 7. Autor

**Brayan Neciosup Bolaños**  
*Data & Cloud Engineer*
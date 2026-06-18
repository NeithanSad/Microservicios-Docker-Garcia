# Taller - Microservicios con Docker y Serverless

Proyecto de taller que demuestra dos enfoques de arquitectura: un microservicio contenerizado con Docker y RabbitMQ, y una funcion serverless ejecutada localmente con Serverless Framework.

## Estructura del proyecto

```
taller/
  microservicio/
    docker-compose.yml       Orquestacion de servicios
    app/
      Dockerfile             Imagen de la API REST
      main.py                Logica de la API con FastAPI
      requirements.txt       Dependencias Python
  serverless/
    local/
      handler.js             Funcion Lambda local
      serverless.yml         Configuracion del framework
      package.json           Dependencias Node.js
```

## Parte 1 - Microservicio con Docker y RabbitMQ

### Descripcion

API REST construida con FastAPI que publica y consume mensajes en una cola de RabbitMQ. Ambos servicios se levantan juntos mediante Docker Compose.

### Requisitos

- Docker Desktop instalado y en ejecucion

### Ejecucion

Desde la carpeta `microservicio/`:

```bash
docker compose up --build
```

La API queda disponible en `http://localhost:8000`.

### Uso

Enviar un mensaje a la cola:

```
GET http://localhost:8000/messageQueue?msj=NombreApellido
```

Respuesta esperada:

```json
{ "message": "Hola NombreApellido desde gestor de colas" }
```

---

## Parte 2 - Funcion Serverless local

### Descripcion

Funcion HTTP simulada con Serverless Framework Offline que responde en `http://localhost:3000/hello`.

### Requisitos

- Node.js 18 o superior

### Instalacion

Desde la carpeta `serverless/local/`:

```bash
npm install
```

### Ejecucion

```bash
npx serverless offline start
```

### Uso

```
GET http://localhost:3000/hello?name=NombreApellido
```

Respuesta esperada:

```json
{ "message": "Hola NombreApellido desde gestor de colas" }
```

---

## Autor

Garcia - Taller Diseno y Arquitectura de Software

from fastapi import FastAPI
import pika
import os

app = FastAPI()

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
QUEUE_NAME    = "mensajes"


def publicar_mensaje(texto: str):
    """Publica un mensaje en RabbitMQ."""
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=True)
    channel.basic_publish(
        exchange="",
        routing_key=QUEUE_NAME,
        body=texto.encode(),
        properties=pika.BasicProperties(delivery_mode=2),
    )
    connection.close()


def leer_mensaje() -> str | None:
    """Lee (y reconoce) el primer mensaje disponible en la cola."""
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=True)

    method_frame, _, body = channel.basic_get(queue=QUEUE_NAME, auto_ack=True)
    connection.close()

    if method_frame:
        return body.decode()
    return None


@app.get("/messageQueue")
def message_queue(msj: str):
    """
    1. Publica 'msj' en RabbitMQ.
    2. Lo lee de inmediato para simular un consumidor.
    3. Devuelve la respuesta requerida.
    """
    publicar_mensaje(msj)
    contenido = leer_mensaje() or msj          
    return {"message": f"Hola {contenido} desde gestor de colas"}

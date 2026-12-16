import pika, json

URL = "amqps://gmkxsmaw:1oDHIJeU2oOptNqyLxIlJsb35NgXKvAY@gerbil.rmq.cloudamqp.com/gmkxsmaw"

ch = pika.BlockingConnection(pika.URLParameters(URL)).channel()
ch.exchange_declare(exchange="dang-ky", exchange_type="fanout")

q = ch.queue_declare(queue="chung", durable=True, auto_delete=True).method.queue
ch.queue_bind(queue=q, exchange="dang-ky")

def khi_co_tin(ch, method, props, body):
    tin = json.loads(body)
    print("Đã gửi email cho SV", tin["ma_sv"])

ch.basic_consume(queue=q, on_message_callback=khi_co_tin, auto_ack=True)
print("Email đang chờ tin...")
ch.start_consuming()

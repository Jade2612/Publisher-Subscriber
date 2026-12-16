import pika, json, sys
from config import URL


def ket_noi():
    ch = pika.BlockingConnection(pika.URLParameters(URL)).channel()
    ch.exchange_declare(exchange="dang-ky", exchange_type="fanout")
    return ch


def chay(ten, xu_ly):
    ch = ket_noi()
    loi3 = "loi3" in sys.argv
    if "chung" in sys.argv:
        q = ch.queue_declare(queue="chung", durable=True).method.queue
    elif loi3:
        q = ch.queue_declare(queue="", exclusive=True).method.queue
    else:
        q = ch.queue_declare(queue=ten, durable=True).method.queue
    ch.queue_bind(queue=q, exchange="dang-ky")

    def cb(ch, method, props, body):
        xu_ly(json.loads(body))
        if not loi3:
            ch.basic_ack(delivery_tag=method.delivery_tag)

    ch.basic_consume(queue=q, on_message_callback=cb, auto_ack=loi3)
    print(ten, "đang chờ tin...")
    ch.start_consuming()
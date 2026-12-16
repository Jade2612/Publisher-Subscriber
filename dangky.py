import pika, json, uuid, sys
from common import ket_noi

ch = ket_noi()
id_tin = sys.argv[1] if len(sys.argv) > 1 else str(uuid.uuid4())
tin = {"id": id_tin, "ma_sv": "Nam", "ma_mon": "Toan", "tin_chi": 3}

ch.basic_publish(
    exchange="dang-ky",
    routing_key="",
    body=json.dumps(tin),
    properties=pika.BasicProperties(delivery_mode=2),
)
print("Đã gửi:", tin)

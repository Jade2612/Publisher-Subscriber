# Publisher-Subscriber

## Câu 1

Cả 3 đều nhận được. Sau khi bật email, học phí, thời khóa biểu rồi chạy Đăng ký một lần thì cả 3 terminal đều hiện kết quả. Vì mỗi chương trình có queue riêng nối vào exchange fanout `dang-ky`, nên RabbitMQ copy tin ra cho từng cái.

![Câu 1 - ảnh 1](images/cau1%20(1).png)
![Câu 1 - ảnh 2](images/cau1%20(2).png)
![Câu 1 - ảnh 3](images/cau1%20(3).png)
![Câu 1 - ảnh 4](images/cau1%20(4).png)

## Câu 2

Chỉ có 1 cái nhận được, 2 cái kia không hiện gì. Vì cả 3 đọc chung 1 queue, mà tin chỉ có 1 bản nên chỉ email nhận. Muốn cả 3 cùng nhận thì phải tách mỗi cái 1 queue.

![Câu 2 - ảnh 1](images/cau2%20(1).png)
![Câu 2 - ảnh 2](images/cau2%20(2).png)
![Câu 2 - ảnh 3](images/cau2%20(3).png)

## Câu 3

Lúc đầu không nhận được tin nào. Vì để queue tạm nên tắt Học phí là queue bị xóa, tin gửi lúc đó không có chỗ giữ. Sau khi sửa bằng queue tên cố định, durable, tin persistent, xử lý xong mới ack thì nhận đủ 5 tin.

![Câu 3 - ảnh 1](images/cau3.png)
![Câu 3 - ảnh 2](images/cau3%20(2).png)

## Câu 4

Không cần sửa vì đăng ký chỉ gửi vào exchange, không biết ai nhận. Thống kê tự tạo queue riêng rồi nối vào exchange là nhận được.

![Câu 4 - ảnh 1](images/cau4%20(1).png)
![Câu 4 - ảnh 2](images/cau4%20(2).png)

## Câu 5

Có. Có thể sửa bằng cách lưu id các tin đã xử lý vào file, gặp id đã có thì bỏ qua.
![Câu 5 - ảnh 2](images/cau5%20(2).png)
![Câu 5 - ảnh 1](images/cau5%20(1).png)


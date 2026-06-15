import os


def safe_create_dir(path):
    os.makedirs(path, exist_ok=True)


# lỗi os.mkdir("media_vault") lần chạy thứ 2 sẽ FileExistsError vì thư mục đã tồn tại vậy nên em sẽ sửa 
# Nếu thư mục đã tồn tại sẽ  bỏ qua Nếu chưa tồn tại tự tạo

import math
def calculate_disk_blocks(size_bytes, block_size=4096):
    return math.ceil(size_bytes / block_size)
# lỗi blocks = int(f["size_bytes"] / 4096) + 1 em sửa bằng return math.ceil(size_bytes / block_size)
# em ví dụ sẽ dễ hiểu
# 8192 bytes
# 8192 / 4096 = 2
# int(2) + 1 = 3
# thực tế chỉ cần 2 block dẫm đến kết quả sai
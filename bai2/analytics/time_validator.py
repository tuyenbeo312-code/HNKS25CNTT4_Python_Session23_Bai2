from datetime import datetime


def parse_and_inspect_date(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        return None


# lỗi from datetime import sẽ Import toàn bộ namespace dễ gây xung đột tên biến sủa sẽ import hàm cần dùng
# lỗi 2026-06-31 tháng 6 chỉ có 30 ngày datetime.strptime() sẽ ValueError vì thế em sửa thành dùng try exept

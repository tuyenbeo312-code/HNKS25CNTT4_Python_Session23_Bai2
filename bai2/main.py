from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

raw_files = [
    {
        "filename": "pod_ep1.mp3",
        "size_bytes": 4500,
        "duration_sec": 180,
        "upload_at": "2026-06-10",
    },
    {
        "filename": "movie_trailer.mp4",
        "size_bytes": 105000,
        "duration_sec": 145,
        "upload_at": "2026-06-31",
    },
    {
        "filename": "clip_short.mp4",
        "size_bytes": 8200,
        "duration_sec": 15,
        "upload_at": "2026-05-15",
    },
]

success_count = 0

print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
safe_create_dir("media_vault")
print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
print("-" * 75)
for media_file in raw_files:
    upload_date = parse_and_inspect_date(media_file["upload_at"])
    print(f"[TỆP TIN: {media_file['filename']}]")
    if upload_date is None:
        print(
            f" + Trạng thái phân loại:  THẤT BẠI "
            f"(Lỗi: Định dạng ngày upload "
            f"'{media_file['upload_at']}' không tồn tại)"
        )
        continue
    blocks = calculate_disk_blocks(media_file["size_bytes"])
    if media_file["filename"].endswith(".mp4"):
        folder_name = "video"
    else:
        folder_name = "audio"
    safe_create_dir(f"media_vault/{upload_date.year}/{folder_name}")
    print(f" + Dung lượng thực tế: " f"{media_file['size_bytes']:,} Bytes")
    print(f" + Số khối phân vùng (4KB Block): " f"{blocks} Blocks")
    print(
        f" + Trạng thái phân loại: "
        f" HỢP LỆ "
        f"(Lưu trữ vào thư mục '{folder_name}')"
    )
    success_count += 1
print("=" * 56)
print(
    f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý "
    f"{success_count}/{len(raw_files)} "
    f"tệp tin thành công. Hệ thống ổn định."
)
# ? câu 1 Phân tích tác hại của việc sử dụng from datetime import *. Nếu trong mã nguồn có một biến global tên là time = 120,
#  điều gì sẽ xảy ra nếu ta thực hiện câu lệnh import trên?
# => Nó sẽ bị đè, dẫn đến lỗi logic hoặc làm hỏng giá trị biến time 
# ? câu 2
# thư viện os cung cấp hàm tối ưu hơn os.mkdir() là os.makedirs(), nó có thể tạo các thư mục lồng nhau
# mà không lo văng lỗi nếu thư mục cha đã tồn tại?
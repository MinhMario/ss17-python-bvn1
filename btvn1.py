raw_logs = []
processed_logs = []


def menu():
    print("""============= SECURITY LOG ANALYZER =============
1. Nhập và làm sạch dữ liệu Log thô
2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)
3. Mã hóa địa chỉ IP (Masking)
4. Đóng hệ thống
==================================================""")


def load_logs():
    global raw_logs
    print("--- NẠP DỮ LIỆU LOG ---")
    raw_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")

    # Loại bỏ ký tự rác !@#$
    table = str.maketrans("", "", "!@#$")
    cleaned = raw_input.translate(table)

    # Tách theo dấu ; và strip khoảng trắng từng dòng
    raw_logs = [log.strip() for log in cleaned.split(";") if log.strip() != ""]

    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")


def filter_logs():
    global processed_logs
    print("--- LỌC CẢNH BÁO ---")

    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return

    # List Comprehension lọc ERROR hoặc CRITICAL
    processed_logs = [log for log in raw_logs if "error" in log.lower() or "critical" in log.lower()]

    if not processed_logs:
        print("Không tìm thấy cảnh báo nguy hiểm nào.")
        return

    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
    for log in processed_logs:
        print(f"- {log}")


def mask_ip(log):
    words = log.split()
    masked = []
    for word in words:
        parts = word.split(".")
        if len(parts) == 4 and all(p.isdigit() for p in parts):
            word = ".".join(parts[:2]) + ".*.*"
        masked.append(word)
    return " ".join(masked)


def mask_logs():
    print("--- MÃ HÓA IP ---")

    if not processed_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return

    masked_list = [mask_ip(log) for log in processed_logs]

    print("Báo cáo log an toàn:")
    for i, log in enumerate(masked_list, 1):
        print(f"{i}. {log}")


    while True:
        menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")
            continue

        match int(choice):
            case 1: load_logs()
            case 2: filter_logs()
            case 3: mask_logs()
            case 4:
                print("Đã đóng hệ thống. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")



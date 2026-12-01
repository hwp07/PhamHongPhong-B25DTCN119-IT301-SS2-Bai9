"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    """Trả về giờ (số nguyên 0..23) của chuỗi thời điểm dạng "HH:MM", hoặc None nếu chuỗi không hợp lệ (xem đề, mục 2.1)."""
    if not isinstance(text, str):
        return None
    cleaned = text.strip()
    if len(cleaned) != 5 or cleaned[2] != ":":
        return None
    hour_part = cleaned[:2]
    minute_part = cleaned[3:]
    if not (hour_part.isascii() and hour_part.isdigit() and minute_part.isascii() and minute_part.isdigit()):
        return None
    hour = int(hour_part)
    minute = int(minute_part)
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour
    return None


def count_by_hour(times):
    """Trả về (list 24 số đếm đơn theo giờ, số dòng không hợp lệ) (xem đề, mục 2.2)."""
    # Chỉ dùng đúng 24 ô đếm cố định -> bộ nhớ phụ O(1), duyệt 1 lần -> thời gian O(n)
    counts = [0] * 24
    invalid = 0
    for item in times:
        hour = parse_hour(item)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm (xem đề, mục 2.3)."""
    counts, invalid = count_by_hour(times)
    best_hour = -1
    best_count = 0
    # Duyệt cố định 24 giờ từ 0 đến 23; dùng > để giữ khung giờ sớm hơn khi bằng nhau
    for hour in range(24):
        if counts[hour] > best_count:
            best_count = counts[hour]
            best_hour = hour
    if best_count == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    return f"Giờ cao điểm: {best_hour:02d}:00 - {best_hour:02d}:59 ({best_count} đơn). Bỏ qua {invalid} dòng lỗi."


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))

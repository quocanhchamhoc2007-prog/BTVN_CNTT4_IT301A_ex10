
"""Bảng thi đua tài xế FUTA: xếp nhiều tiêu chí bằng sorted, key và tính ổn định."""

RULES = ("thi đua", "danh bạ")


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def valid_drivers(drivers):
    """Trả (list tài xế hợp lệ, list thông báo bỏ qua); điểm phải từ 0 đến 5, số chuyến không âm."""
    valid = []
    skipped = []

    for code, name, trips, score in drivers:
        # Kiểm tra điểm trước
        if score < 0 or score > 5:
            skipped.append(f"Bỏ qua {code}: điểm {score}")

        # Chỉ kiểm tra số chuyến nếu điểm hợp lệ
        elif trips < 0:
            skipped.append(f"Bỏ qua {code}: số chuyến {trips}")

        else:
            valid.append((code, name, trips, score))

    return valid, skipped


def rank_drivers(drivers, rule):
    """List mã tài xế theo quy tắc; quy tắc sai trả thông báo lỗi."""
    rule = normalize(rule)

    if rule not in RULES:
        return f"Quy tắc không hợp lệ: {rule}"

    if rule == "thi đua":
        # Điểm giảm dần, số chuyến giảm dần, mã tăng dần
        ranked = sorted(
            drivers,
            key=lambda d: (-d[3], -d[2], d[0])
        )

    else:
        # Lượt 1: mã tài xế tăng dần
        ranked = sorted(drivers, key=lambda d: d[0])

        # Lượt 2: tên tài xế giảm dần
        # sorted ổn định nên mã vẫn tăng dần khi trùng tên
        ranked = sorted(
            ranked,
            key=lambda d: d[1],
            reverse=True
        )

    return [d[0] for d in ranked]


def board(drivers, rule, k):
    """Tạo bảng xếp hạng k tài xế và các thông báo bỏ qua."""
    rule = normalize(rule)

    if rule not in RULES:
        return [f"Quy tắc không hợp lệ: {rule}"]

    valid, skipped = valid_drivers(drivers)

    if rule == "thi đua":
        ranked = sorted(
            valid,
            key=lambda d: (-d[3], -d[2], d[0])
        )

    else:
        ranked = sorted(valid, key=lambda d: d[0])
        ranked = sorted(
            ranked,
            key=lambda d: d[1],
            reverse=True
        )

    # Lấy tối đa k tài xế
    top_drivers = ranked[:max(0, k)]

    result = []

    for i, (code, name, trips, score) in enumerate(top_drivers, start=1):
        result.append(
            f"{i}. {code} {name} {score} điểm, {trips} chuyến"
        )

    # Thêm thông báo bản ghi không hợp lệ ở cuối
    result.extend(skipped)

    return result


if __name__ == "__main__":
    drivers = [
        ("TX204", "Minh", 52, 4.8),
        ("TX117", "Khang", 61, 4.9),
        ("TX309", "Long", 48, 4.8),
        ("TX150", "Minh", 52, 4.8),
        ("TX221", "Tâm", 40, 4.6),
        ("TX098", "Hưng", 61, 4.9),
        ("TX999", "Phúc", 30, 5.5)
    ]

    print("\n".join(board(drivers, "Thi đua", 4)))
    print("Danh bạ:", rank_drivers(valid_drivers(drivers)[0], " danh bạ "))
    print(board(drivers, "doanh thu", 3))
    print(len(board(drivers, "thi đua", 0)),
          len(board(drivers, "thi đua", 99)))

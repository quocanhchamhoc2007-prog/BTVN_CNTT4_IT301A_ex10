# Phân tích và thiết kế: bảng thi đua tài xế

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `valid_drivers` | `drivers`: list tuple | Danh sách tài xế hợp lệ và danh sách thông báo bỏ qua | Điểm ngoài 0–5 hoặc số chuyến âm: thông báo bỏ qua |
| `rank_drivers` | `drivers`: list, `rule`: str | Danh sách mã tài xế đã sắp xếp | Quy tắc sai: thông báo lỗi |
| `board` | `drivers`: list, `rule`: str, `k`: int | Danh sách tối đa k dòng xếp hạng | Quy tắc sai: thông báo lỗi; k ≤ 0: không có dòng xếp hạng |

## 2. Khóa cho quy tắc thi đua

Sắp xếp theo:
1. Điểm giảm dần.
2. Số chuyến giảm dần.
3. Mã tài xế tăng dần.

```python
key=lambda d: (-d[3], -d[2], d[0])
```

## 3. Danh bạ bằng hai lượt

Sắp xếp tên giảm dần, nếu trùng tên thì mã tăng dần.

| Lượt | Khóa | Thứ tự sau lượt |
|---|---|---|
| 1 | Mã tài xế tăng dần | TX098, TX117, TX150, TX204, TX221, TX309 |
| 2 | Tên giảm dần | TX221, TX150, TX204, TX309, TX117, TX098 |

## 4. Giải thuật board

1. Kiểm tra quy tắc sắp xếp.
2. Nếu quy tắc sai, trả về thông báo lỗi.
3. Lọc các tài xế hợp lệ.
4. Sắp xếp danh sách tài xế.
5. Lấy tối đa `k` tài xế.
6. Tạo danh sách kết quả.
7. Thêm thông báo các tài xế bị bỏ qua.
8. Trả về kết quả.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `rank_drivers(DRIVERS, "thi đua")` | TX098, TX117, TX150, TX204, TX309, TX221 | Đúng |
| `rank_drivers(DRIVERS, "danh bạ")` | TX221, TX150, TX204, TX309, TX117, TX098 | Đúng |
| `board(DRIVERS, " THI ĐUA ", 2)` | Hai tài xế đầu tiên | Đúng |
| `board(DRIVERS, "doanh thu", 3)` | Thông báo quy tắc không hợp lệ | Đúng |
| `board(DRIVERS, "thi đua", 0)` | Danh sách rỗng | Đúng |
| 5.000 tài xế | Sắp xếp đúng, dưới 1 giây | Đúng |

Kết quả kiểm thử: **6/6 test PASSED**.

## 6. Độ phức tạp

Gọi `n` là số lượng tài xế.

| Hàm | Độ phức tạp thời gian |
|---|---|
| `valid_drivers` | O(n) |
| `rank_drivers` | O(n log n) |
| `board` | O(n log n) |


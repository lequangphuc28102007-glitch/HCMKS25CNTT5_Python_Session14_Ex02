
# Biến toàn cục
total_points = 100

def add_reward_points(points_earned):
    global total_points
    total_points = total_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")

add_reward_points(50)

print("Tổng điểm hiện tại của khách hàng:", total_points)


# Câu 1:
# total_points là biến toàn cục (Global)
# Vì được khai báo bên ngoài mọi hàm.

# Câu 2:
# Python thấy có phép gán:
# total_points = total_points + points_earned
# nên tự coi total_points trong hàm là biến cục bộ (Local).
# Biến local này chưa có giá trị nhưng đã bị đọc ở vế phải,
# nên phát sinh UnboundLocalError.

# Câu 3:
# Không bị lỗi.
# Chỉ đọc (print) biến global thì Python sử dụng được.

# Ví dụ:
# def test():
#     print(total_points)

# Câu 4:
# Dùng từ khóa global

# global total_points
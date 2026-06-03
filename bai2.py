# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng
def add_reward_points(points_earned):
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
    global total_points
    total_points = total_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")

# Khách mua hàng được thưởng 50 điểm
add_reward_points(50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)


# 1. Biến total_points ở dòng 2 là Global hay Local?
# Đây là biến toàn cục (Global) vì nó được khai báo bên ngoài mọi hàm.

# Biến toàn cục có phạm vi sử dụng trong toàn bộ file, nhưng nếu bên trong hàm có gán lại thì Python sẽ coi đó là biến cục bộ mới.

# 2. Giải thích thông báo lỗi UnboundLocalError: local variable 'total_points' referenced before assignment
# Python thấy bạn có dòng total_points = total_points + points_earned trong hàm.

# Khi có phép gán, Python mặc định coi total_points trong hàm là biến cục bộ.

# Nhưng bạn lại dùng nó ở vế phải trước khi gán → biến cục bộ chưa được khởi tạo → báo lỗi UnboundLocalError.

# Dù bên ngoài đã có biến toàn cục cùng tên, Python không tự động dùng nó khi trong hàm có phép gán.

# 3. Nếu chỉ đọc (print) biến total_points bên trong hàm thì có lỗi không?
# Nếu bạn chỉ viết:
# def demo():
#     print(total_points)
# → Không lỗi, vì Python sẽ tìm biến total_points ở phạm vi toàn cục.

# Lỗi chỉ xảy ra khi bạn gán lại giá trị cho biến cùng tên bên trong hàm.

# 4. Cách sửa 1: Từ khóa nào để dùng biến toàn cục bên trong hàm?
# Từ khóa: global.

# Ví dụ:
# def add_reward_points(points_earned):
#     global total_points
#     total_points = total_points + points_earned
#     print("Đã cộng thêm", points_earned, "điểm.")
# Lúc này Python hiểu rằng bạn muốn dùng và thay đổi biến toàn cục total_points bên ngoài.

# 5. Cách sửa 2 (Clean code hơn – Ưu tiên)
# Một hàm tốt (pure function) không nên phụ thuộc vào biến toàn cục.

# Thay vào đó, hàm nhận tham số đầu vào (tổng điểm cũ, điểm mới) và dùng return để trả về kết quả.

# Ví dụ:
# def add_reward_points(current_points, points_earned):
#     new_total = current_points + points_earned
#     print("Đã cộng thêm", points_earned, "điểm.")
#     return new_total

# total_points = add_reward_points(total_points, 50)
# print("Tổng điểm hiện tại của khách hàng:", total_points)
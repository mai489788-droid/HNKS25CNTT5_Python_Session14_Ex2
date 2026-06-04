# # Biến toàn cục lưu tổng điểm hiện tại của khách hàng
# total_points = 100

# # Hàm cộng điểm thưởng
# def add_reward_points(points_earned):
#     # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
#     total_points = total_points + points_earned
#     print("Đã cộng thêm", points_earned, "điểm.")

# # Khách mua hàng được thưởng 50 điểm
# add_reward_points(50)

# # In ra kết quả
# print("Tổng điểm hiện tại của khách hàng:", total_points)

# biến total_points là biến cục bộ, vì được định nghĩa bên trong hàm add_reward_points
# thông báo lỗi : : UnboundLocalError: local variable 'total_points' referenced before assignment.
# vì total_points được gán giá trị mới trong hàm add_reward_points, Python coi nó là một biến cục bộ và không 
# thể truy cập biến toàn cục cùng tên bên ngoài hàm
# nếu chỉ muốn đọc biến total_points trong hàm thay vì gán thì 
# chương trình sẽ chạy mà không báo lỗi, nhưng giá trị của total_points sẽ không thay đổi sau khi gọi hàm add_reward_points
# cách 1 : sử dụng từ khóa global để khai báo biến total_points là biến toàn cục
# def add_reward_points(points_earned):
#     global total_points
#     total_points = total_points + points_earned   
#     print("Đã cộng thêm", points_earned, "điểm.")
# cách 2: sửa hàm add_reward_points để nhận tổng điểm cũ và điểm mới, sau đó trả về tổng điểm đã cộng
# def add_reward_points(current_points, points_earned):
#     new_total = current_points + points_earned
#     print("Đã cộng thêm", points_earned, "điểm.")
#     return new_total

# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng
def add_reward_points(current_points, points_earned):
    new_total = current_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    return new_total

# Khách mua hàng được thưởng 50 điểm
total_points = add_reward_points(total_points, 50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)
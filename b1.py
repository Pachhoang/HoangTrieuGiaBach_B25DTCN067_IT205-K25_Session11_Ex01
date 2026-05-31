product_info = ("SP001", "Áo polo nam", "Size L", 299000)
product_code = product_info[0]
product_name = product_info[1]
product_length = len(product_info)

product_info = (
    product_info[0],
    product_info[1],
    product_info[2],
    279000
)
print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)

# 1. Tuple product_info có 4 phần tử.
# 2. "SP001" nằm ở index 0 nhưng code cũ lấy index 1 nên bị sai.
# 3. "Áo polo nam" nằm ở index 1 nhưng code cũ lấy index 2 nên bị sai.
# 4. Tuple không có hàm length(), cần dùng len() để đếm phần tử.
# 5. Tuple là kiểu dữ liệu immutable nên không thể sửa trực tiếp:
#    product_info[3] = 279000
# 6. Muốn cập nhật giá bán phải tạo một tuple mới chứa dữ liệu đã chỉnh sửa.
#
# Kết quả cần đạt:
# - Mã sản phẩm: SP001
# - Tên sản phẩm: Áo polo nam
# - Số lượng thông tin sản phẩm: 4
# - Giá bán mới: 279000
# 1. Phân tích lỗi
#   - transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu do: 
#     Trong Python, chuỗi (str) là một kiểu dữ liệu bất biến (immutable). Các phương thức xử lý chuỗi
#     như .strip(), .title(), .upper() không bao giờ sửa đổi trực tiếp trên vùng nhớ của chuỗi gốc mà
#     luôn trả về một chuỗi mới.
#   - Khi dùng .split("-"), Python sẽ tìm dấu gạch ngang để tách. Trong chuỗi mẫu, dấu - chỉ xuất hiện
#     ở mã khóa học (PYTHON-01). Việc này làm hỏng cấu trúc dữ liệu, không thể bóc tách được các thành 
#     phần khác như Tên, Số tiền hay Trạng thái
#   - Chuỗi dữ liệu thô được phân tách bằng ký tự gạch đứng |
#   - Khi tách bằng -, chuỗi sẽ bị chia thành 2 phần:
#       + parts[0]: "  nguyEN vAn a | PYTHON"
#       + parts[1]: "01 | 15000000 | paid  "
#   - Cần gọi .strip() cho từng phần tử con để làm sạch tuyệt đối khoảng trắng trước khi xử lý định dạng.
#   - Kỹ thuật định dạng số kèm dấu phẩy phân cách hàng nghìn trong f-string (cú pháp :,) chỉ hoạt động
#     với các kiểu dữ liệu số (int hoặc float) nên cần chuyển amount từ chuỗi sang số

# 2. Code hoàn chỉnh 
transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction_clean = transaction.strip()
parts = transaction_clean.split('|')

student_name = parts[0].strip().title()  
course_id = parts[1].strip()             
amount = int(parts[2].strip())            
status = parts[3].strip().upper()         

print(f"Học viên: {student_name}")
print(f"Khóa học: {course_id}")
print(f"Số tiền:  {amount:,} VND")
print(f"Trạng thái: {status}")
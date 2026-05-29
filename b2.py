# Lỗi:
#    - Truy cập dictionary bằng chỉ số index [0] thay vì dùng key gây lỗi KeyError.
#    - Gọi sai tên các key: dùng "name" (sai tên), "employee_status" (gõ thừa chữ) và "team" (sai từ ngữ).
#    - Sử dụng phương thức .append() vốn chỉ dành riêng cho list, ko hỗ trợ dictionary.
# Sửa:
#    - Sử dụng đúng các key trong cấu trúc: "employee_id", "full_name", "status" và "department".
#    - Thực hiện thêm cặp dữ liệu mới bằng cú pháp gán trực tiếp: employee["base_salary"] = 15000000.
#    - Sử dụng từ khóa del kết hợp đúng key "department" để xóa bỏ thông tin phòng ban.

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)
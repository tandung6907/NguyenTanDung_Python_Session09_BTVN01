""" 
    PHÂN TÍCH LỖI
    + khi chạy dùng lệnh này 
        delivery_orders.insert(0, "GE000")
    thì danh sách sẽ thêm vào chỉ số đàu tiên tức là 0 
    với giá trị là GE001
    + Vì dòng này:
        delivery_orders[1] = "GE002-UPDATED"
        sẽ sửa vào vị trí danh sách của mảng đàu tiền
        => Tức là cập nhập lại giá trị thứ 2 trong danh sách
    + Sau khi chèn GE001 vào đầu danh sách thì GE002 ở vị 
    trí thứ index 2 
    + Dòng này 
        delivery_orders.remove(3)
    Gây ra lỗi là bị lệnh remove sẽ xóa pahanf tử theo giá trị của phần tử mà ta muốn xóa
    + Vậy muốn xóa đơn hàng GE003-CANCEL
    thì ta sẽ sử dụng lệnh remove("GE003-CANCEL")
    + Phương thúc pop() Sẽ xóa đi phần tử cuối cùng của mảng nếu không đưa giá trị thma số vào
    + Lỗi khi in biến Tranferred_Order là do biến chưa được khai báo nên khi in biến ra
    thì sẽ báo lỗi rằng là biến chưa từng tồn tại
    = > Muốn lưu lại đơn hàng vừa lấy ra bằng pop thì ta sẽ gắn lại tranferred_order đó 
    với giá trị vừa mới xóa bằng phương thức pop()
   SỬA LẠI CODe 
"""

delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[1] = "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")
transferred_order = delivery_orders.pop()
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)
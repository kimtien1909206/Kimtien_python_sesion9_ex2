""""
    Sau khi chạy dòng lệnh dưới đây, danh sách express_orders thay đổi thành :
            + ['GE100-FAST', 'GE101', 'GE102-WRONG', 'GE103-CANCEL', 'GE104']
    Vì sao dòng sau sửa nhầm đơn hàng "GE101" thay vì sửa "GE102-WRONG"?
            + Sau khi chèn "GE100-FAST" vào đầu danh sách:
                Index 0 -> GE100-FAST
                Index 1 -> GE101
                Index 2 -> GE102-WRONG
                Nên dòng code trên đang sửa phần tử ở index 1 là "GE101".
    Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index nào?
            + index = 2
   Muốn lấy đơn hàng đầu tiên trong danh sách ra để giao, cần viết lệnh như thế nào?
            + express_orders[1] = "GE102-UPDATED" thành express_orders[2] = "GE102-UPDATED"

"""
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
express_orders.append("GE104")
express_orders.insert(0, "GE100-FAST")
express_orders[2] = "GE102-UPDATED"
express_orders.remove("GE103-CANCEL")
current_order = express_orders.pop(0)
print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)
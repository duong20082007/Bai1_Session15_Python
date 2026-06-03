inventory_stock = 100
total_revenue = 0

def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def calculate_final_price(quantity, price):
    subtotal = quantity * price
    
    if subtotal >= 1000:
        discount = subtotal * 0.10
    else:
        discount = 0.0
        
    price_after_discount = subtotal - discount
    vat = price_after_discount * 0.08
    final_total = price_after_discount + vat
    
    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price:.1f}")
    print(f"Tạm tính: ${subtotal:.1f}")
    print(f"Giảm giá (10%): ${discount:.1f}")
    print(f"Thuế VAT (8%): ${vat:.1f}")
    print(f"Tổng thanh toán: ${final_total:.1f}")
    
    return final_total

def process_sale(quantity, price):
    global inventory_stock
    global total_revenue
    
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return
        
    final_total = calculate_final_price(quantity, price)
    
    inventory_stock -= quantity
    total_revenue += final_total
    print("Đã bán thành công!")

def print_report():
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")


def main():
    while True:
        print("========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        match choice:
            case '1':
                print("--- NHẬP HÀNG ---")
                amount_input = input("Nhập số lượng sản phẩm muốn thêm: ").strip()
                
                if amount_input and amount_input.isdigit():
                    amount = int(amount_input)
                    if amount <= 0:
                        print("Dữ liệu nhập vào phải lớn hơn 0.")
                    else:
                        add_stock(amount)
                else:
                    print("Lỗi: Dữ liệu nhập vào phải là số nguyên hợp lệ.")
                    
            case '2':
                print("--- BÁN HÀNG ---")
                quantity_input = input("Nhập số lượng mua: ").strip()
                price_input = input("Nhập đơn giá ($): ").strip()
                
                if quantity_input.isdigit() and price_input.replace(".", "", 1).isdigit():
                    quantity = int(quantity_input)
                    price = float(price_input)
                    
                    if quantity <= 0 or price <= 0:
                        print("Dữ liệu nhập vào phải lớn hơn 0.")
                    else:
                        process_sale(quantity, price)
                else:
                    print("Lỗi: Vui lòng nhập số hợp lệ (không chứa chữ cái).")
                    
            case '3':
                print_report()
                
            case '4':
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
                
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 4.")

main()
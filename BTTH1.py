inventory_stock = 100
total_revenue = 0.0


def add_stock(amount: float) -> bool:
    global inventory_stock
    
    if amount <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return False
    
    inventory_stock += amount
    print(f"Da nhap thanh cong {amount} san pham.")
    print(f"Ton kho hien tai: {inventory_stock}")
    return True


def calculate_final_price(quantity: float, price: float) -> float:
    subtotal = quantity * price
    
    # Giảm giá 10% nếu tổng >= 1000
    discount = 0.0
    if subtotal >= 1000:
        discount = subtotal * 0.10
    
    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat
    
    return final_total


def process_sale(quantity: float, price: float) -> bool:
    global inventory_stock, total_revenue
    
    if quantity <= 0 or price <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return False
    
    if quantity > inventory_stock:
        print(f"Loi: Khong du hang trong kho. Ton kho hien tai chi con {inventory_stock}.")
        return False
    
    final_total = calculate_final_price(quantity, price)
    
    inventory_stock -= quantity
    total_revenue += final_total
    
    subtotal = quantity * price
    discount = subtotal * 0.10 if subtotal >= 1000 else 0.0
    after_discount = subtotal - discount
    vat = after_discount * 0.08
    
    print("\n-> Hoa don chi tiet:")
    print(f"So luong: {quantity} | Don gia: ${price:.1f}")
    print(f"Tam tinh: ${subtotal:.1f}")
    if discount > 0:
        print(f"Giam gia (10%): ${discount:.1f}")
    print(f"Thue VAT (8%): ${vat:.1f}")
    print(f"Tong thanh toan: ${final_total:.1f}")
    print("Da ban thanh cong!")
    
    return True


def print_report():
    """In báo cáo tổng quan kinh doanh."""
    print("\n--- BAO CAO KINH DOANH ---")
    print(f"Ton kho hien tai: {inventory_stock} san pham")
    print(f"Tong doanh thu: ${total_revenue:.1f}")


def main():
    while True:
        print("\n" + "="*50)
        print("     TECHSTORE MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Nhap them hang vao kho")
        print("2. Ban hang (Tinh toan hoa don)")
        print("3. Xem bao cao tong quan")
        print("4. Thoat chuong trinh")
        print("="*50)
        
        try:
            choice = input("Chon chuc nang (1-4): ").strip()
            
            if choice == "1":
                print("\n--- NHAP HANG ---")
                amount = float(input("Nhap so luong san pham muon them: "))
                add_stock(amount)
                
            elif choice == "2":
                print("\n--- BAN HANG ---")
                quantity = float(input("Nhap so luong mua: "))
                price = float(input("Nhap don gia ($): "))
                process_sale(quantity, price)
                
            elif choice == "3":
                print_report()
                
            elif choice == "4":
                print("\nCam on ban da su dung TechStore Management System!")
                print(f"Trang thai cuoi cung - Ton kho: {inventory_stock} | Doanh thu: ${total_revenue:.1f}")
                break
                
            else:
                print("Lua chon khong hop le! Vui long chon tu 1 den 4.")
                
        except ValueError:
            print("Loi: Vui long nhap so hop le (khong nhap chu)!")
        except Exception as e:
            print(f"Da xay ra loi: {e}")


if __name__ == "__main__":
    main()
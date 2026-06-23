def validate_input(promp , input_type = "str"):
    while True:
        user_input = input(promp)
        if not user_input:
            print("Dữ liệu không được để trống")
            continue
        if input_type == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Dữ liệu phải là số nguyên dương")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ")
                continue
        return user_input


class Product:
    def __init__(self,id,name,import_price,quantity,storage_fee):
        self.id = id 
        self.name = name
        self.import_price = import_price
        self.quantity = quantity
        self.storage_fee = storage_fee
        self.total_value = 0
        self.stock_status = ""
        self.calculate_total_value()
        self.stock_status = self.classify_stock_status()


    def calculate_total_value(self):
        self.total_value = (self.import_price * self.quantity) + self.storage_fee

    def classify_stock_status(self):
        if self.total_value < 9000000:
            return "Thấp"
        if self.total_value < 15000000:
            return "Trung bình"
        if self.total_value < 30000000:
            return "cao"
        else:
            return "Rất cao"
        
class ProductManager:
    def __init__(self):
        self.products = []
    
    def check_duplicates_id(self,id):
        for p in self.products:
            if p.id.upper() == id.upper():
                return p
        return None

    def show_product(self):
        if not self.products:
            print("Danh sách trống")
            return
        
        print(f"{"Mã sp":>5}"
              f"{"Tên":>5}"
              f"{"Giá nhập":>5}"
              f"{"Số lượng":>5}"
              f"{"Chi phí kho":>5}"
              f"{"Tổng giá trị":>5}"
              f"{"Trạng thái":>5}"
              )
        for p in self.products:
            print(f"{p.id :>5}"
                  f"{p.name :>5}"
                  f"{p.import_price :>5}"
                  f"{p.quantity :>5}"
                  f"{p.storage_fee :>5}"
                  f"{p.total_value :>5}"
                  f"{p.stock_status :>5}"
                )

    def add_product(self):
        while True:
            id = validate_input("Nhập mã sản phẩm: ")
            if self.check_duplicates_id(id):
                print("Mã sản phẩm không được trùng")
                continue
            name = validate_input("Nhập tên sản phẩm: ")
            import_price = validate_input("Nhập giá: ","int")
            quantity = validate_input("Nhập số lượng: ","int")
            strorage_fee = validate_input("Chi phí kho: ","int")

            products = Product(id,name,import_price,quantity,strorage_fee)
            self.products.append(products)
            print("Thêm thành công")
            break
    
    def update_product(self):
        if not self.products:
            print("Danh sách trống")
            return
        id_update = validate_input("Nhập id cập nhật: ")
        p = self.check_duplicates_id(id_update)
        if p:
            new_import_price = validate_input("Nhập giá: ","int")
            new_quantity = validate_input("Nhập số lượng: ","int")
            new_strorage_fee = validate_input("Chi phí kho: ","int")

            p.import_price = new_import_price
            p.quantity = new_quantity
            p.strorage_fee = new_strorage_fee
            p.calculate_total_value()
            p.stock_status = p.classify_stock_status()

            print("Cập nhật thành công")
        else:
            print("Không tìm thấy")
            return

    def delete_product(self):
        if not self.products:
            print("Danh sách trống")
            return
        id_delete = validate_input("Nhập mã sản phẩm cần xóa: ")
        p = self.check_duplicates_id(id_delete)
        if p:
            choice = input("Bạn có chắc chắn muốn xóa sản phẩm này (Y/N): ")
            
            if choice == "Y" or choice == "y":
                self.products.remove(p)
                print("Xóa thành công")
            elif choice == "N" or choice == "n":
                print("Hủy thao tác")
        else:
            print("Không tìm thấy mã sản phẩm")
            return
    
    def find_product(self,key):
        if not self.products:
            print("Danh sách trống")
            return
        flag = False
        for p in self.products:
            if key.lower() in p.name.lower():
                print("-" * 80)
                print(f"Mã SP: {p.id}")
                print(f"Tên: {p.name}")
                print(f"Giá nhập: {p.import_price}")
                print(f"Số lượng: {p.quantity}")
                flag = True
        if flag == False:
            print("Không tìm thấy")
            return
def menu():
    print("""
================ MENU ================
1. Hiển thị danh sách sản phẩm trong kho
2. Nhập sản phẩm mới vào kho
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm khỏi kho
5. Tìm kiếm sản phẩm theo tên
6. Thoát
=====================================
""")
    
def main():
    mangager = ProductManager()
    while True:
        menu()
        choice = input("nhập lựa chọn: ")
        match(choice):
            case "1":
                mangager.show_product()
            case "2":
                mangager.add_product()
            case "3":
                mangager.update_product()
            case "4":
                mangager.delete_product()
            case "5":
                key = input("Nhập tên cần tìm: ")
                mangager.find_product(key)
            case "6":
                print("Đã thoát chương trình....")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập lại")

if __name__ == "__main__":
    main()

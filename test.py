class Product:
    def __init__(self, id, name, price, qty_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = qty_sold
        self.discount = discount
        self.total_revenue = self.calculate_revenue()
        self.revenue_type = self.classify_revenue()

    def calculate_revenue(self):
        total_revenue = self.price * self.quantity_sold - self.discount
        if total_revenue < 0:
            total_revenue = 0
        return total_revenue

    def classify_revenue(self):
        if self.total_revenue <5000000:
            return 'Thấp'
        elif self.total_revenue <20000000:
            return 'Trung bình'
        elif self.total_revenue <50000000:
            return 'Khá'
        else:
            return 'Cao'

class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self):
        new_id = input('Nhập mã sản phẩm: ').strip().upper()
        if not new_id:
            print('Mã sản phẩm không được rỗng!')
            return
        for pro in self.products:
            if pro.id == new_id:
                print('Mã sản phẩm không được trùng!')
                return
        new_name = input('Nhập tên sản phẩm: ').strip()
        if not new_name:
            print('Tên sản phẩm không được rỗng!')
            return
        new_price = input('Nhập giá bán: ').strip()
        if not(new_price.isdigit() and int(new_price) >= 0):
            print('Giá bán phải lớn hơn hoặc bằng 0!')
            return
        new_price = int(new_price)
        new_qty_sold = input('Nhập số lượng đã bán: ').strip()
        if not(new_qty_sold.isdigit() and 0 <= int(new_qty_sold) <= 10000):
            print('Số lượng đã bán phải là số nguyên từ 0 đến 10,000!')
            return
        new_qty_sold = int(new_qty_sold)
        new_discount = input('Nhập giảm giá: ').strip()
        if not(new_discount.isdigit() and int(new_discount) >= 0):
            print('Giảm giá phải lớn hơn hoặc bằng 0!')
            return
        new_discount = int(new_discount)
        self.products.append(Product(new_id, new_name, new_price, new_qty_sold, new_discount))
        print('Thêm sản phẩm thành công!')

    def show_all(self):
        if self.products:
            print('=== Danh sách sản phẩm ===')
            print('Mã sản phẩm | Tên sản phẩm         | Giá bán    | Số lượng đã bán | Giảm giá   | Tổng doanh thu | Loại doanh thu')
            print('=' * 120)
            for pro in self.products:
                print(f'{pro.id:<11} | {pro.name:<20} | {pro.price:<10} | {pro.quantity_sold:<15} | {pro.discount:<10} | {pro.total_revenue:<14} | {pro.revenue_type}')
        else:
            print('Danh sách sản phẩm đang rỗng!')

    def update_product(self):
        find_index = -1
        find_id = input('Nhập mã sản phẩm: ').strip().upper()
        for i, pro in enumerate(self.products):
            if pro.id == find_id:
                find_index = i
                break
        if find_index == -1:
            print('Không tìm thấy sản phẩm cần cập nhật!')
            return
        new_price = input('Nhập giá bán: ').strip()
        if not(new_price.isdigit() and int(new_price) >= 0):
            print('Giá bán phải lớn hơn hoặc bằng 0!')
            return
        new_price = int(new_price)
        new_qty_sold = input('Nhập số lượng đã bán: ').strip()
        if not(new_qty_sold.isdigit() and 0 <= int(new_qty_sold) <= 10000):
            print('Số lượng đã bán phải là số nguyên từ 0 đến 10,000!')
            return
        new_qty_sold = int(new_qty_sold)
        new_discount = input('Nhập giảm giá: ').strip()
        if not(new_discount.isdigit() and int(new_discount) >= 0):
            print('Giảm giá phải lớn hơn hoặc bằng 0!')
            return
        new_discount = int(new_discount)
        self.products[find_index] = Product(self.products[find_index].id, self.products[find_index].name, new_price, new_qty_sold, new_discount)
        print('Cập nhật sản phẩm thành công!')

    def delete_product(self):
        find_index = -1
        find_id = input('Nhập mã sản phẩm: ').strip().upper()
        for i, pro in enumerate(self.products):
            if pro.id == find_id:
                find_index = i
                break
        if find_index == -1:
            print('Không tìm thấy sản phẩm cần xóa!')
            return
        confirm = input('Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ').strip().upper()
        if confirm == 'Y':
            self.products.pop(find_index)
            print('Xóa sản phẩm thành công!')
        elif confirm == 'N':
            print('Đã hủy thao tác xóa!')
        else:
            print('Lựa chọn không hợp lệ!')

    def search_product(self):
        search_list = []
        keyword = input('Nhập từ khóa tìm kiếm: ').strip().lower()
        for pro in self.products:
            if keyword in pro.name.lower():
                search_list.append(pro.name)
        if not search_list:
            print('Không tìm thấy sản phẩm phù hợp!')
            return
        print('\n=== Kết quả tìm kiếm ===')
        for i, pro_name in enumerate(search_list):
            print(f'{i+1}. {pro_name}')

    def statistics(self):
        if not self.products:
            print('Chưa có dữ liệu để thống kê!')
            return
        count_low = 0
        count_medium = 0
        count_rather = 0
        count_high = 0
        for pro in self.products:
            if pro.total_revenue <5000000:
                count_low += 1
            elif pro.total_revenue <20000000:
                count_medium += 1
            elif pro.total_revenue <50000000:
                count_rather += 1
            else:
                count_high += 1
        print(f'''Phân loại doanh thu | Số lượng sản phẩm
Thấp                | {count_low}
Trung bình          | {count_low}
Khá                 | {count_low}
Cao                 | {count_low}''')

def main():
    product_manager = ProductManager()
    while True:
        choice = input('''\n================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
=====================================
Nhập lựa chọn của bạn: ''').strip()
        match choice:
            case '1':
                product_manager.show_all()
            case '2':
                product_manager.add_product()
            case '3':
                product_manager.update_product()
            case '4':
                product_manager.delete_product()
            case '5':
                product_manager.search_product()
            case '6':
                product_manager.statistics()
            case '7':
                print('Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!')
                break
            case _:
                print()

main()
# Mỗi dòng: [0] mã_sp | [1] tên_sp | [2] tồn_kho | [3] đơn_giá
inventory = [
    ['SP01', 'Chuot',    15, 250000],
    ['SP02', 'Ban phim',  0, 600000],
    ['SP03', 'Man hinh',  4, 3500000],
    ['SP04', 'Tai nghe', 20, 400000],
]

out_of_stock = []
total_val    = 0
best_name, best_val = '', -1

# Tách trực tiếp 4 cột trong 1 lượt duyệt
for sku, name, stock, price in inventory:
    if stock == 0:
        out_of_stock.append(sku)
    val = stock * price
    total_val += val
    if val > best_val:
        best_val, best_name = val, name

print('Hết hàng :', out_of_stock)
print(f'Tổng tồn : {total_val:,} VND')
print(f'Lớn nhất : {best_name} ({best_val:,} VND)')

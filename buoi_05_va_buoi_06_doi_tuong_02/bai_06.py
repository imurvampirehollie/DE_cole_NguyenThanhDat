sales = [
    {'city': 'Ha Noi',  'status': 'PAID',      'amount': 500000},
    {'city': 'TP HCM',  'status': 'PAID',      'amount': 800000},
    {'city': 'Ha Noi',  'status': 'CANCELLED', 'amount': 300000},
    {'city': 'Ha Noi',  'status': 'PAID',      'amount': 400000},
    {'city': 'Da Nang', 'status': 'PAID',      'amount': 800000},
]

# Bước 1: Gom tổng doanh thu theo thành phố
city_rev = {}
for r in sales:
    if r['status'] != 'PAID':
        continue
    c = r['city']
    city_rev[c] = city_rev.get(c, 0) + r['amount']

# Bước 2: Tìm thành phố có doanh thu cao nhất (bằng doanh thu -> ưu tiên A -> Z)
best_city, best_rev = '', -1
for city, rev in city_rev.items():
    if rev > best_rev or (rev == best_rev and city < best_city):
        best_city, best_rev = city, rev

print('city_rev =', city_rev)
print(f'Cao nhất : {best_city} ({best_rev:,} VND)')

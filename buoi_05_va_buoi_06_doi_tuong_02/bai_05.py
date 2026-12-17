
unit_price = {
    'A01': 120000,
    'A02': 350000,
    'A03': 80000,
}
sold_skus = ['A01', 'A02', 'A01', 'A99', 'A03', 'A01', 'A99']

counts    = {}
unknown   = set()
total_rev = 0

for sku in sold_skus:
    price = unit_price.get(sku)   # Tra cứu an toàn, không gây KeyError
    if price is None:
        unknown.add(sku)
        continue
    counts[sku] = counts.get(sku, 0) + 1
    total_rev += price

print('Đếm      :', counts)
print(f'Doanh thu: {total_rev:,} VND')
print('Mã lạ    :', unknown)

amounts = [150000, -50000, 300000, 0, 450000, 9999999, 200000]
limit   = 5000000   # Ngưỡng cảnh báo giao dịch bất thường

# Cách 1: Dùng while (phải tự quản lý i cẩn thận)
total, i, stop_idx = 0, 0, -1
while i < len(amounts):
    if amounts[i] >= limit:
        stop_idx = i
        break
    if amounts[i] <= 0:
        i += 1
        continue      # Tăng i trước khi continue
    total += amounts[i]
    i += 1

print(f'Cách 1 (while)     -> Tổng: {total:,} VND | Dừng tại chỉ số: {stop_idx}')

# Cách 2 (Cải thiện): Dùng for + enumerate()
total, stop_idx = 0, -1
for i, amt in enumerate(amounts):
    if amt >= limit:
        stop_idx = i
        break
    if amt <= 0:
        continue
    total += amt

print(f'Cách 2 (enumerate) -> Tổng: {total:,} VND | Dừng tại chỉ số: {stop_idx}')

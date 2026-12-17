order_id      = 'ORD-01'
is_active_raw = ' false '
status_raw    = ' paid '
price_raw     = ' 1,250,000 VND '
qty           = 2
disc          = 0.15

is_active = is_active_raw.strip().lower() == 'true'
is_paid   = status_raw.strip().upper() == 'PAID'

if not is_active:
    print('LOAI: san pham ngung hoat dong')
elif not is_paid:
    print('LOAI: don chua thanh toan')
elif qty <= 0 or not (0 <= disc <= 1):
    print('LOAI: sai so luong hoac chiet khau')
else:
    clean_p = price_raw.replace(',', '').replace('VND', '').strip()
    price   = int(clean_p)
    rev     = round(qty * price * (1 - disc))
    print(f'HOP LE: {order_id} | {rev:,} VND')
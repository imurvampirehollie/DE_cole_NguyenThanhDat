
---
name: de-sql-warehouse
description: >-
  Viết và tối ưu truy vấn SQL Data Warehouse.
  Use when: viết SQL, staging, mart, doanh thu,
  tối ưu truy vấn, partition, dbt model.
  Do NOT use when: xử lý file CSV bằng Python.
---

# Quy chuẩn SQL Data Warehouse

1. Luôn dùng CTE tường minh, cấm SELECT *.
2. Bắt buộc lọc theo cột Partition (order_date).
3. Đọc quy ước đặt tên: [style](./references/sql.md)

## Kiểm định đầu ra (Validation):
- Chạy `scripts/validate_sql.py` kiểm tra cú pháp.

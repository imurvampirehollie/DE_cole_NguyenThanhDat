# Data Engineering Project Architecture

## 1. Cấu trúc thư mục
- `data/raw/`: Lưu trữ dữ liệu thô (đã loại trừ khỏi Git qua `.gitignore`).
- `src/`: Mã nguồn xử lý dữ liệu (ETL/ELT pipelines bằng Python/PySpark).
- `sql/`: Các câu truy vấn phân tích và biến đổi dữ liệu (Data Modeling).
- `buoi_03_git_ai/`: Tài liệu thiết kế kiến trúc và hướng dẫn quy trình Git.

## 2. Luồng xử lý dữ liệu (Data Pipeline Flow)
1. **Ingest:** Thu thập dữ liệu từ nguồn vào vùng lưu trữ thô (`data/raw/`).
2. **Transform:** Làm sạch, chuẩn hóa và biến đổi dữ liệu bằng Python/SQL.
3. **Load:** Đưa dữ liệu sạch vào Data Warehouse phục vụ phân tích.

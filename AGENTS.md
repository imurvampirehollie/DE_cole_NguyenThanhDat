
# Quy chuẩn điều hướng Skill và An toàn dự án DE

## 1. Bảng định tuyến Skill bắt buộc (Routing Table)

Trước khi sinh mã cho các nhóm tác vụ sau, Agent PHẢI
đọc tệp SKILL.md tương ứng và tuân thủ đầy đủ:

- Truy vấn SQL, Data Warehouse, staging, mart,
  tổng hợp doanh thu:
  -> Đọc: .agents/skills/de-sql-warehouse/SKILL.md

- Xây dựng dbt model, quản lý dự án dbt,
  kiểm thử và tối ưu dbt:
  -> Đọc: .agents/skills/using-dbt-for-analytics-engineering/SKILL.md

## 2. Ràng buộc bảo mật và kiểm định

- Tuyệt đối không ghi cứng khóa bí mật, API key,
  mật khẩu hoặc thông tin nhạy cảm vào mã nguồn.
- Không đưa file .env chứa thông tin bí mật lên GitHub.
- Ưu tiên sử dụng biến môi trường để quản lý thông tin bí mật.
- Tuân thủ các quy chuẩn và hướng dẫn trong SKILL.md
  trước khi thực hiện tác vụ.

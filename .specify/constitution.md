# Project Constitution

> Bản Hiến Pháp Kỹ Thuật Bất Biến Của Dự Án

---

## 1. Mục Đích & Phạm Vi
- **Tên Dự Án**: web_ban_hang
- **Chủ Quản**: 360 CORP / AIaC
- **Mục Tiêu**: Xây dựng hệ thống chuẩn Spec-Driven Development

---

## 2. Ranh Giới Giấy Phép & Độc Lập (Invariants)
- **Giấy phép**: LGPL-3.0-or-later (Mặc định: LGPL-3.0-or-later).
- **Quy tắc cô lập**: Tuyệt đối không import hoặc phụ thuộc vào module/thư viện bản quyền đóng hoặc không tương thích.

---

## 3. Tech Stack Bất Biến
- **Ngôn ngữ**: Python 3.12 / TypeScript 5
- **Cơ sở dữ liệu**: PostgreSQL 15
- **Framework cốt lõi**: Odoo 19.0 / Next.js
- **Hạ tầng triển khai**: Docker Container cô lập, di động 100%.

---

## 4. Ràng Buộc Kiến Trúc & Ponytail
- Ưu tiên Standard Library và tính năng Native của nền tảng trước khi nghĩ đến thư viện bên ngoài.
- Bug fix phải sửa tận gốc nguyên nhân (Root Cause), kiểm tra toàn bộ callers.
- Mọi đơn giản hóa có chủ đích phải đánh dấu bằng comment `ponytail:`.

---

## 5. Tiêu Chuẩn Bảo Mật & Trust Boundaries
- Xác thực và kiểm duyệt chặt chẽ mọi dữ liệu đầu vào tại ranh giới API/Webhook.
- Không lưu secret, token, private key trong git repository.
- Dữ liệu giữa các khách hàng/thương hiệu phải được cô lập tuyệt đối.

---

## 6. Cổng Chất Lượng (Quality Gates)
- Mọi tính năng mới phải có đặc tả `spec.md` và kế hoạch `plan.md` được duyệt.
- Tối thiểu 10 test case bao phủ luồng chính và dữ liệu biên.
- Bắt buộc cập nhật tài liệu `docs/` đồng bộ trước khi commit/push.

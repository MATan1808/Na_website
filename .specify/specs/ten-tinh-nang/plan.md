# Technical Plan & Architectural Contract: ten-tinh-nang

> Tham chiếu Spec: [spec.md](./spec.md) | Ngày lập: 2026-11-29  
> Kiến trúc sư: AIaC / 360org

---

## 1. Kiến Trúc Hệ Thống & Luồng Dữ Liệu
```
[Client / UI / Webhook]
       │
       ▼ (Request Payload / Events)
[Controller / API Route]
       │
       ▼ (Validated Contract)
[Service / Domain Logic]
       │
       ▼ (ORM / SQL Execution)
[Persistence Layer / Database]
```

---

## 2. Mô Hình Dữ Liệu (Data Models & Schemas)
- **Bảng / Model chính**: `{{MODEL_NAME}}`
- **Các trường dữ liệu**:
  | Tên trường | Kiểu dữ liệu | Bắt buộc | Ràng buộc / Index | Mô tả |
  |---|---|:---:|---|---|
  | `id` | Integer / UUID | Có | Primary Key | Khóa chính |
  | `name` | String(128) | Có | Not Null | Tên định danh |
  | `state` | Selection | Có | Default: 'draft' | Trạng thái vòng đời |

---

## 3. Giao Diện & API Contracts

### Endpoint 1: `{{API_METHOD}} {{API_ENDPOINT}}`
- **Request Headers**: `Content-Type: application/json`, `Authorization: Bearer <token>`
- **Request Body Schema**:
  ```json
  {
    "name": "string",
    "amount": 0.0
  }
  ```
- **Response Success (200 OK)**:
  ```json
  {
    "success": true,
    "data": { "id": 1, "state": "confirmed" }
  }
  ```
- **Response Error (400 / 422 / 500)**:
  ```json
  {
    "success": false,
    "error": { "code": "INVALID_PAYLOAD", "message": "Thông điệp lỗi chi tiết" }
  }
  ```

---

## 4. Đối Chiếu Hiến Pháp Dự Án (Constitution Check)
- [x] Có vi phạm giấy phép hoặc phụ thuộc trái phép không? (Không)
- [x] Đã áp dụng quy tắc tối giản Ponytail (YAGNI, stdlib over lib ngoài) chưa? (Đạt)
- [x] Đã xác thực đầy đủ ở ranh giới đầu vào (Trust Boundary) chưa? (Đạt)

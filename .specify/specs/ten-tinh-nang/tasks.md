# Atomic Task Breakdown: ten-tinh-nang

> Tham chiếu Plan: [plan.md](./plan.md) | Tổng số task: {{TOTAL_TASKS}}

---

## 1. Bản Đồ Thứ Tự & Phụ Thuộc (Dependency Map)

```
[Task 1: Test & Schema] ──> [Task 2: Service Logic] ──> [Task 3: Controller/API]
                                                               │
                                                               ▼
                                                     [Task 4: Integration Test]
```

---

## 2. Danh Sách Tác Vụ Nguyên Tử (Atomic Tasks)

- [ ] **Task 1: Khởi tạo Kiểm Thử Thất Bại & Schema** `[TEST-FIRST]`
  - *Mục tiêu*: Viết unit test / assert kiểm tra schema và contract trước khi viết code logic.
  - *File tác động*: `tests/test_ten_tinh_nang.py` (hoặc `.test.ts`)
  - *Tiêu chí hoàn thành*: Test chạy báo FAIL rõ ràng.

- [ ] **Task 2: Xây Dựng Model Dữ Liệu & Ràng Buộc Cơ Sở Dữ Liệu** `[DATA]`
  - *Mục tiêu*: Tạo bảng/model, trường dữ liệu, ràng buộc check/foreign key, index tìm kiếm.
  - *File tác động*: `models/ten_tinh_nang.py`
  - *Tiêu chí hoàn thành*: Model migrate thành công vào DB.

- [ ] **Task 3: Cài Đặt Business Logic & Xử Lý Nghiệp Vụ** `[LOGIC]`
  - *Mục tiêu*: Cài đặt các hàm xử lý tính toán, chuyển trạng thái và validation.
  - *File tác động*: `services/ten_tinh_nang_service.py`
  - *Tiêu chí hoàn thành*: Test ở Task 1 chuyển từ FAIL sang PASS.

- [ ] **Task 4: Tích Hợp API / Web Controller & View Giao Diện** `[API/UI]`
  - *Mục tiêu*: Phơi bày endpoint hoặc view cho người dùng cuối.
  - *File tác động*: `controllers/ten_tinh_nang_controller.py`
  - *Tiêu chí hoàn thành*: Gọi endpoint trả về đúng schema đã định nghĩa trong `plan.md`.

- [ ] **Task 5: Kiểm Thử Toàn Diện & Rà Soát Chống Lệch Đặc Tả (Convergence)** `[AUDIT]`
  - *Mục tiêu*: Chạy kiểm thử 10 cases, đối chiếu `git diff` với `spec.md`, cập nhật tài liệu.
  - *Tiêu chí hoàn thành*: Không còn finding, docs đồng bộ 100%.

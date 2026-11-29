# Danh Mục Kiểm Toán UI & Kế Hoạch Việt Hóa / Sửa Lỗi Giao Diện Web Bán Hàng

> **Dự án**: Web Bán Hàng Manh Dao Dao (Odoo 19.0 Community)  
> **Mục tiêu**: Chuẩn hóa 100% giao diện tiếng Việt tự nhiên, khắc phục tình trạng "nửa Anh nửa Việt", tinh chỉnh layout button, nhãn, biểu mẫu theo chuẩn `360-frontend-polish` & `DESIGN.md`.  
> **Trạng thái**: Đang triển khai từng bước theo `/goal`.

---

## 1. Danh Sách Các Hạng Mục Kiểm Toán & Thứ Tự Thực Hiện

| STT | Vị trí / Tuyến đường (Route) | Hiện trạng (Lỗi / Nửa Anh Nửa Việt) | Yêu cầu chuẩn hóa | Trạng thái |
|:---:|:---|:---|:---|:---:|
| 1 | **Tất cả các trang** (Navbar & Header) | Toggle ngôn ngữ hiển thị "English (US) / Tiếng Việt", tooltip tìm kiếm, menu portal "My Account" | Đảm bảo mặc định tiếng Việt, ẩn hoặc gom gọn chuyển đổi ngôn ngữ, dịch chuẩn nhãn tài khoản | [x] Hoàn thành (Menu: Trang chủ, Cửa hàng, Cẩm Nang Otaku, Liên hệ; Tài khoản của tôi, Đăng xuất) |
| 2 | **Trang Giỏ hàng** (`/shop/cart`) | - "Quick reorder" chưa dịch<br>- "Continue shopping" chưa dịch<br>- "Discount Code / Coupon" & nút "Apply" chưa dịch<br>- Bố cục nút bấm thanh toán chưa nổi bật | - Dịch: "Đặt hàng lại nhanh", "Tiếp tục mua hàng", "Mã giảm giá", "Áp dụng"<br>- Tinh chỉnh button CTA "Tiến hành thanh toán" nổi bật, chuẩn mobile >= 44px | [x] Hoàn thành (Đặt lại nhanh, Tiếp tục mua hàng, Thành tiền, Phí gói, Tổng, Áp dụng, Thanh toán) |
| 3 | **Trang Điền Địa chỉ** (`/shop/address`) | - "Add an address" chưa dịch<br>- "Main Address" chưa dịch<br>- "Same as delivery address" chưa dịch<br>- Giao diện form các trường địa chỉ | - Dịch: "Thêm địa chỉ giao hàng", "Địa chỉ chính", "Địa chỉ thanh toán giống địa chỉ nhận hàng"<br>- Căn chỉnh nhãn Tỉnh/Thành, Quận/Huyện, Số điện thoại rõ ràng | [x] Hoàn thành (Địa chỉ mới, Địa chỉ chính, Địa chỉ thanh toán giống địa chỉ giao hàng) |
| 4 | **Trang Xác nhận & Vận chuyển** (`/shop/checkout`) | - "Delivery & Billing" chưa dịch<br>- "Back to address" chưa dịch<br>- "Shipping method" chưa dịch | - Dịch: "Giao hàng & Thanh toán", "Quay lại địa chỉ", "Phương thức vận chuyển"<br>- Căn chỉnh card tóm tắt đơn hàng sắc nét | [x] Hoàn thành (Phương thức giao hàng, Quay lại giỏ hàng, Giao hàng & Thanh toán) |
| 5 | **Trang Thanh toán & Trạng thái** (`/shop/payment`, `/payment/status`) | - Bố cục nút "⚡ Mô phỏng chuyển tiền thành công (Test Local)" cần hài hòa<br>- Thẻ hướng dẫn chuyển khoản VietQR chuẩn giao diện `DESIGN.md`<br>- Nút tải ảnh bằng chứng thanh toán | - Căn giữa card VietQR, sao chép 1 chạm STK/Số tiền/Nội dung<br>- Tinh chỉnh thông báo xác nhận tự động mượt mà | [x] Hoàn thành (VietQR VCB, sao chép 1 chạm, nút mô phỏng local, tải bill) |
| 6 | **Trang Xác nhận Đơn hàng** (`/shop/confirmation`) | - "Your order has been confirmed"<br>- Các nhãn sản phẩm, thuế, tổng tiền | - Dịch chuẩn tiếng Việt thân thiện: "Đơn hàng của bạn đã được đặt thành công!"<br>- Trình bày rõ thông tin liên hệ hỗ trợ Facebook shop | [x] Hoàn thành (Cảm ơn bạn đã đặt hàng, In đơn hàng, Xác nhận thanh toán VietQR) |
| 7 | **Trang Danh sách Yêu thích** (`/shop/wishlist`) | - "Your wishlist is empty!"<br>- Nút "Shop" chưa dịch<br>- Tooltip "Add to wishlist" trên thẻ sản phẩm | - Dịch: "Danh sách yêu thích của bạn đang trống!", nút "Khám phá Goods ngay"<br>- Tooltip: "Thêm vào yêu thích" | [x] Hoàn thành (Danh sách Yêu thích, Khám phá Goods ngay, tooltip Thêm vào danh sách yêu thích) |
| 8 | **Trang Quản lý Đơn hàng Portal** (`/my/orders`, `/my/home`) | - Cột "Shipping Status" chưa dịch<br>- Trạng thái "Quotation / Sales Order" cần chuẩn hóa | - Đổi thành "Trạng thái giao hàng", "Mã đơn hàng", "Ngày đặt", "Tổng tiền"<br>- Badge trạng thái có màu sắc rõ ràng (Chờ thanh toán, Đã thanh toán, Đang giao) | [x] Hoàn thành (Mã đơn hàng #, Ngày đặt, Trạng thái giao hàng: Chưa giao hàng, Tổng tiền) |
| 9 | **Trang Liên hệ & Chân trang** (`/contactus`, Footer) | - Địa chỉ demo công ty nước ngoài (3575 Fake Buena Vista Avenue)<br>- Bản đồ placeholder không có thực | - Cập nhật thông tin thực tế của Shop Manh Dao Dao:<br>  + Chủ shop: ĐÀO DRUH SĨ MẠNH<br>  + Ngân hàng: Vietcombank (1044819384)<br>  + Hotline / Zalo: CSKH trực tuyến<br>  + Facebook: Manh Dao Dao Goods Anime<br>  + Khẩu hiệu: "Tiền trao tay, quýt về ngay" | [x] Hoàn thành (Thông tin chính thức Manh Dao Dao Shop, form gửi lời nhắn tiếng Việt) |
| 10 | **Thanh Phân Trang / Điều Hướng** (`portal.pager`) | Tooltip / ARIA label "Previous" / "Next" còn tiếng Anh | Dịch nhãn tooltip / aria-label thành "Trang trước" và "Trang sau" | [x] Hoàn thành (wbh_pager_vi kiểm soát aria-label & title) |

---

## 2. Kế Hoạch Triển Khai Kỹ Thuật

1. **Tạo / Bổ sung file PO tiếng Việt `addons/wbh_core/i18n/vi_VN.po` & `addons/wbh_payment_vietqr/i18n/vi_VN.po`**:
   - Biên dịch và bổ sung toàn bộ msgid chuẩn của Odoo e-commerce sang msgstr tiếng Việt.
2. **Kế thừa và chuẩn hóa QWeb Templates trong `wbh_core/views/`**:
   - `cart_templates.xml`: Ghi đè các nhãn giỏ hàng, mã giảm giá, nút tiếp tục mua hàng.
   - `checkout_templates.xml`: Ghi đè form địa chỉ, tóm tắt thanh toán, phương thức giao hàng.
   - `portal_templates.xml`: Ghi đè bảng đơn hàng cá nhân `/my/orders`.
   - `website_information_templates.xml`: Cập nhật thông tin shop thực tế trên `/contactus` & Footer.
3. **Nâng cấp Module & Dọn Cache**:
   - Chạy `odoo -u wbh_core,wbh_payment_vietqr --stop-after-init`.
   - Xóa cache assets frontend (`ir.attachment`).
4. **Kiểm thử Live qua Chrome DevTools E2E**:
   - Lần lượt truy cập và chụp snapshot/screenshot từng trang để nghiệm thu.

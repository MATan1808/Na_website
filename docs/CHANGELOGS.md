# Nhật Ký Thay Đổi (CHANGELOGS) — Hệ Sinh Thái 2 Website Bán Hàng (`web_ban_hang`)

Tài liệu ghi nhận đầy đủ lịch sử thay đổi các phiên bản của dự án theo chuẩn **AIaC 3.0 (`360-odoo`)**.

> **Quy ước phiên bản**:
> - Phiên bản tổng thể dự án/tài liệu: `v<major>.<minor>.<patch>` (hiện tại `v0.4.1` — Triển khai trọn bộ 10 yêu cầu chỉnh sửa `CR-01`..`CR-10` của khách hàng *Manh Dao Dao* cho Web 1 trên nền tảng Giai đoạn 1–4).
> - Phiên bản từng custom Odoo module trong `addons/`: `v19.0.<major>.<minor>.<patch>` (đồng bộ cả trong `docs/CHANGELOGS.md` và trường `description` của từng `__manifest__.py`).
>
> **Quy ước Tag**: `[NEW]` Tính năng/tài liệu mới · `[FIX]` Sửa lỗi · `[IMPROVE]` Cải tiến · `[SECURITY]` Bảo mật · `[REFACTOR]` Tái cấu trúc · `[MIGRATE]` Nâng cấp/chuyển đổi.

---

## v0.4.15 (2026-11-29)

### Thêm Sản Phẩm Thực Tế Từ Ảnh Deal Todoroki Shoto & Sản Xuất Video Hướng Dẫn Quản Trị Theo Chuẩn 360-Video
- `[NEW]` **Thêm Mới Sản Phẩm Thực Tế Vào Database Web 1 (`MDD-FB-011`)**:
  - Trích xuất chính xác 8 mức giá chia lẻ (split deal) từ ảnh viết tay của khách hàng: Card Bo Góc (15k), Huy Hiệu Can Badge 58mm (20k), Huy Hiệu Viền Kẻ Lớn (40k), Clear Card Hologram Bạc (40k), Tranh Ký / Standee (80k), Mochi Bông Tròn Ú 10cm (130k), Set Sticker & Memo (30k), Set 2 Card Kèm Khung (120k).
  - Tự động cấu hình thuộc tính `Mẫu Goods Todoroki Lựa Chọn` với giá chênh lệch `price_extra` tự động nhảy giá ngoài Storefront khi khách click chọn.
  - Cập nhật ảnh đại diện chuẩn tỷ lệ `1:1`, giá gốc gạch ngang 30.000 đ (-50%), gắn các tags nhận diện `Todoroki Shoto`, `Mới Về`, `Hàng Hot`, `My Hero Academia` và nạp 80 sản phẩm tồn kho sẵn sàng bán.
- `[NEW]` **Sản Xuất Video Hướng Dẫn Quản Trị Sản Phẩm MP4 1080p Kèm Voiceover AIaC (`360-video`)**:
  - Tệp video thành phẩm: `F:\BACKUP_LINUX\web_ban_hang\docs\video_assets\huong_dan_quan_tri_san_pham.mp4` (Full HD 1920x1080 @ 24fps, chuẩn H.264 + AAC, thời lượng 2 phút 6 giây, dung lượng tối ưu 5.58 MB).
  - Voiceover tiếng Việt chuyên nghiệp qua `edge-tts` (giọng chuẩn `vi-VN-NamMinhNeural`), đồng bộ phụ đề chữ chạy và thanh tiến độ động theo từng frame.
  - Bao phủ trọn vẹn 6 phân cảnh: Tổng quan hệ thống Odoo 19.0 Community, Quy trình thêm sản phẩm từ ảnh thực tế, Cấu hình biến thể deal chia lẻ, Chỉnh sửa nhanh hàng loạt bằng bảng Excel dưới 60s, Phân biệt Ẩn / Lưu trữ / Xóa an toàn dữ liệu, và Kết quả hiển thị chốt đơn thực tế ngoài website.
- `[IMPROVE]` **Ẩn Ô Nhập Mã Giảm Giá & Vô Hiệu Hóa Coupon Khuyến Mãi Trên Web 1 & Web 2**:
  - Ghi đè QWeb template `website_sale.coupon_form` và `website_sale.reduction_code` trong `website_sale_vi_templates.xml` để ẩn hoàn toàn ô nhập mã giảm giá ngoài trang thanh toán/giỏ hàng khi duyệt Web 1 hoặc Web 2 theo đúng quy chuẩn bán hàng của shop (không áp dụng mã coupon).
  - Vô hiệu hóa toàn bộ chương trình loyalty/coupon trong database Odoo để giao diện thanh toán gọn gàng, tránh gây bối rối cho khách hàng.

---

## v0.4.14 (2026-11-29)

### Biên Soạn Cẩm Nang Quản Trị Sản Phẩm (Thêm - Sửa - Xóa / Lưu Trữ) Cho Khách Hàng
- `[NEW]` **Phát Hành Tài Liệu Hướng Dẫn Vận Hành & Quản Trị Sản Phẩm Thực Tế (`docs/HUONG_DAN_QUAN_TRI_SAN_PHAM.md`)**:
  - Hướng dẫn đăng nhập Backend Odoo 19.0 Community và làm quen menu chuyên dụng **`2 Cửa Hàng (WBH)`**.
  - Quy trình 6 bước chi tiết thêm mới sản phẩm: thông tin cơ bản, ảnh đại diện, giá bán & giá gốc gạch ngang tự động tính `% Giảm giá`, danh mục website, nhãn tags nhận diện bộ lọc, album ảnh nhiều góc chụp và xuất bản lên Web 1/Web 2.
  - Hướng dẫn tạo biến thể (nhiều deal, búp bê kèm outfit, kích thước size S/M/L/XL, màu sắc) và cấu hình giá phụ chênh lệch.
  - Hướng dẫn 2 cách chỉnh sửa sản phẩm: sửa form chi tiết và sửa siêu tốc hàng loạt bằng bảng Excel **`Sửa nhanh Giá & Nhãn`** dưới 60 giây/món.
  - Hướng dẫn phân biệt rõ 3 mức độ: **Ẩn tạm thời (Unpublish)** vs **Lưu trữ (Archive - chuẩn an toàn dữ liệu)** vs **Xóa vĩnh viễn (Delete)**.
  - Hướng dẫn 2 phương án xử lý toàn bộ sản phẩm mẫu do AI nạp sẵn (Seed Data): sửa đè sản phẩm thật hoặc lưu trữ nhanh toàn bộ để bắt đầu từ con số 0.
  - Bổ sung liên kết truy cập nhanh trong `docs/THONG_TIN_WEBSITE.md`.

---

## v0.4.13 (2026-11-29)

### Khắc Phục Triệt Để Lỗi Mất Chữ Chân Trang & Chuẩn Hóa Tương Phản Toàn Diện Web 1 Anime Goods
- `[FIX]` **Sửa Lỗi Mất Chữ Bản Quyền Chân Trang Web Anime (`theme_gift_store` `v19.0.1.10.0`)**:
  - Gỡ bỏ xung đột cascading giữa `.text-muted` của Bootstrap (màu than chì đậm `rgba(33, 37, 41, 0.7)`) với nền `#1E3A8A` của chân trang `#bottom.o_footer`, cưỡng chế màu `#E2E8F0` cho `.o_footer_copyright_name` và `.text-muted`, nâng tỷ lệ tương phản từ **1.36:1** lên **8.40:1** (đạt chuẩn WCAG AAA).
  - Chuẩn hóa nút cuộn đầu trang `#o_footer_scrolltop` thành hình tròn hoàn hảo `44px x 44px` (bỏ padding hình bầu dục, thêm `border-radius: 50%`, `padding: 0`, `aspect-ratio: 1/1`), đạt chuẩn touch target $\ge 44\text{px}$.
  - Sửa lỗi chữ màu trắng chìm trên nền trắng ở khối điều hướng bài viết kế tiếp trên Blog (`#o_wblog_next_container`).
- `[FIX]` **Triệt Tiêu Lỗi Chìm Chữ Trên Các Trang Chính Sách TMĐT & Tra Cứu Đơn Hàng (`wbh_core` `v19.0.1.7.0`)**:
  - Loại bỏ hoàn toàn class `text-secondary` (bị Odoo gán màu kem đào `#F0CDA8` tương phản chỉ **1.50:1** trên nền card trắng) tại 12 vị trí trong `policy_pages_templates.xml` và 1 vị trí trong `order_tracking_templates.xml`, chuyển sang màu Slate 700 `#334155` rõ nét đạt tương phản **10.35:1**.
  - Bổ sung safeguard toàn cục trong `theme_gift.scss` ép class `.text-secondary` hiển thị màu `#475569` (tương phản 8.90:1).
- `[TEST]` **Bộ 10 Ca Kiểm Thử Độc Lập Toàn Diện Độ Tương Phản & Giao Diện Web Anime**:
  - Kiểm thử tương phản chân trang, nút scrolltop, topbar, giỏ hàng, thẻ sản phẩm, PDP, tra cứu đơn hàng, 4 trang chính sách và blog, đạt **100% PASS**.

---

## v0.4.12 (2026-11-29)

### Kiểm Toán & Tinh Chỉnh Unslopping Toàn Diện Giao Diện 2 Cửa Hàng (9 Passes)
- `[REFACTOR]` **Làm Sạch Dấu Hiệu Slop Trên Web 1 Manh Dao Dao (`theme_gift_store` `v19.0.1.9.0`)**:
  - Loại bỏ hoàn toàn 4 ký tự trang trí `✦` và emoji thừa `🍊` trong nội dung mô tả vòng xoay 3D.
  - Thay thế toàn bộ icon `sparkles` vô cớ bằng các icon công năng chuẩn xác (`camera` cho ảnh thật, `box` cho 3D, `shapes` cho figure, `tag` cho nhãn, `arrow-right` cho nút CTA).
  - Làm phẳng nút FAB tư vấn: Xóa bỏ `linear-gradient` và đổ bóng màu, chuyển sang nền phẳng `--wbh-gift-primary: #2563EB` với bóng đổ trung tính `0 4px 16px rgba(15, 23, 42, 0.18)` đạt tỷ lệ tương phản WCAG 5.18:1.
- `[IMPROVE]` **Tinh Chỉnh Polish Web 2 Thời Trang Editorial (`theme_fashion_store` `v19.0.1.6.0`)**:
  - Chuyển khẩu hiệu thương hiệu trên thanh Topbar từ `text-uppercase` sang Sentence case tự nhiên, giữ trọn nhịp đọc thanh lịch và chuẩn mực.
- `[TEST]` **Xác Minh Tự Động 100% Cú Pháp XML & Bộ Tiêu Chí Unslop Checklist**:
  - Toàn bộ 7 file XML QWeb snippet/templates được phân tích cú pháp bằng Python `xml.etree.ElementTree`, đạt kết quả **100% PASS**.

---

## v0.4.11 (2026-11-29)

### Triển Khai Trọn Bộ Tính Năng Bán Hàng Trực Tuyến Thiết Yếu (Mã Giảm Giá Thực Tế, Đánh Giá 5 Sao, Tra Cứu Đơn Hàng Vãng Lai & 4 Trang Chính Sách TMĐT)
- `[NEW]` **Triển khai hệ thống Mã Giảm Giá (Discount & Loyalty) chuẩn Odoo 19 Community (`wbh_core` `v19.0.1.6.0`)**:
  - Tích hợp dependency `website_sale_loyalty` (thuần LGPL-3), thiết lập 4 chương trình khuyến mãi thực tế sẵn sàng áp dụng tại checkout:
    * `MANHDAO10`: Giảm 10% (tối đa 50.000đ) cho đơn từ 200.000đ, khóa phạm vi riêng Web 1 Manh Dao Dao.
    * `FASHION10`: Giảm 10% (tối đa 100.000đ) cho đơn từ 300.000đ, khóa phạm vi riêng Web 2 Cửa Hàng Thời Trang.
    * `FREESHIP`: Miễn phí vận chuyển toàn quốc cho đơn hàng từ 250.000đ.
    * `GIAM30K`: Giảm trực tiếp 30.000đ tiền mặt cho đơn hàng từ 150.000đ trên Web 1.
- `[IMPROVE]` **Việt Hóa & Tối Ưu Menu Backend Odoo Core Quản Lý Khuyến Mãi**:
  - Ghi đè nhãn menu tiếng Anh `Discount & Loyalty` thành **`Chương Trình Khuyến Mãi & Mã Giảm Giá`**.
  - Bổ sung shortcut trực tiếp `Chương Trình Khuyến Mãi & Giảm Giá` vào menu quản trị chính `2 Cửa Hàng (WBH)` để chủ shop truy cập tạo mã voucher nhanh chóng mà không cần tìm sâu trong Settings.
- `[NEW]` **Kích Hoạt Hệ Thống Đánh Giá & Nhận Xét 5 Sao Cho Sản Phẩm (`website_sale.product_comment`)**:
  - Kích hoạt view `website_sale.product_comment` qua preset XML `theme_gift_store` & `theme_fashion_store` và `post_init_hook`.
  - Hiển thị đầy đủ khu vực chấm sao, viết bình luận, tải ảnh phản hồi (feedback) và cụm rating trung bình trên thẻ sản phẩm `/shop`.
- `[NEW]` **Xây Dựng Trang Tra Cứu Đơn Hàng Nhanh Cho Khách Vãng Lai (`/tra-cuu-don-hang`)**:
  - Controller `WbhOrderTrackingController` cho phép khách tra cứu tiến độ đơn hàng chỉ với **Mã đơn hàng** + **Số điện thoại nhận hàng** mà không cần tạo/đăng nhập tài khoản.
  - Thuật toán chuẩn hóa số điện thoại, đối soát 9 chữ số cuối linh hoạt với mọi đầu số (`0...`, `+84...`, dấu chấm).
  - Thuật toán che số điện thoại bảo vệ quyền riêng tư người mua (`098***4321`).
  - Giao diện trực quan hiển thị timeline 4 bước (*Đặt hàng thành công ➔ Đã xác nhận & thanh toán ➔ Đang vận chuyển bưu cục ➔ Đã giao hàng thành công*), mã vận đơn bưu tá, bảng tóm tắt sản phẩm, tổng thanh toán và nút CSKH 1 chạm.
- `[NEW]` **Xây Dựng Bộ 4 Trang Chính Sách TMĐT Chuẩn Pháp Lý Việt Nam**:
  - `policy_return_page` (`/chinh-sach-doi-tra`): Quy định đổi trả 7 ngày, bắt buộc video mở hàng (unbox video) cho goods anime và đổi size 01 lần cho thời trang.
  - `policy_shipping_page` (`/chinh-sach-van-chuyen`): Bảng cước đồng giá Viettel Post/GHN, quy chuẩn bọc chống sốc/carton lạnh và chính sách *"Gom đơn / Giữ hàng tại shop (0đ)"* lưu kho 30 ngày.
  - `policy_privacy_page` (`/chinh-sach-bao-mat`): Cam kết bảo vệ dữ liệu cá nhân theo Nghị định 13/2023/NĐ-CP, không bán thông tin cho bên thứ ba.
  - `policy_terms_page` (`/dieu-khoan-dich-vu`): Quy chế hoạt động, điều khoản đặt hàng, quy định thanh toán VietQR và giải quyết tranh chấp.
- `[IMPROVE]` **Đồng Bộ Liên Kết Footer Cho Cả 2 Storefront**:
  - Cập nhật dải Footer của Web 1 (`theme_gift_store`) và Web 2 (`theme_fashion_store`), bổ sung đầy đủ liên kết Tra cứu đơn hàng và 4 trang Chính sách & Hỗ trợ.
- `[TEST]` **Nghiệm Thu Toàn Diện Bộ 10 Test Cases Độc Lập**:
  - Tạo test suite `addons/wbh_core/scripts/test_ecommerce_features_suite.py`, chạy tự động qua môi trường Odoo Registry và kiểm tra HTTP route 200 OK, kết quả **10/10 PASS**.

---

## v0.4.10 (2026-11-29)

### Lột Xác Giao Diện Web 1 Sang Hệ Kawaii Anime Blue Dành Riêng Cho Fangirls & Otaku
- `[REFACTOR]` **Tái thiết kế hệ màu chủ đạo & biến số SCSS (`theme_gift_store` `v19.0.1.8.0`)**:
  - Chuyển đổi từ hệ xanh đen tối lạnh sang bảng màu **Kawaii Anime Blue System**: Xanh anime chủ đạo `#2563EB` / `#3B82F6` (đạt WCAG AA $\ge 4.5:1$), xanh navy đậm tương phản `#1E3A8A` cho Topbar/Footer, nền mây pastel mềm `#F0F6FF` / `#F8FAFD`.
  - Bổ sung pastel accents sinh động và ngọt ngào: Sakura Pink `#F43F5E` / `#FFF1F2` cho huy hiệu giảm giá `-XX%`, Citrus Tangerine `#FB923C` cho slogan *"quýt về ngay 🍊"*, Mint `#10B981` cho trạng thái sẵn hàng.
- `[IMPROVE]` **Bo tròn ngôn ngữ thiết kế Bubble/Chibi & Cloud Shadows**:
  - Chuẩn hóa toàn bộ nút bấm, huy hiệu tag và filter badges về dạng viên thuốc bo tròn (`border-radius: 9999px`).
  - Thẻ sản phẩm và showcase bo góc mềm mại 18px-20px với bóng đổ đám mây êm ái `rgba(37, 99, 235, 0.08)`.
  - Bổ sung vi tương tác đáng yêu: Icon thẻ danh mục nhóm goods xoay nhẹ 5 độ khi hover, nút liên hệ nổi FAB ánh xanh dương dịu mắt và toast thông báo acrylic navy sang trọng.
- `[IMPROVE]` **Tinh chỉnh Micro-copy & Snippet QWeb thân thiện cho phái nữ**:
  - Điều chỉnh câu từ ấm áp, gần gũi: *"Rước bé cưng ngay ✦"*, *"Xoay 3D & Ngắm Bé Cưng Boku no Hero"*, *"Gói an toàn, chống sốc kỹ"*.

---

## v0.4.9 (2026-11-29)

### Tích Hợp Hiệu Ứng Lucian Polish (Emil Kowalski 3D Cylinder Motion & Tactile Micro-Interactions)
- `[NEW]` **Xây dựng Building Block Showcase 3D Goods Tương Tác (`s_gift_3d_showcase.xml`, `theme_gift_store` `v19.0.1.7.0`)**:
  - Tích hợp 7 sản phẩm anime goods tiêu biểu của Manh Dao Dao vào không gian hình trụ 3D khép kín theo công thức bán kính đa giác đều: $r = \frac{w}{2 \tan(\pi / n)} + 35\text{px}$.
  - Hỗ trợ thao tác kéo thả chuột / vuốt tay (pointer drag) có quán tính vật lý (momentum physics), con lăn chuột ngang nhẹ nhàng, nút xoay trước / sau và hệ thống chấm indicator định vị tức thì.
  - Tự động fallback sang layout tĩnh dạng flex scroll khi phát hiện `prefers-reduced-motion` hoặc ở chế độ Website Builder Edit Mode, không bao giờ block cuộn trang.
- `[IMPROVE]` **Nâng Cấp Phản Hồi Xúc Giác Tactile Buttons & Copy 1 Chạm Pop-Bounce (`theme_gift_store`, `wbh_payment_vietqr`)**:
  - Áp dụng lò xo `:active { transform: scale(0.96); transition-duration: 70ms; }` với đường cong bezier `(0.16, 1, 0.3, 1)` cho mọi nút bấm, thẻ và nút sao chép trên toàn bộ website.
  - Bổ sung hiệu ứng pop-bounce checkmark keyframe `@keyframes wbhPopBounce` cho các nút copy trong thanh toán VietQR và chi tiết sản phẩm.
  - Tối ưu hóa toast thông báo bo tròn dạng pill (`.wbh-gift-toast`) với nền mờ acrylic `backdrop-filter: blur(12px)` và viền sáng tinh tế.

---

## v0.4.8 (2026-11-29)

### Chuẩn Hóa Toàn Diện UI/UX Theo 5 Tiêu Chuẩn Quốc Tế & AIaC Design Polish (Anti UI Slop, ThinkUI, Taste, Emil Kowalski, Vercel A11y)
- `[NEW]` **Đóng gói kỹ năng & quy chuẩn quốc tế vào AIaC (`aiac` `v3.8.40`, `360-frontend-polish`, `360-ponytail`, `360-interaction-craft`)**:
  - Tích hợp 5 bộ tiêu chuẩn công nghiệp: Anti UI Slop (Uizze), ThinkUI Design Tokens, Taste Skill 9 House Rules (Leonxlnx), Emil Kowalski UI Engineering & 60FPS Performance, Vercel Web Design Guidelines.
  - Cập nhật tài liệu tham chiếu chi tiết tại `F:\BACKUP_LINUX\aiac\360org\plugins\360-frontend-polish\prompts\references\ui-ux-design-standards.md`.
- `[IMPROVE]` **Xóa sổ UI Slop & Wireframe Placeholders (`theme_fashion_store`)**:
  - Tạo 8 vector SVG cao cấp phong cách tối giản: `lookbook_hero.svg`, 4 SVG danh mục (`cat_shirt.svg`, `cat_trousers.svg`, `cat_dress.svg`, `cat_set.svg`), 3 SVG lookbook (`look_01.svg`, `look_02.svg`, `look_03.svg`).
  - Thay thế toàn bộ wireframe placeholder boxes và gradient trống thành hình ảnh vector chân thực.
  - Thay thế mũi tên Unicode `→` bằng biểu tượng Lucide SVG (`data-lucide="arrow-right"`).
- `[IMPROVE]` **Áp dụng Taste Skill & Emil Kowalski Tactile Physics (`theme_gift_store`, `theme_fashion_store`)**:
  - Taste Rule 1: Xóa caption lặp thừa trong `s_gift_hero.xml`.
  - Taste Rule 4: Nâng nhẹ thẻ 2px (`transform: translateY(-2px)`) và zoom ảnh 1.03x với `overflow: hidden`.
  - Emil Kowalski Rule 4: Phản hồi cơ học khi click `:active { transform: scale(0.97); }` (100ms) trên các nút và pills.
  - Emil Kowalski Rule 2: Giới hạn độ dài dòng đọc `max-width: 65ch` cho văn bản mô tả hero lead.
  - Emil Kowalski Rule 1: Áp dụng `font-variant-numeric: tabular-nums` cho số tiền và mã thanh toán trong `vietqr.scss`.
- `[FIX]` **Tuân thủ Vercel A11y Guidelines & Accessibility**:
  - Loại bỏ hoàn toàn faux button `<span class="btn">` bên trong thẻ `<a href>` trong `s_gift_featured_grid.xml`.
  - Vùng chạm mobile đạt chuẩn tối thiểu 44px x 44px (`min-height: 44px`) trên các nút bấm, ô input, bộ lọc giá và tags.
  - Đường viền lấy nét trợ năng `:focus-visible { outline: 2px solid; outline-offset: 2px; }`.
  - Bổ sung văn bản trợ giúp chuyên dụng `<div class="form-text">` thay cho placeholder bị cắt ngắn trong `checkout_vn_address_templates.xml`.
- `[TEST]` **Bộ 10 ca kiểm thử kiểm toán tiêu chuẩn UI/UX (`scripts/verify_ui_ux_standards.py`)**: Đạt 10/10 test cases PASS (100%).

---

### Triển Khai Hoàn Thiện Toàn Diện Cửa Hàng 2: Thời Trang & Lookbook (Editorial Storefront)
- `[NEW]` **Hệ thống Blog & Lookbook Web 2 (`wbh_core` `v19.0.1.5.0`, `addons/wbh_core/data/blog_data.xml`)**:
  - Hoàn thiện chuyên mục Blog `blog_fashion_store` với tên thương hiệu **`Lookbook & Xu Hướng Thời Trang`** gán riêng cho Website ID 3 (`website_fashion_store`).
  - Bổ sung 2 Thẻ phân loại chuyên ngành thời trang: `Cẩm Nang & Xu Hướng` (`tag_fashion_guide`) và `Bảng Size & Đo Đạc` (`tag_fashion_size`).
  - Nạp 4 bài viết chuyên sâu chuẩn SEO & phong cách tối giản:
    1. *Lookbook Mùa Mới: Nghệ Thuật Phối Đồ Streetwear & Oversize Tối Giản* (bảng màu trung tính, tỷ lệ trên rộng - dưới đứng form, 3 gợi ý looks mẫu).
    2. *Bảng Size Chuẩn & Hướng Dẫn Đo Thông Số Cơ Thể Khi Mua Quần Áo Online* (bảng thông số chi tiết Áo Boxy & Quần Ống Rộng, cách đo ngực, dài áo, eo, mông, dài quần).
    3. *Bí Quyết Giặt & Bảo Quản Áo Thun Cotton 100% 250gsm Không Co Rút, Xù Lông* (nhiệt độ giặt < 30°C, lộn trái, phơi ngang thân áo chống dão cổ, ủi mặt trái).
    4. *Phong Cách Thời Trang Unisex: Xu Hướng Mặc Đẹp Tự Do Của Giới Trẻ* (thời trang phi giới tính, ưu điểm form boxy tôn dáng, xây dựng tủ đồ con nhộng Capsule Wardrobe).
- `[NEW]` **Danh mục 8 sản phẩm thời trang mẫu chuẩn phong cách Editorial (`addons/wbh_core/scripts/seed_fashion_products.py`)**:
  - Nạp đồng bộ 8 dòng sản phẩm thời trang phong cách tối giản gán đích danh `website_id=3`, `wbh_store_scope='fashion'` và `is_storable=True`:
    1. `FSH-TS-001`: Áo Thun Cotton 250gsm Form Oversize Tối Giản Basic (250.000đ / so sánh 320.000đ - 8 biến thể S/M/L/XL, Đen/Trắng/Be).
    2. `FSH-JN-001`: Quần Jeans Ống Rộng Unisex Retro Vintage Wash (380.000đ / so sánh 460.000đ - 3 biến thể S/M/L, Xanh Navy/Đen).
    3. `FSH-SET-001`: Set Đồ Phối Sẵn Summer Lookbook 01 (Áo Boxy + Quần Short) (490.000đ / so sánh 600.000đ - 2 biến thể M/L, Be/Đen).
    4. `FSH-HD-001`: Áo Khoác Zip Hoodie Heavyweight Nỉ Chân Cua 400gsm (450.000đ / so sánh 550.000đ - 9 biến thể M/L/XL, Đen/Xám/Navy).
    5. `FSH-SH-001`: Áo Sơ Mi Cuban Collar Dệt Tổ Ong Thoáng Mát Form Boxy (320.000đ / so sánh 390.000đ - 9 biến thể M/L/XL, Be/Trắng/Navy).
    6. `FSH-JK-001`: Áo Khoác Gió Bomber Vintage 2 Lớp Chống Nước Nhẹ (520.000đ / so sánh 650.000đ - 9 biến thể M/L/XL, Đen/Nâu Cacao/Navy).
    7. `FSH-PA-001`: Quần Cargo Parachute Pants Ống Rộng Dây Rút Gấu Chun (390.000đ / so sánh 480.000đ - 12 biến thể S/M/L/XL, Đen/Xám/Be).
    8. `FSH-SH-002`: Quần Sweat Shorts Cotton Nỉ Chân Cua Lưng Thun Dạo Phố (220.000đ / so sánh 280.000đ - 12 biến thể S/M/L/XL, Đen/Xám/Be).
  - Tự động sinh đầy đủ 64 biến thể kết hợp Color Swatch & Size pills, thiết lập giá bán, giá so sánh gạch ngang và nạp tồn kho thực tế vào `WH/Stock`.
- `[NEW]` **Giao diện SCSS Blog & Lookbook Editorial (`theme_fashion_store` `v19.0.1.4.0`, `theme_fashion.scss`)**:
  - Định dạng `.o_wblog_index`, `.o_wblog_post_card`, `.o_wblog_post_page`, `.wbh-fashion-blog-article` chuẩn phong cách Editorial:
    - Nền giấy ngà `#F5F5F3`, thẻ card bo góc sắc nét 2px (`border-radius: 2px`), viền mỏng `#EAEAEA`, hover border màu đen than `#111111` kèm đổ bóng nhẹ.
    - Typography `Plus Jakarta Sans` & `Inter`, tỷ lệ khung hình Lookbook 3:4, hộp cẩm nang bảo quản và bảng kích thước size chuẩn xưởng may.
- `[IMPROVE]` **Chuẩn hóa Menu điều hướng tiếng Việt & Phân giải Domain độc lập**:
  - Nâng cấp `post_init_hook` (`addons/wbh_core/__init__.py`) tự động đồng bộ 5 menu chuẩn 100% tiếng Việt cho Web 2: `Trang Chủ`, `Cửa Hàng Thời Trang`, `Lookbook Editorial` (`/lookbook`), `Xu Hướng & Cẩm Nang` (`/blog`), `Liên Hệ` (`/contactus`).
  - Cấu hình domain phân giải độc lập trên Odoo Multi-Website: Web 1 (`http://localhost:1901`) và Web 2 (`http://fashion.localhost:1901`).
- `[TEST]` **Bộ 10 Test Cases kiểm thử tự động toàn diện Web 2 (`addons/wbh_core/scripts/test_web2_suite.py`)**:
  - Kiểm thử đạt 10/10 test cases PASS (100%): Trang chủ Web 2, Danh mục /shop 8 SP, Trang Lookbook độc lập, Danh sách bài viết Blog, Trang chi tiết Blog, PDP chi tiết SP, Quản lý kho hàng & Quants, Cách ly bảo mật tài khoản `specific_user_account=True`, Menu Navbar 5 mục tiếng Việt, Hồi quy cách ly 100% Web 1 Manh Dao Dao.

---

## v0.4.6 (2026-11-29)

### Kiểm Toán Toàn Diện & Chuẩn Hóa 100% Giao Diện Tiếng Việt (UI Localization & Layout Audit)
- `[FIX]` **Triệt tiêu lỗi XPath đa ngôn ngữ trên Odoo 19 (`addons/wbh_core/views/website_sale_vi_templates.xml`)**:
  - Chuyển đổi toàn bộ các biểu thức XPath tìm kiếm theo chuỗi text cố định (VD: `//p[text()='Delivery']`, `//span[text()='Add to wishlist']`) sang XPath cấu trúc ngôn ngữ trung lập (language-agnostic) như `//div[contains(@class, 'gap-4')]/div[1]//t[@t-else='']/p`, `//p[@t-if='use_delivery_as_billing and not only_services']`, khắc phục hoàn toàn lỗi `500 Internal Server Error` khi PO translation engine Odoo dịch từ trước khi kiểm tra view kế thừa.
- `[NEW]` **Việt hóa thanh điều hướng và phân trang (`portal.pager`)**:
  - Bổ sung template `wbh_pager_vi` ghi đè nhãn tooltip và `aria-label` của các nút chuyển trang thành `"Trang trước"` và `"Trang sau"`.
- `[IMPROVE]` **Chuẩn hóa thông tin chính thức Manh Dao Dao trên toàn hệ thống**:
  - Cập nhật template `wbh_contactus_vi` thay thế toàn bộ địa chỉ demo nước ngoài bằng thông tin shop thật: Chủ shop Đào Druh Sĩ Mạnh, STK Vietcombank 1044819384, hotline CSKH 098.888.3600, Fanpage và khẩu hiệu *"Tiền trao tay, quýt về ngay"*.
  - Kiểm toán và nghiệm thu trực tiếp 10/10 tuyến đường chính bằng Chrome DevTools: Navbar/Header, Giỏ hàng (`/shop/cart`), Điền địa chỉ (`/shop/address`), Xác nhận & Vận chuyển (`/shop/checkout`), Thanh toán & VietQR (`/shop/payment`, `/payment/status`), Xác nhận đơn (`/shop/confirmation`), Danh sách yêu thích (`/shop/wishlist`), Quản lý đơn hàng Portal (`/my/orders`), Liên hệ (`/contactus`) và Phân trang Pager (`portal.pager`).
  - Ghi nhận chi tiết kết quả kiểm thử vào `docs/UI_VIETNAMESE_AUDIT_FIX.md`.

---

## v0.4.5 (2026-11-29)

### Xây Dựng Hệ Thống Blog / Cẩm Nang Otaku Cho Web 1 Manh Dao Dao & Web 2 Thời Trang
- `[NEW]` **Hệ thống Blog đa website (`wbh_core` `v19.0.1.4.0`, `addons/wbh_core/data/blog_data.xml`)**:
  - Thêm phụ thuộc `website_blog` vào manifest `wbh_core`.
  - Tùy biến chuyên mục Blog mặc định `website_blog.blog_blog_1` gán đích danh cho Web 1 `Manh Dao Dao` với tên **`Góc Chia Sẻ Otaku · Cẩm Nang Anime Goods`**, subtitle cẩm nang sưu tầm doll bông và bảo quản card bo góc Boku no Hero Academia, triệt tiêu hoàn toàn chữ *"Du lịch"* mặc định của core Odoo `vi_VN`.
  - Khởi tạo chuyên mục Blog riêng cho Web 2 `Cửa Hàng Thời Trang`: **`Lookbook & Xu Hướng Thời Trang`**.
  - Thiết lập 5 Thẻ phân loại (`blog.tag`): `Búp Bê Doll`, `Card Bo Góc`, `Kinh Nghiệm Sưu Tầm`, `Quy Định Shop`, `Lookbook & Streetwear`.
  - Nạp 4 bài viết thực tế chuẩn SEO chuyên sâu cho cộng đồng Otaku:
    1. *Hướng Dẫn Tắm & Chăm Sóc Búp Bê Bông Cotton Doll 20cm Chuẩn Spa Tại Nhà*.
    2. *Thuật Ngữ Sưu Tầm Anime Goods A-Z: Df, Mddf, Keep Hàng, Cond Là Gì?*.
    3. *Bí Quyết Phân Biệt Card Bo Góc Anime Thật (Official) vs Card Giả (Fake/Fanmade)*.
    4. *Quy Định Quay Video Unbox & Chính Sách Giao Nhận Tại Manh Dao Dao*.
  - Bổ sung logic tự động cập nhật trong `post_init_hook` (`addons/wbh_core/__init__.py`) để gán đúng website và tên tiếng Việt cả trong ngữ cảnh `vi_VN` lẫn `en_US`.
- `[IMPROVE]` **Điều hướng Menu Website (`wbh_core`)**:
  - Tự động Việt hóa menu `/blog` thành **`Cẩm Nang Otaku`** trên Top Menu Web 1 (thay cho chữ Blog mặc định) và **`Lookbook & Blog`** trên Top Menu Web 2.
- `[NEW]` **Thiết kế giao diện Blog chuẩn Blue-Black Design System (`theme_gift_store` `v19.0.1.5.0`, `theme_gift.scss`)**:
  - Định dạng thẻ bài viết danh sách (`.o_wblog_index .o_wblog_post_card`): bo góc 12px, viền mảnh `#DCE4F0`, đổ bóng mềm, hiệu ứng hover nhấc nhẹ (`translateY(-4px)`).
  - Định dạng trang chi tiết bài viết (`.o_wblog_post_page`): hero cover banner màu xanh đen tương phản cao (`#0B1220`), phủ poster anime mờ sang trọng, typography đạt chuẩn WCAG AA >= 4.5:1.
  - Hỗ trợ khối bảng thuật ngữ (`table`) và callout lưu ý viền xanh/cam nổi bật cho các bài viết hướng dẫn sưu tầm.
- `[FIX]` **Sửa lỗi XPath trong template `website_sale_vi_templates.xml`**:
  - Điều chỉnh XPath `wbh_coupon_form_vi` sang `//button[@type='submit']` và `//input[@name='promo']` tương thích 100% với kiến trúc template `website_sale.coupon_form` trên Odoo 19.0 core.

---

## v0.4.4 (2026-11-29)

### Tối Ưu Hóa Cơ Sở Dữ Liệu PostgreSQL 15 Theo Chuẩn AIaC `360-pg-tuning`
- `[IMPROVE]` **Cấu hình tham số PostgreSQL 15 (`docker-compose.yml`)**:
  - `shared_buffers = 1024MB` (tăng gấp 8 lần từ 128MB mặc định, cache dữ liệu Odoo trong RAM).
  - `effective_cache_size = 4096MB` (hướng dẫn Query Planner ước lượng kích thước cache hệ điều hành).
  - `work_mem = 32MB` (tăng gấp 8 lần từ 4MB, xử lý sắp xếp `ORDER BY` và `DISTINCT` hoàn toàn trong RAM).
  - `maintenance_work_mem = 256MB` (tăng tốc độ `VACUUM`, `CREATE INDEX` và migrate module Odoo).
  - `random_page_cost = 1.1` (chuẩn hóa chi phí I/O cho ổ cứng SSD/NVMe, loại bỏ tình trạng Query Planner chuyển nhầm sang Sequential Scan).
  - `effective_io_concurrency = 200` (cho phép đọc I/O đĩa song song nhiều khối trên SSD).
  - `wal_buffers = 16MB`, `checkpoint_completion_target = 0.9`, `max_wal_size = 2GB`, `min_wal_size = 512MB` (giảm thiểu I/O spike ghi đĩa).
  - `log_min_duration_statement = 1000` (tự động ghi log chẩn đoán các câu truy vấn chạy trên 1.000ms).
- `[NEW]` **Bổ sung extension xử lý tiếng Việt (`unaccent`, `pg_trgm`)**:
  - Kích hoạt extension `unaccent` trên database `web_ban_hang_dev` phục vụ tìm kiếm tiếng Việt không dấu/có dấu trên thanh tìm kiếm sản phẩm.

---

## v0.4.3 (2026-11-28)

### Tích Hợp Ngân Hàng Giả Lập (Local Mock Bank Sandbox) Cho Kiểm Thử Thanh Toán
- `[NEW]` **Mô phỏng ngân hàng chuyển tiền trên Local (`wbh_payment_vietqr` `v19.0.1.2.0`, `scripts/*`)**:
  - Bổ sung nút bấm 1-click **`⚡ Mô phỏng chuyển tiền thành công (Test Local)`** ngay trên giao diện `/payment/status`.
  - Bổ sung endpoint backend `POST /payment/vietqr/mock_bank_transfer` kiểm tra quyền phiên truy cập, tự động xác nhận giao dịch `_set_done()` kèm mã giao dịch giả lập `MOCK_VCB_...`, gọi `_post_process()` để chuyển `sale.order` sang trạng thái `sale` (chính thức thành Đơn hàng bán) và tạo phiếu xuất kho `stock.picking` giữ chỗ tồn kho.
  - Tự động điều hướng trình duyệt sang `/shop/confirmation` qua tương tác tương tác realtime của `vietqr_checkout.js`.
  - Cung cấp 2 script CLI 1-click tiện dụng: `scripts/mock_bank_payment.py` (Python) và `scripts/mock_bank_payment.ps1` (PowerShell) để test trực tiếp từ dòng lệnh máy tính Windows/Linux mà không cần chuyển khoản tiền thật.

---

## v0.4.2 (2026-11-28)

### Cấu Hình Tài Khoản VietQR Vietcombank Chính Thức Cho Manh Dao Dao
- `[NEW]` **Thanh toán VietQR (`wbh_payment_vietqr`, `wbh_core`)**:
  - Gắn thông tin tài khoản nhận tiền chính thức của shop: Ngân hàng **Vietcombank (VCB, BIN `970436`)**, số tài khoản **`1044819384`**, tên chủ tài khoản chuẩn hóa không dấu **`DAO DRUH SI MANH`**.
  - Cổng thanh toán tự động sinh mã VietQR EMVCo / Napas 24/7 theo từng đơn hàng với số tiền chính xác và cú pháp đối soát `WBH...`.
  - Cập nhật dữ liệu mặc định trong `addons/wbh_payment_vietqr/data/payment_provider_data.xml` và script đồng bộ DB `addons/wbh_core/scripts/apply_cr_manhdaodao.py`.

---

## v0.4.1 (2026-11-28)

### Triển Khai Trọn Bộ Yêu Cầu Khách Hàng Manh Dao Dao (`CR-01` ➜ `CR-10` cho Web 1)
- `[IMPROVE]` **Lõi dữ liệu, Thuộc tính & Phí gói (`wbh_core` `v19.0.1.3.0`)**:
  - Cập nhật `website_gift_store` sang tên **`Manh Dao Dao - Boku no Hero Academia Anime Goods Shop`**, slogan **`Tiền trao tay, quýt về ngay`**, xóa `wbh_support_hotline` & `wbh_support_zalo_url`, bổ sung `wbh_support_facebook_url` (`related='wbh_fb_messenger_url', readonly=False`, gắn link chính thức `https://www.facebook.com/an.na.116565?locale=vi_VN`), cập nhật `wbh_contact_prompt = 'Cần vid check hoặc tư vấn chọn hàng?'`.
  - Bổ sung thuộc tính **`Loại goods`** (`create_variant='no_variant'`, 9 giá trị chuẩn: `CARD`, `POSTCARD (PC)`, `STANDEE`, `KEY`, `FIGURE`, `BADGE`, `CLEAR FILE`, `DOLL`, `KHÁC`), ẩn **`Mẫu Thẻ Sưu Tầm`** khỏi bộ lọc sidebar `/shop` (`controllers/shop.py` & `website_sale_vi_templates.xml`) và bỏ `,00` thập phân trên bộ lọc khoảng giá VNĐ (`rounding=1.0`, `wbh_filter_products_price_integer`, `static/src/js/wbh_price_format.js`).
  - Bổ sung `wbh_packaging_fee` (`5.000đ`) và `wbh_packaging_fee_enabled` trên `website`, sản phẩm dịch vụ nội bộ `wbh_product_packaging_fee` (`taxes_id` trống), tự đồng bộ đúng 1 dòng **`Phí gói`** `5.000đ/đơn` trên `sale.order` Web 1 khi giỏ có hàng (`models/sale_order.py`), ẩn dòng `Thuế` cũ và hiển thị rõ `Thành tiền + Phí gói + Giao hàng = Tổng` trên `/shop/cart`, `/shop/checkout`, `/shop/payment` và Backend `sale.order`.
  - Bổ sung script idempotent **`addons/wbh_core/scripts/apply_cr_manhdaodao.py`** đồng bộ DB đang chạy (website, thuộc tính, phí gói, logo/favicon vào `website`, bật view chính sách PDP, xóa cache `/web/assets/*`, tắt COD/carrier cũ, bật ĐVVC Viettel Post & VietQR) và script triển khai 1 lệnh **`scripts/deploy_linux_server.sh`**.
- `[IMPROVE]` **Nhận diện Logo mới, Bảng màu Xanh dương – Đen & UI Web 1 (`theme_gift_store` `v19.0.1.4.0`, `DESIGN.md`, `css/*`, `html/preview.html`)**:
  - Tích hợp 2 logo mới từ khách (`brand_logo_dark.jpg`, `brand_logo_light.jpg`), tách nền sạch tạo `logo_emblem_transparent.png` (512×512 RGBA), `favicon.ico` (32×32, 64×64) và `logo.png` (1323×240 RGBA kết hợp biểu tượng mèo đen + lựu đạn xanh dương bên trái và chữ `MANH DAO DAO · ANIME GOODS SHOP` bên phải).
  - Chuyển hệ màu `.wbh-store-gift` (`primary_variables.scss`, `theme_gift.scss`, `theme_gift_editor.scss`) sang **Xanh dương – Đen** (`#0B1220`/`#0F172A`, `#1D4ED8`, nền `#F4F7FB`, viền `#DCE4F0`), áp dụng chuẩn `360-frontend-polish` & 9 passes `unslop` (audit `run-impeccable-audit.ps1` & `impeccable detect` đạt `EXIT=0`).
  - Đồng bộ Topbar (`🍊 Tiền trao tay, quýt về ngay`, `Facebook CSKH`), Hero Boku no Hero (chỉ giữ CTA `Xem bộ sưu tập →` & trust badge `Gói an toàn, chống sốc kỹ`), Floating Widget & Footer (xóa sạch SĐT `0900 000 001` và Zalo), PDP (thay bằng 4 dòng quy định shop, xóa hộp gập bảo quản, tiêu đề tư vấn `Cần vid check hoặc tư vấn chọn hàng?`).
- `[NEW]` **Form `/shop/address` tối giản 3 ô + 3 cấp VN & Vận chuyển Viettel Post (`wbh_delivery_vn` `v19.0.1.1.0`)**:
  - Tối giản form địa chỉ Web 1 còn **3 ô thông tin** (`Tên fb`, `Link fb` tự sinh email kỹ thuật `@fb.wbh.local`, `Thông tin ship (Tên, sđt, địa chỉ cũ không ghi tắt)`) + giữ nguyên **3 cấp địa giới VN** (`Tỉnh/TP`, `Quận/Huyện`, `Phường/Xã`), tự gán ngầm `base.vn` và hiển thị `wbh_fb_link` & `wbh_shipping_info_note` trên form `res.partner` & `sale.order` (giữ nguyên Web 2).
  - Tắt xuất bản 2 phương thức vận chuyển cũ (`Đồng giá 30k`, `Gom đơn 0đ`) và bật duy nhất **`ĐVVC VIETTEL POST`** (`12.000đ – 20.000đ` tùy tỉnh thành/vùng miền: nội tỉnh 12k, cùng miền 15k, liên miền 20k) kèm `migrations/19.0.1.1.0/post-migrate.py`.
- `[NEW]` **Chỉ Chuyển khoản trước, QR chủ shop & Upload bill CK (`wbh_payment_vietqr` `v19.0.1.1.0`)**:
  - Bật mặc định `payment_provider_vietqr` (`state='enabled'`, `is_published=True`) & `payment_method_vietqr` (`active=True`), tắt hoàn toàn COD trên Web 1 ở cả dữ liệu và kiểm tra tương thích.
  - Bổ sung `wbh_custom_qr_image` (ảnh QR riêng của chủ shop, fallback về QR động EMVCo) và tính năng **Upload ảnh chụp màn hình chuyển khoản (`POST /payment/vietqr/upload_proof`)** ngay trên `/shop/payment` & trang xác nhận (kiểm tra session/`access_token` chống IDOR, magic bytes PNG/JPEG/WEBP `<= 5MB`, lưu `ir.attachment` gắn `sale.order` & ghi chatter bằng `markupsafe.Markup` + `escape`).

---

## v0.4.0 (2026-11-28)

### Hoàn Thiện Trọn Bộ 4 Giai Đoạn — Bộ Lọc Động 100%, Tư Vấn 3 Kênh, Thanh Toán VietQR & Vận Chuyển VN
- `[NEW]` **Giai đoạn 1–3 Backend (`wbh_core` `v19.0.1.2.0`)**:
  - Bổ sung `wbh_discount_percent` + `wbh_has_discount` trên `product.template`, gộp album ảnh `product_template_image_ids`, `product_tag_ids` và `compare_list_price` vào tab Thông tin chung, thêm view sửa nhanh `<list editable="bottom">` và bộ lọc `Đang giảm giá`.
  - Mở rộng `product.tag` (`wbh_show_in_filter`, `wbh_filter_group`, `wbh_badge_hex`), thêm model `wbh.price.range` (`data/wbh_filter_data.xml` `noupdate="1"`) và controller `WbhWebsiteSale` (`controllers/shop.py`) lọc động kết hợp 100% (`tags`, `attrib`/`attribute_values`, `min_price`/`max_price`, `category`, `search`, `wbh_on_sale=1`), tự ẩn hoàn toàn mọi tiêu chí có `count == 0`.
  - Mở rộng model `website` (`wbh_fb_messenger_url`, `wbh_livechat_enabled`, `wbh_contact_prompt`) phục vụ cấu hình động 3 kênh tư vấn.
- `[NEW]` **Giai đoạn 1–3 Storefront (`theme_gift_store` & `theme_fashion_store` `v19.0.1.3.0`)**:
  - Hiển thị giá gốc gạch ngang `compare_list_price` (chống trùng core) + huy hiệu `-XX%` trên thẻ `/shop` và PDP.
  - Hiển thị bảng bộ lọc động từ `wbh_filter_ctx` trên Sidebar & Offcanvas Mobile (`>= 44px` + badge đếm), dải Active Filter Chips (`×` & `Xóa tất cả`) và tối đa 2 nhãn động trên thẻ sản phẩm.
  - Thêm Hộp tư vấn 3 kênh trên PDP & `/shop/cart` (`Chat tại Web`, `Nhắn Facebook`, `Nhắn Zalo`, `Chép tên & link SP`) cùng Widget Liên hệ nổi 3 trong 1 (`bottom: 88px` không đè `#o_footer_scrolltop_wrapper` và sticky mobile bar).
- `[IMPROVE]` **Tinh chỉnh Micro-UI sau kiểm định live (`theme_gift_store` & `theme_fashion_store`)**: Xuống dòng tự nhiên nhãn khoảng giá ở sidebar desktop (hết cắt `...`), bọc dòng thoáng cụm giá bán + giá gạch + `-XX%` trên lưới 2 cột mobile `390px`, ẩn nút `Bộ lọc` mobile trên desktop `>= 992px`, nâng nút sticky mobile lên `44px` và tăng tương phản placeholder tìm kiếm `/shop`.
- `[NEW]` **Giai đoạn 4 Thanh toán (`wbh_payment_vietqr` `v19.0.1.0.0`, `LGPL-3`)**:
  - Sinh mã QR VietQR chuẩn EMVCo / Napas 247 (`CRC16-CCITT 0x1021`) offline qua `ir.actions.report.barcode`, tích hợp Webhook SePay Free (`POST /payment/vietqr/webhook/sepay`, xác thực `hmac.compare_digest`, idempotent) & adapter PayOS/Casso, API polling trạng thái giao dịch `/payment/vietqr/status/<reference>`, thẻ QR chuẩn `DESIGN.md` và quy tắc bật/tắt COD & gợi ý đặt cọc.
- `[NEW]` **Giai đoạn 4 Vận chuyển (`wbh_delivery_vn` `v19.0.1.0.0`, `LGPL-3`)**:
  - Xây dựng địa giới hành chính Việt Nam 3 cấp (`wbh.vn.province`, `wbh.vn.district`, `wbh.vn.ward`) kèm API cascade trên checkout `/shop/address`, 3 phương thức vận chuyển (`Đồng giá 30.000đ — Freeship từ 300.000đ`, `Gom đơn / Giữ hàng tại shop — 0đ ship`, `Giao Hàng Nhanh (GHN)` Sandbox/Prod kèm fallback và hook GHTK/VTP) cùng theo dõi mã vận đơn & nhãn Gom đơn trên Portal `/my/orders/<id>`.

---

## v0.3.14 (2026-11-28)

### Vá Selector `footer.o_footer` Nút Cuộn Đầu Trang & Chống Tràn Ngang PDP Mobile
- `[FIX]` **Hiển thị trọn vẹn nút cuộn đầu trang `#o_footer_scrolltop_wrapper`** (`theme_gift_store` & `theme_fashion_store` `v19.0.1.2.2`): Đổi selector từ `#footer.o_footer` sang `footer.o_footer, #bottom.o_footer` khớp ID thật của Odoo 19 để `height: auto !important; min-height: 3.5rem` có hiệu lực.
- `[FIX]` **Chống tràn ngang PDP mobile**: Bổ sung `overflow-x: clip` trên `.wbh-store-gift` / `.wbh-store-fashion` và `table-layout: fixed` trên `#product_full_spec table`.

---

## v0.3.13 (2026-11-28)

### Hoàn Thiện Sau Kiểm Định Live — Sửa `select.form-select`, Toolbar Mobile `/shop`, Bỏ `+1 555` & Việt Hóa 100% PDP
- `[FIX]` **Việt hóa triệt để các nhãn core trên Trang chi tiết & Breadcrumb** (`wbh_core` `v19.0.1.1.3`): Thêm `views/website_sale_vi_templates.xml` chuyển `All products` ➜ `Tất cả sản phẩm`, `Add to cart` ➜ `Thêm vào giỏ hàng`, `Add to compare` ➜ `So sánh sản phẩm`.
- `[FIX]` **Gỡ bỏ `+1 555-555-5556` và nút `Contact Us` thừa** (`theme_gift_store` `v19.0.1.2.1`, `theme_fashion_store` `v19.0.1.2.1`): Tắt `website.header_text_element` và `website.header_call_to_action` trong `presets.xml` và `theme.utils`.
- `[FIX]` **Sửa tận gốc `select.form-select.css_attribute_select` double-caret & tràn `416px` mobile**: Ghi đè selector đặc hiệu cao của Odoo `product_configurator.scss` bằng SVG chevron chuẩn duy nhất + `max-width: 100% !important`.
- `[FIX]` **Tối ưu Mobile `390x844`**: Bọc toolbar `/shop` thành 2 hàng (thanh tìm kiếm đủ rộng, không cắt nút `Bộ lọc`), bật hiển thị nút Wishlist trên mobile, ẩn chắc `.wbh-gift-topbar__tagline` ở `< 576px` và mở chiều cao `#o_footer_scrolltop_wrapper` hết bị che nửa dưới.

---

## v0.3.12 (2026-11-28)

### Unslop 9 Passes — Khử "Mùi AI" & Sửa Triệt Để Lỗi UI/UX Trên Storefront Live (`theme_gift_store` & `theme_fashion_store` `v19.0.1.2.0`)
- `[NEW]` **Tích hợp chính thức skill `heydamir/unslop` (`CC-BY-4.0`)** vào plugin AIaC `360-frontend-polish` (`v1.1.0`) tại `F:\BACKUP_LINUX\aiac\360org\plugins\360-frontend-polish\prompts\references\unslop\`.
- `[FIX]` **Gỡ bỏ bẫy GSAP `opacity: 0` trên toàn trang chủ và `/shop`**: Thay thế cơ chế ẩn thẻ trước khi cuộn (`ScrollTrigger.batch`) bằng hiển thị tức thì `opacity: 1` (chỉ trượt nhẹ `y: 10px -> 0` trên gallery hero), tránh mất/mờ sản phẩm khi tải hoặc cuộn nhanh.
- `[IMPROVE]` **Thay 100% khung pastel icon "AI slop" bằng ảnh sản phẩm thật**: Hero & Lưới nổi bật của Web 1 dùng trực tiếp ảnh chụp thật (`bakugo_doll_fullset.jpg`, `todoroki_goods_collection.jpg`, `bakugo_doll_body.jpg`, `bakugo_poster.jpg`), sửa lỗi chính tả `"bông bông"` và căn chỉnh câu chữ đúng ngành Anime Goods trên nền Warm Paper (`#F7F4EE`).
- `[FIX]` **Khắc phục triệt để layout `/shop` & PDP**:
  - Ẩn đoạn `.oe_subdescription` dài 8–12 dòng trên thẻ `/shop` giúp card đều tăm tắp trên cả desktop và mobile 2 cột.
  - Vá lỗi `<select class="form-select">` bị lặp 2 mũi tên (`double-caret`) và cắt dọc chữ ở bộ lọc sidebar + trang chi tiết.
  - Chuẩn hóa căn giữa dọc (`inline-flex`) cho mọi nút bấm, bọc nền trắng mờ cho nút Wishlist & mũi tên slider PDP, cố định topbar 1 hàng trên mobile `390px` và nới rộng ô tìm kiếm `/shop`.

---

## v0.3.11 (2026-11-27)

### Chuẩn Hóa Tiền Tệ `VNĐ (₫)` & Đưa 15 Sản Phẩm Thật Anime Goods Lên Đầu Trang 1 `/shop`
- `[FIX]` **Chuyển đơn vị tiền tệ hiển thị trên `/shop` từ `$ USD` sang `₫ VNĐ`** (`wbh_core` `v19.0.1.1.2`): Kích hoạt `base.VND` (`active=True`, `position='after'`, `rounding=1.0`), cập nhật `res.company` và `product.pricelist` dùng chung cho cả 2 website sang `VNĐ (₫)`.
- `[IMPROVE]` **Dọn sạch rác & tối ưu thứ tự hiển thị `/shop`** trong `addons/wbh_core/scripts/import_fb_products.py`:
  - Xóa/lưu trữ toàn bộ sản phẩm test rác (`T1`), ẩn sản phẩm dịch vụ (`Standard delivery`, `Gift Card`, `Top-up eWallet`) và sản phẩm mẫu chưa có ảnh khỏi `/shop`.
  - Cô lập đúng sản phẩm Thời trang sang Web 2 (`website_fashion_store`), tránh rò sang Web 1.
  - Sắp xếp `website_sequence` (`10..150`) đưa toàn bộ **10 lô sản phẩm Facebook Manh Dao Dao (`MDD-FB-001`..`MDD-FB-010`)** và **5 sản phẩm MHA chủ lực** lên ngay đầu Trang 1 `/shop`.

---

## v0.3.10 (2026-11-27)

### Hỗ Trợ Public Website Máy Ở Nhà Qua Cloudflare Tunnel & Domain Miễn Phí
- `[NEW]` **Bổ sung dịch vụ `cloudflared` (Docker Compose `profiles: ["tunnel"]`)** vào `docker-compose.yml` và các biến mẫu (`COMPOSE_PROFILES`, `CLOUDFLARED_IMAGE`, `CLOUDFLARE_TUNNEL_TOKEN`) vào `.env.example` để public website ra Internet có HTTPS xanh miễn phí mà không cần mở port modem/router.
- `[NEW]` **Bổ sung Mục 5 trong `docs/THONG_TIN_WEBSITE.md`**: Hướng dẫn đăng ký domain miễn phí `manhdaodao.*`, cấu hình Cloudflare Tunnel (kèm `web.base.url.freeze`) và phương án bật nhanh Tailscale Funnel.

---

## v0.3.9 (2026-11-27)

### Đồng Bộ Bộ 10 Sản Phẩm & 49 Ảnh Thật Facebook `Manh Dao Dao` (`MDD-FB-001` ➜ `MDD-FB-010`)
- `[NEW]` **Bộ dữ liệu & hình ảnh sản phẩm thật** trong `wbh_core` (`v19.0.1.1.1`):
  - `addons/wbh_core/data/fb_manhdaodao_products.json` & `fb_manhdaodao_products.csv`: 10 lô sản phẩm Anime Goods (*My Hero Academia*), tổng **37 biến thể**, kèm giá tham khảo, điểm nổi bật, lưu ý unbox và thuộc tính `no_variant` (*Bộ Phim (Anime)*, *Nhân Vật (Bias)*).
  - `addons/wbh_core/static/src/img/fb_manhdaodao/*.jpg`: **49 ảnh thật** (`3,28 MB`) cho ảnh đại diện và gallery chi tiết từng sản phẩm.
  - `addons/wbh_core/scripts/import_fb_products.py`: Script nạp idempotent chuẩn Odoo 19.0 Community (hỗ trợ cả `odoo shell` và chạy trực tiếp `python3`).
- `[IMPROVE]` Cập nhật bảng sản phẩm và tiến độ thực tế trong `docs/THONG_TIN_WEBSITE.md`, `docs/ROADMAP_TIEN_DO.md` và `README.md`, đồng thời nạp live toàn bộ 10 sản phẩm lên Local Server `http://100.64.56.52:1901`.

---

## v0.3.8 (2026-11-27)

### Đồng Bộ Skill `360-frontend-polish`, Bộ Repo MochiStudio & Nâng Cấp Live (`100.64.56.52:1901`)
- `[IMPROVE]` **Đăng ký và ràng buộc skill `360-frontend-polish`** (`GSAP 3.15.1`, `Lucide 1.82.0`, `Impeccable`, `Front-End Checklist`, `UI UX Pro Max`) vào `F:\BACKUP_LINUX\aiac\CLAUDE.md`, `.claude/settings.local.json`, `.claude/CLAUDE.md`, `AGENTS.md` và lộ trình 4 giai đoạn trong `docs/ROADMAP_TIEN_DO.md` (nâng Giai đoạn 1 lên **~90%**).
- `[IMPROVE]` Nâng cấp live 3 module (`wbh_core`, `theme_gift_store`, `theme_fashion_store` `v19.0.1.1.0`) trên Local Server `100.64.56.52:1901` và kiểm định `Impeccable` trực tiếp trên HTML live.

---

## v0.3.7 (2026-11-27)

### Chuẩn Hóa Lộ Trình 4 Giai Đoạn & Bảng Theo Dõi Tiến Độ (`docs/ROADMAP_TIEN_DO.md`)
- `[NEW]` **Khởi tạo `docs/ROADMAP_TIEN_DO.md`**: Đặc tả chi tiết kèm checklist `[x]` / `[ ]` và `%` tiến độ cho 4 giai đoạn:
  1. **Giai đoạn 1 (`~85%`)**: Website & Quản trị Sản phẩm CRUD đầy đủ (*Thêm · Xem · Sửa · Xóa/Lưu trữ*).
  2. **Giai đoạn 2 (`~25%`)**: Bộ lọc động 100% (**Cấm Hardcode**) theo *Khoảng giá*, *Nhân vật & Bộ Anime* (`no_variant`), *Phân loại Doll/Goods Off* và *Nhãn ưu đãi/giảm giá động* (`product.tag`).
  3. **Giai đoạn 3 (`~20%`)**: Tương tác & tư vấn chốt đơn **3 kênh** (*Chat Web trực tiếp · Facebook Messenger · Zalo*) cấu hình động.
  4. **Giai đoạn 4 (`0%`)**: Thanh toán (`wbh_payment_vietqr`) & Vận chuyển (`wbh_delivery_vn` — đồng giá/Freeship/gom đơn + GHN/GHTK).
- `[IMPROVE]` Đồng bộ lộ trình 4 giai đoạn và liên kết repo `https://github.com/MATan1808/Na_website.git` vào `README.md`, `AGENTS.md`, `.claude/CLAUDE.md` và `docs/THONG_TIN_WEBSITE.md`.

---

## v0.3.6 (2026-11-27)

### Nâng Cấp UI/UX, Motion & Hệ Thống Icon Chuẩn MochiStudio (`GSAP` + `Lucide` + `Impeccable` + `Front-End Checklist`)
- `[NEW]` **Đóng gói plugin AIaC `360-frontend-polish`** tại `F:\BACKUP_LINUX\aiac\360org\plugins\360-frontend-polish\` (kèm junction `~/.claude/skills/360-frontend-polish`), hợp nhất quy chuẩn của `impeccable`, `Front-End-Checklist`, `ui-ux-pro-max-skill`, `GSAP` và `Lucide`.
- `[NEW]` **Self-hosted `GSAP v3.15.1` (kèm `ScrollTrigger`) & `Lucide v1.82.0`** trong `addons/wbh_core/static/lib/` (`wbh_core` `v19.0.1.1.0`), nạp qua `web.assets_frontend` không phụ thuộc CDN bên ngoài.
- `[IMPROVE]` **Nâng cấp `theme_gift_store` (`v19.0.1.1.0`) & `theme_fashion_store` (`v19.0.1.1.0`)**:
  - Bổ sung `theme_gift_motion.js` và `theme_fashion_motion.js` với 3 chốt bảo vệ: cô lập Multi-Website, an toàn khi chỉnh sửa trong Website Builder, và tuân thủ `prefers-reduced-motion`.
  - Nâng cấp toàn bộ icon storefront sang **Lucide SVG** đồng bộ theo cá tính thương hiệu (`stroke-width: 1.9` cho Web 1, `1.5` cho Web 2).
  - Khắc phục các lỗi do `npx impeccable detect` phát hiện: nâng tương phản topbar/CTA đạt WCAG AA (`>= 4.5:1`), gỡ bỏ `side-tab`, thay inline `onclick=` / `style=` bằng `data-wbh-trigger-cart` + `IntersectionObserver`, bổ sung `:focus-visible`, `preconnect` Google Fonts, `<meta name="theme-color">` và hover scale `1.04` chuẩn `DESIGN.md`.
- `[IMPROVE]` **Cập nhật `html/preview.html`, `css/system.css` và `DESIGN.md`**: Nhúng trực tiếp Lucide + GSAP chạy offline ngay khi mở file xem trước.

---

## v0.3.5 (2026-11-27)

### Khắc Phục Lặp 2 Footer, Nút Cuộn Đầu Trang Bị Che & Chuẩn Hóa Bản Quyền
- `[FIX]` **Triệt tiêu lỗi lặp 2 footer** (`theme_gift_store` `v19.0.1.0.2`, `theme_fashion_store` `v19.0.1.0.1`): Tắt `website.footer_custom` (`active=False` trong `presets.xml` và `disable_view` trong `theme.utils`) để không hiển thị khối footer tiếng Anh mẫu của Odoo phía trên footer thương hiệu.
- `[FIX]` **Sửa nút cuộn tròn `#o_footer_scrolltop_wrapper` bị che khuất nửa dưới trên mobile**: Đưa `.wbh-gift-footer-band` và `.wbh-fashion-footer-band` lên trước `//div[@id='footer']` và nâng `z-index: 10` kèm khoảng đệm `padding-top: 1.75rem` cho `.o_footer_copyright > .container`.
- `[IMPROVE]` Thay thế chuỗi bản quyền mẫu `Copyright © Company name` bằng `Bản quyền © <website.name>` tự động theo từng website.

---

## v0.3.4 (2026-11-27)

### Nhận Diện Thương Hiệu Manh Dao Dao, Chuẩn Hóa Docker Named Volumes & Vá Quyền Tồn Kho `/shop`
- `[NEW]` **Bộ nhận diện thương hiệu Manh Dao Dao Anime Goods Shop** trong `addons/theme_gift_store/static/src/img/`:
  - `logo.png` (`1020x280` px RGBA): Logo ngang chuẩn eCommerce tách sạch nền caro, kết hợp mascot Anime & lựu đạn/tia nổ cùng typography `MANH DAO DAO — ANIME GOODS SHOP`.
  - `logo_emblem_transparent.png` (`931x945` px RGBA): Bản tròn nguyên bản tách nền trong suốt 100% dùng cho OpenGraph/chia sẻ MXH.
  - `favicon.ico` (`32x32` & `64x64` px): Icon cận cảnh nhân vật sắc nét trên tab trình duyệt.
- `[IMPROVE]` **Tối ưu CSS Logo Navbar** trong `addons/theme_gift_store/static/src/scss/theme_gift.scss`: Nâng chiều cao logo lên `60px` trên desktop (`48px` khi cuộn, `46px` trên mobile) bọc chặt trong `.wbh-store-gift`.
- `[FIX]` **Sửa tận gốc lỗi `403 Forbidden` khi khách vãng lai xem `/shop`**: Bổ sung `compute_sudo=True` cho trường `wbh_is_low_stock` trong `wbh_core` (`v19.0.1.0.1`) và đọc `product.sudo().qty_available` trong `theme_gift_store` (`v19.0.1.0.1`), không cần mở quyền đọc trực tiếp `stock.move`/`stock.warehouse`.
- `[IMPROVE]` **Chuẩn hóa Docker Named Volumes** trong `docker-compose.yml`: Chuyển `filestore` và `sessions` sang `web_ban_hang_filestore` và `web_ban_hang_sessions` để tương thích mọi filesystem trên Linux Local Server (kể cả ổ đĩa mount NTFS/FUSE) và Windows.

---

## v0.3.3 (2026-11-27)

### Design System & Nạp Bộ Sản Phẩm Anime Goods & Búp Bê Cotton Doll 20cm
- `[NEW]` **Hệ Thống Thiết Kế Chuẩn**: Tạo `DESIGN.md`, `css/variables.css`, `css/system.css` và trang xem trước trực quan `html/preview.html`.
- `[NEW]` **Nạp Dòng Sản Phẩm Anime Goods & Cotton Doll 20cm Thực Tế**:
  - `Doll Bông Cotton Doll 20cm Bakugo Katsuki (Tóc Xù Kèm Outfit Sporty)`: Biến thể Fullset 380k, Body trần thêu sầu riêng 280k, Outfit rời 120k.
  - `Bộ Sưu Tập Card Bo Góc & Photocards Todoroki Shoto`: Card thường 20k - 40k, Hologram bạc hiếm 85k, Set 2 card kèm khung 120k.
  - `Huy Hiệu Kim Loại Can Badge Todoroki Shoto 58mm`: Phủ kim tuyến / dạ quang (20k - 40k).
  - `Mochi Kororin Bông Tròn Todoroki Shoto 10cm`: Nuigurumi ú mini treo balo (130k).
  - `Tranh Ký Shikishi Viền Vàng Bakugo Katsuki`: Awakening Explosion Special (65k).
- `[IMPROVE]` Cập nhật thanh danh mục và Hero Banner trang chủ Web 1 dẫn trực tiếp vào bộ sưu tập Anime Doll & Goods.

---

## v0.3.2 (2026-11-27)

### Mở Rộng Ứng Dụng E-Commerce & Chăm Sóc Khách Hàng Odoo 19.0
- `[NEW]` **Cài đặt mở rộng 5 cụm module nghiệp vụ đắc lực**:
  - `loyalty` & `website_sale_loyalty`: Quản lý chương trình khuyến mãi, tạo mã giảm giá voucher (`VOUCHER50K`, `FREESHIP`), thẻ quà tặng, tích điểm thành viên và áp dụng trực tiếp trong giỏ hàng web.
  - `im_livechat` & `website_livechat`: Khung chat trực tuyến nổi góc màn hình hỗ trợ tư vấn tức thời khách chọn quà tặng và chọn size quần áo.
  - `purchase`: Quản lý đơn mua hàng, theo dõi đơn nhập hàng và công nợ với xưởng sản xuất gấu bông, móc khóa và thời trang.
  - `website_blog`: Chuyên mục Blog tin tức, cẩm nang phối đồ và gợi ý quà tặng chuẩn SEO.
  - `mass_mailing`: Tiếp thị Email tự động, gửi email chăm sóc khách hàng và nhắc giỏ hàng bỏ quên.
  - `crm`: Quản lý khách hàng tiềm năng và chuyển đổi cơ hội kinh doanh.
- `[IMPROVE]` Khởi tạo sẵn 11 sản phẩm mẫu đa dạng có đầy đủ thuộc tính biến thể Màu sắc (Color Swatch) và Size trên cả 2 website.

---

## v0.3.0 (2026-11-26)

### Hoàn Tất `/build` & Cổng `/code-review` Vòng 2 — Milestone 1 (Catalog-First)
Toàn bộ **49 file mới** của Milestone 1 đã vượt qua **100% cổng `/code-review`** (`py_compile` 15/15 PASS, `ET.parse` 23/23 PASS, 100% **Odoo 19.0 Community `LGPL-3`**, 0% phụ thuộc Enterprise, 0% anti-pattern, cô lập tuyệt đối Multi-Website, đủ 7/7 extension slots cho Milestone 2 & 3, sạch secret):

- `[NEW]` **Hạ tầng Docker di động (3 file)**:
  - `F:\BACKUP_LINUX\web_ban_hang\docker-compose.yml`: 2 dịch vụ `db` (`postgres:15-bookworm`) + `odoo` (`odoo:19.0`), tên container `${CLIENT_NAME:-web-ban-hang}-db`/`-app`, healthcheck đầy đủ, bind `127.0.0.1:51901:5432`, mount tương đối `./addons`, `./config/odoo.conf:ro`, `./data/filestore`, `./data/sessions`, volume `web_ban_hang_pgdata` và network cô lập `web_ban_hang_net`.
  - `F:\BACKUP_LINUX\web_ban_hang\.env.example`: đủ 11/11 biến môi trường (`CLIENT_NAME`, `ODOO_IMAGE`, `POSTGRES_IMAGE`, `ODOO_PORT=1901`, `LONGPOLLING_PORT=7089`, `DB_PORT=51901`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `ODOO_MASTER_PASSWORD`, `DB_NAME`, `DB_FILTER`), 100% placeholder sạch secret.
  - `F:\BACKUP_LINUX\web_ban_hang\config\odoo.conf`: đủ 13/13 tùy chọn `[options]` chuẩn Odoo 19.0, định dạng LF-only tương thích cả Windows Docker Desktop (WSL2) và Linux Local Server.
- `[NEW]` **Module `addons/wbh_core/` (`v19.0.1.0.0`, 15 file, `LGPL-3`)**:
  - Khởi tạo 2 Website độc lập (`website_gift_store`, `website_fashion_store`) với `specific_user_account=True` tách riêng tài khoản khách hàng.
  - Mở rộng `website` và `product.template` chuẩn Odoo 19.0 (`models.Constraint`, `models.Index`, `@api.model_create_multi`, `odoo.fields.Command`), tự động đồng bộ `website_id` theo `wbh_store_scope` và lọc sản phẩm sắp hết hàng.
  - Phân quyền chuẩn Odoo 19.0 dùng `res.groups.privilege` (`res_groups_privilege_wbh`), `security/ir.model.access.csv`, `ir.rule` cô lập Public/Portal theo website & công ty (kèm `uninstall_hook` khôi phục rule gốc an toàn).
  - Dữ liệu mẫu `noupdate="1"` gồm cây danh mục cho 2 cửa hàng và bộ 7 thuộc tính biến thể chuẩn; bộ views backend tối ưu upload sản phẩm nhanh, menu *2 Cửa Hàng (WBH)* và bộ unit test `tests/test_wbh_core.py`.
- `[NEW]` **Module `addons/theme_gift_store/` (`v19.0.1.0.0`, 16 file, `LGPL-3`, Upgrade-Safe Odoo 19.0)**:
  - Cô lập tuyệt đối Multi-Website bằng class `.wbh-store-gift` và điều kiện `website.wbh_store_type == 'gift'` (không ghi đè sang Web 2).
  - Bảng màu ấm `$o-color-1..5`, font tiếng Việt `Be Vietnam Pro` / `Quicksand`, khai báo asset bundles chuẩn Odoo 19.0 (`web._assets_primary_variables`, `web.assets_frontend`, `website.assets_wysiwyg`).
  - `data/presets.xml` (`noupdate="1"`) tự động gán `theme_id` & tỷ lệ ảnh `1_1`, kích hoạt tự động `_theme_load` / `theme.utils._theme_gift_store_post_copy` cho Web 1; trang chủ & 3 Building Blocks kéo-thả (`s_gift_hero`, `s_gift_occasion_bar`, `s_gift_featured_grid`), trang Shop/Product tối ưu mobile và đủ 3 extension slots (`wbh_gift_options_slot`, `wbh_gift_size_compare_slot`, `wbh_flash_sale_banner_slot`).
- `[NEW]` **Module `addons/theme_fashion_store/` (`v19.0.1.0.0`, 15 file, `LGPL-3`, Upgrade-Safe Odoo 19.0)**:
  - Cô lập tuyệt đối Multi-Website bằng class `.wbh-store-fashion` và điều kiện `website.wbh_store_type == 'fashion'` (không ghi đè sang Web 1).
  - Bảng màu tối giản Editorial `$o-color-1..5`, font tiếng Việt `Plus Jakarta Sans` / `Inter`, khai báo asset bundles chuẩn Odoo 19.0 (`web._assets_primary_variables`, `web.assets_frontend`, `website.assets_wysiwyg`).
  - `data/presets.xml` (`noupdate="1"`) tự động gán `theme_id` & `_theme_load` cho Web 2; trang chủ & 3 Building Blocks kéo-thả (`s_fashion_lookbook_hero`, `s_fashion_category_strip`, `s_fashion_editorial_grid`), trang Shop/Product khung ảnh dọc `3:4`, Color Swatch, Size pills dễ chạm mobile và đủ 4 extension slots (`wbh_fashion_size_advisor_slot`, `wbh_fashion_video_gallery_slot`, `wbh_fashion_shop_the_look_slot`, `wbh_flash_sale_banner_slot`).
- `[IMPROVE]` Đồng bộ Pre-Ship tài liệu khung AIaC (`README.md`, `AGENTS.md`, `.claude/CLAUDE.md`, `docs/CHANGELOGS.md`) và chuẩn hóa tên asset bundle editor từ `web_editor.assets_wysiwyg` sang `website.assets_wysiwyg` đúng thực tế mã nguồn Odoo 19.0.

---

## v0.2.0 (2026-11-25)

### Chốt 5 Quyết Định Kiến Trúc, Lộ Trình Catalog-First & Hoàn Tất Bộ Tài Liệu `/spec` Milestone 1
- `[IMPROVE]` Chốt toàn bộ 5 quyết định kiến trúc & vận hành cùng Sếp:
  1. **100% Odoo 19.0 Community (`LGPL-3`, miễn phí vĩnh viễn)** — cấm tuyệt đối phụ thuộc bất kỳ module Enterprise (`*_enterprise`, `account_accountant`...) nào.
  2. **Tách riêng hoàn toàn Tài khoản khách hàng & Tích điểm Loyalty theo từng thương hiệu** (`specific_user_account=True`, tách chương trình Loyalty theo `website_id`).
  3. **Thanh toán & Vận chuyển VN ưu tiên miễn phí, lâu dài**: VietQR tự sinh chuẩn **EMVCo / Napas 247** offline ngay trong Odoo + Adapter Webhook **SePay Free** (mở rộng PayOS/Casso); Vận chuyển Ship nội bộ/Đồng giá + ưu tiên **GHN** trước (API miễn phí 100%, có Sandbox), mở rộng GHTK & Viettel Post.
  4. **Hạ tầng Docker di động 100% trong repo Git**: chạy tạm trên máy Windows hiện tại (data trên ổ `F:\`), sẵn sàng chuyển sang Local Server ở nhà qua `git pull` + `docker compose up -d` + restore DB/filestore.
  5. **Lộ trình 3 Milestone theo hướng Catalog-First**: **Milestone 1** (Docker di động + `wbh_core` + `theme_gift_store` + `theme_fashion_store` để Sếp đăng nhập và up sản phẩm trước) ➜ **Milestone 2** (`wbh_gift_store` + `wbh_fashion_store`) ➜ **Milestone 3** (`wbh_payment_vietqr` + `wbh_delivery_vn` + Loyalty tách riêng & Flash Sale).
- `[NEW]` Tạo mới `F:\BACKUP_LINUX\web_ban_hang\docs\CONTEXT.md` (v1.0): bảng thuật ngữ nghiệp vụ (Domain Glossary) chuẩn `360-odoo`.
- `[NEW]` Tạo mới `F:\BACKUP_LINUX\web_ban_hang\docs\SPEC.md` (v1.0): đặc tả kỹ thuật chi tiết Milestone 1 sẵn sàng để `/build` ngay (cấu trúc Docker di động, `wbh_core` 100% Community, `theme_gift_store` & `theme_fashion_store` chuẩn Upgrade-Safe Odoo 19.0, cùng extension points cho Milestone 2 & 3).
- `[NEW]` Tạo mới `F:\BACKUP_LINUX\web_ban_hang\docs\DEPLOY_GUIDE.md` (v1.0): hướng dẫn cài đặt & chạy Docker tạm trên Windows (dọn WSL `VCloudOdoo19`, chuyển disk image sang ổ `F:\`), hướng dẫn nhanh Sếp đăng nhập và up sản phẩm lên Web 1 & Web 2, cùng quy trình chuyển môi trường sang Local Server tuân thủ Zero-Bypass Promotion Pipeline.
- `[IMPROVE]` Cập nhật đồng bộ `F:\BACKUP_LINUX\web_ban_hang\docs\IDEA.md` (v1.2), `F:\BACKUP_LINUX\web_ban_hang\docs\ARCH.md` (v1.1) và `F:\BACKUP_LINUX\web_ban_hang\docs\REQUIREMENTS.md` (v1.1) theo 5 quyết định chốt và lộ trình 3 Milestone.
- `[REFACTOR]` Cập nhật `F:\BACKUP_LINUX\web_ban_hang\.gitignore` từ mẫu Node/Next.js sang chuẩn **Odoo 19.0 / Python / Docker** (ignore `.env`, `data/`, `logs/`, `*.dump`, `*.sql`, `__pycache__/`, `.venv/`...; **KHÔNG ignore** `.claude/` và `.env.example`).
- `[IMPROVE]` Cập nhật đồng bộ khung AIaC: `F:\BACKUP_LINUX\web_ban_hang\README.md`, `F:\BACKUP_LINUX\web_ban_hang\AGENTS.md`, `F:\BACKUP_LINUX\web_ban_hang\.claude\CLAUDE.md` và `F:\BACKUP_LINUX\web_ban_hang\.claude\settings.local.json`.

---

## v0.1.0 (2026-11-25)

### Khởi tạo khung chuẩn AIaC 3.0 & Chốt kiến trúc thuần Odoo 19.0 Multi-Website
- `[NEW]` Hoàn tất khảo sát thực tế hạ tầng máy chủ cục bộ Windows và kho Docker Odoo sẵn có tại `F:\BACKUP_LINUX\save\dev_env\19.0\` (Odoo `19.0`, Python `3.12`, OWL `2.8.4`, Bootstrap `5.3.3`, **1.474 modules** Community + Enterprise, PostgreSQL `15` với image `360ai/postgres:15-ai` kèm `pgvector`).
- `[IMPROVE]` Cập nhật tài liệu ý tưởng `F:\BACKUP_LINUX\web_ban_hang\docs\IDEA.md` (v1.1): bổ sung Quyết định Công nghệ thuần **Odoo 19.0 + PostgreSQL 15** và đánh giá tái sử dụng hạ tầng trên máy Sếp.
- `[NEW]` Khởi tạo tài liệu kiến trúc kỹ thuật `F:\BACKUP_LINUX\web_ban_hang\docs\ARCH.md` (v1.0) và tài liệu yêu cầu `F:\BACKUP_LINUX\web_ban_hang\docs\REQUIREMENTS.md` (v1.0).
- `[IMPROVE]` Cập nhật `F:\BACKUP_LINUX\web_ban_hang\README.md` và tạo mới `F:\BACKUP_LINUX\web_ban_hang\AGENTS.md`, `F:\BACKUP_LINUX\web_ban_hang\docs\CHANGELOGS.md`, `F:\BACKUP_LINUX\web_ban_hang\.claude\CLAUDE.md`, `F:\BACKUP_LINUX\web_ban_hang\.claude\settings.local.json`.

---

## Cột Mốc Dự Kiến Tiếp Theo (Roadmap)

- **`v0.3.1` (Bước `/test` ➜ `/review` ➜ `/ship` Milestone 1 trên Docker thực tế)**:
  - Chạy `docker compose up -d`, cài đặt `wbh_core`, `theme_gift_store`, `theme_fashion_store` trên DB `web_ban_hang_dev` và chạy kiểm thử `test_wbh_core.py` + kiểm tra trực tiếp 2 Storefronts (desktop & mobile) để Sếp đăng nhập up sản phẩm ngay.
- **`v0.4.0` (Milestone 2 — Storefront Features)**:
  - Xây dựng `wbh_gift_store` (gói quà + thiệp, cá nhân hóa khắc/thêu tên, so sánh kích thước, combo dịp lễ) và `wbh_fashion_store` (gợi ý size thông minh, Shop The Look, video mẫu mặc CDN, luồng đổi size Portal).
- **`v0.5.0` (Milestone 3 — VN Integrations & Growth)**:
  - Xây dựng `wbh_payment_vietqr` (EMVCo offline + SePay Free webhook), `wbh_delivery_vn` (Ship nội bộ/Đồng giá + GHN ➜ GHTK/VTP), Loyalty tách riêng từng thương hiệu, Flash Sale & `docs/AUDIT_ROADMAP.md`.

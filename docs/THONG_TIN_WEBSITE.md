# THÔNG TIN WEBSITE & ĐỊNH HƯỚNG BÁN HÀNG ANIME GOODS
## Dự Án: Hệ Sinh Thái 2 Website Bán Hàng — Odoo 19.0 Community (`web_ban_hang`)

> **Ngày cập nhật**: 2026-11-29 (`v0.4.11` — Hoàn thành Giai đoạn 1–4, CR-01..CR-10, VietQR Vietcombank chính thức, Blog Lookbook Web 2, Hệ thống Mã giảm giá thực tế, Đánh giá 5 sao, Tra cứu đơn hàng vãng lai & 4 Trang chính sách TMĐT)  
> **Nền tảng kỹ thuật**: 100% Odoo 19.0 Community (LGPL-3) + PostgreSQL 15 (Docker)  
> **Cổng truy cập Local Server**: [http://100.64.56.52:1901](http://100.64.56.52:1901) *(LAN: `http://192.168.1.37:1901` · Local Docker: `http://localhost:1901` · Tiền tệ hiển thị chuẩn: **`VNĐ (₫)`**)*  
> **Lộ trình & Tiến độ 4 giai đoạn**: Xem chi tiết tại [ROADMAP_TIEN_DO.md](file:///F:/BACKUP_LINUX/web_ban_hang/docs/ROADMAP_TIEN_DO.md)  
> **Đơn vị quản lý & triển khai**: Sếp Châu (`tanma`)

---

## 1. TỔNG QUAN HỆ THỐNG 2 CỬA HÀNG ĐỘC LẬP (MULTI-WEBSITE)

Dự án vận hành trên kiến trúc **Multi-Website thuần Odoo 19.0 Community**, dùng chung một cơ sở dữ liệu và hệ thống quản lý kho/đơn hàng, nhưng **tách biệt 100% tài khoản khách hàng (`specific_user_account=True`)**, tích điểm thành viên và giao diện thương hiệu:

| Thông số | Cửa Hàng 1 (Web 1) — Quà Tặng & Anime Goods | Cửa Hàng 2 (Web 2) — Thời Trang & Lookbook |
|---|---|---|
| **Tên hiển thị** | **Manh Dao Dao - Boku no Hero Academia Anime Goods Shop** | **Cửa Hàng Thời Trang — Quần Áo & Lookbook** |
| **Định vị ngành hàng** | Búp bê bông Doll 20cm, Outfit búp bê, Card bo góc, Huy hiệu Can Badge, Mochi ú, Blind Box theo phim *My Hero Academia* và các Anime hot. | Thời trang Unisex, Quần áo oversize, Streetwear, Lookbook editorial, đồ đôi & outfit búp bê. |
| **Khách hàng mục tiêu** | Fan anime/manga (Otaku), Gen Z, giới trẻ đam mê sưu tầm goods và búp bê thần tượng (Bias/Oshi). | Giới trẻ yêu thích phong cách thời trang tối giản, năng động, streetwear và ảnh mẫu lookbook. |
| **Theme nền tảng** | Custom `theme_gift_store` (kế thừa từ repo `odoo/design-themes`: `theme_kiddo` + `theme_buzzy`). | Custom `theme_fashion_store` (kế thừa `theme_loftspace` + `theme_clean`). |
| **Đường dẫn xem thử** | [http://localhost:1901/](http://localhost:1901/) | [http://localhost:1901/lookbook](http://localhost:1901/lookbook) |

---

## 2. CHI TIẾT CỬA HÀNG 1: U.A HERO STORE (THEME MY HERO ACADEMIA)

### 2.1. Repo Giao Diện Hạt Nhân Được Lựa Chọn
- **Tên Repo**: **`odoo/design-themes`**
- **Link GitHub**: [https://github.com/odoo/design-themes](https://github.com/odoo/design-themes) *(Mã nguồn mở LGPL-3, sạch 100% không dính Enterprise)*.
- **Vị trí local trong máy**: `F:\BACKUP_LINUX\save\dev_env\19.0\origin\addons\`
- **Cặp Theme hạt nhân phối hợp**:
  1. **`theme_kiddo`**: Cấu trúc thẻ sản phẩm bo tròn mềm mại, tối ưu chuyên biệt cho Búp Bê Bông (Dolls/Plushies), phụ kiện móc khóa và Blind Box.
  2. **`theme_buzzy`**: Bố cục các khối Banner cắt vát góc cạnh (Angular Clips), hiệu ứng bộc phá năng lượng Pop-Art và typography đậm chất truyện tranh Shonen Jump.

### 2.2. Nhận Diện Thương Hiệu, Bảng Màu & Kênh Liên Hệ (`v0.4.3`)
Giao diện Web 1 (`Manh Dao Dao - Boku no Hero Academia Anime Goods Shop`) sử dụng bộ nhận diện mới đồng bộ logo mèo đen mắt xanh dương + lựu đạn xanh dương:
- **Bảng màu Xanh dương – Đen** (`DESIGN.md` & `.wbh-store-gift`): Topbar/accent đậm **`#0B1220` / `#0F172A`**, màu nhấn chính **`#1D4ED8`** (hover `#1E40AF`), nền sáng **`#F4F7FB`**, thẻ bề mặt **`#FFFFFF`**, viền mảnh **`#DCE4F0`**.
- **Slogan Chủ Đạo**: **`🍊 Tiền trao tay, quýt về ngay`**.
- **Kênh liên hệ duy nhất**: **Chat trực tiếp trên Web (`website_livechat`)** và **Facebook (`wbh_support_facebook_url`)** — đã loại bỏ hoàn toàn Số điện thoại và Zalo trên Web 1.
- **Quy định bán hàng (PDP) & Đóng gói**: Hiển thị 4 quy định của shop (*Hàng mddf, df nặng sẽ note · Đi đơn vào chủ nhật hàng tuần · Quay video khi unbox, chỉ giải quyết khi có video · Đvvc: Viettel Post*) và cộng cố định **Phí gói `5.000 ₫/đơn`** (thay dòng Thuế).
- **Thanh toán VietQR Vietcombank Chính Thức (`v0.4.2`)**: Tích hợp trực tiếp tài khoản chính thức của shop: Ngân hàng **Vietcombank (VCB, BIN `970436`)**, số tài khoản **`1044819384`**, chủ tài khoản **`DAO DRUH SI MANH`**. Tự động sinh QR động Napas 247 / EMVCo chính xác số tiền và cú pháp `WBH<mã_đơn>` + hỗ trợ upload bill chuyển khoản đính kèm đơn hàng (tắt hoàn toàn COD).
- **Ngân hàng Giả lập Test 1-Click Sandbox (`v0.4.3`)**: Tích hợp nút bấm **`⚡ Mô phỏng chuyển tiền thành công (Test Local)`** tại `/payment/status` và 2 script dòng lệnh (`scripts/mock_bank_payment.ps1` / `scripts/mock_bank_payment.py`) giúp Sếp và khách hàng test luồng thanh toán tự động chuyển đơn sang `sale` và tạo phiếu xuất kho mà không cần chuyển tiền thật.
- **Vận chuyển Web 1**: Chỉ áp dụng duy nhất **ĐVVC VIETTEL POST** (`12.000đ – 20.000đ` tùy tỉnh thành/vùng miền). Đã tắt 2 phương thức cũ (Đồng giá 30k, Gom đơn 0đ).

### 2.3. Danh Mục Mặt Hàng Thực Tế Đã Nạp
Hệ thống đã nạp sẵn 5 dòng sản phẩm chuẩn theo hình ảnh thực tế của Sếp:

1. **Búp Bê Bông Cotton Doll 20cm Bakugo Katsuki (Tóc Xù Kèm Outfit Sporty)**:
   - Link web: `/shop/bup-be-bong-cotton-doll-20cm-bakugo-katsuki-toc-xu-kem-outfit-sporty-40`
   - Biến thể 1: `Full Set (Body Búp Bê + Set Đồ Áo Khoác Zip)` — Giá: **380.000 đ**
   - Biến thể 2: `Chỉ Body Bông (Thêu Sầu Riêng Ở Bụng)` — Giá: **280.000 đ**
   - Biến thể 3: `Chỉ Set Đồ Rời (Áo Khoác Zip + Quần + Thun)` — Giá: **120.000 đ**
2. **Bộ Sưu Tập Card Bo Góc & Photocards Todoroki Shoto**:
   - Link web: `/shop/bo-suu-tap-card-bo-goc-photocards-todoroki-shoto-my-hero-academia-41`
   - Biến thể: Card Thường (**20.000 đ**), Card Hologram Bạc Hiếm (**85.000 đ**), Set 2 Card Kèm Khung (**120.000 đ**).
3. **Huy Hiệu Kim Loại Can Badge Todoroki Shoto 58mm**:
   - Link web: `/shop/huy-hieu-kim-loai-can-badge-todoroki-shoto-58mm-phu-kim-tuyen-da-quang-42`
   - Mức giá: **25.000 đ** (Phủ kim tuyến, mặt sau ghim cài chắc chắn).
4. **Mochi Kororin Bông Tròn Todoroki Shoto Mini 10cm**:
   - Link web: `/shop/mochi-kororin-bong-tron-todoroki-shoto-mini-10cm-cuc-bong-u-treo-balo-43`
   - Mức giá: **130.000 đ** (Bông nhung nỉ mềm mịn, có dây móc balo).
5. **Tranh Ký Shikishi Viền Vàng Bakugo Katsuki**:
   - Link web: `/shop/tranh-ky-shikishi-vien-vang-bakugo-katsuki-awakening-explosion-edition-44`
   - Mức giá: **65.000 đ** (Bìa cứng ép kim vàng, in cảnh bộc phá).

#### Bộ 10 Lô Sản Phẩm & 49 Ảnh Thật Từ Facebook `Manh Dao Dao` (`MDD-FB-001` ➜ `MDD-FB-010`)
- **Nguồn dữ liệu JSON**: [fb_manhdaodao_products.json](file:///F:/BACKUP_LINUX/web_ban_hang/addons/wbh_core/data/fb_manhdaodao_products.json) (37 biến thể)
- **Nguồn bảng CSV (mở Excel)**: [fb_manhdaodao_products.csv](file:///F:/BACKUP_LINUX/web_ban_hang/addons/wbh_core/data/fb_manhdaodao_products.csv)
- **Kho ảnh thật (`49` ảnh)**: `addons/wbh_core/static/src/img/fb_manhdaodao/`
- **Script nạp chuẩn Idempotent**: `addons/wbh_core/scripts/import_fb_products.py`

| Mã SKU | Tên sản phẩm trên Web | Giá từ | Biến thể / Ảnh |
|---|---|---:|---:|
| `MDD-FB-001` | Combo Goods Mới Về My Hero Academia (Card, Huy Hiệu, Sticker & Plushie) | 20.000 đ | 6 biến thể · 4 ảnh |
| `MDD-FB-002` | Deal Full Bakugo Katsuki — Standee Acrylic, Card, Photocard, Móc Khóa & Nui Bông | 15.000 đ | 5 biến thể · 5 ảnh |
| `MDD-FB-003` | Sale Card Bo Góc & Clear Card My Hero Academia Đồng Giá 15K | 15.000 đ | 3 biến thể · 5 ảnh |
| `MDD-FB-004` | Goods Anime Pass Sẵn Giao Ngay — Huy Hiệu Can Badge, Card & Phụ Kiện | 25.000 đ | 3 biến thể · 5 ảnh |
| `MDD-FB-005` | Bộ Deal Mới Share Goods Anime — Vé Ticket, Memo & Card Sưu Tầm | 25.000 đ | 3 biến thể · 5 ảnh |
| `MDD-FB-006` | Card Polaroid Instax, Sticker & Huy Hiệu MHA Có Sẵn (Deku / Bakugo / Toga) | 15.000 đ | 4 biến thể · 5 ảnh |
| `MDD-FB-007` | Deal Share Tổng Hợp Goods & Card Anime Đợt Tháng 11 (Hỗ Trợ Keep Hàng) | 30.000 đ | 3 biến thể · 5 ảnh |
| `MDD-FB-008` | Bộ Sưu Tập Tổng Hợp MHA Đa Nhân Vật — Snapmide, Clear Card, Badge & Standee | 15.000 đ | 4 biến thể · 5 ảnh |
| `MDD-FB-009` | Kho Clear Card & Goods MHA Hàng Có Sẵn (Bakugo / Kaminari / Kyoka Jiro) | 20.000 đ | 3 biến thể · 5 ảnh |
| `MDD-FB-010` | Set Pass All Char Anime Goods & Card Sưu Tầm (Ưu Đãi Lấy Trọn Nhân Vật) | 25.000 đ | 3 biến thể · 5 ảnh |

> **Lệnh đồng bộ lại dữ liệu từ file JSON khi sửa giá/mô tả**:  
> `docker exec -i web-ban-hang-app odoo shell -c /etc/odoo/odoo.conf -d web_ban_hang_dev --no-http < /mnt/extra-addons/wbh_core/scripts/import_fb_products.py`

### 2.4. Trải Nghiệm Khách Hàng & Vận Hành Trọn Bộ (Giai đoạn 1–4 & `CR-01`..`CR-10`)
- **Đăng & Sửa nhanh `< 60 giây/món`**: Toàn bộ thông tin đăng bán (`wbh_store_scope`, `public_categ_ids`, `product_tag_ids`, `compare_list_price`, `is_published`, album ảnh `product_template_image_ids`) gộp gọn trong tab Thông tin chung, kèm màn hình `Sửa nhanh Giá & Nhãn` (`<list editable="bottom">`) và tự động hiện giá gạch ngang + huy hiệu `-XX%`.
- **Bộ lọc Động 100% Không Hardcode (`/shop`)**: Tự động hiển thị bộ lọc *Đang giảm giá*, *Khoảng giá (`wbh.price.range`, hiển thị số nguyên VNĐ không `,00`)*, *Nhãn & Chủ đề (`product.tag`)* và thuộc tính **`Loại goods`** (`CARD`, `POSTCARD (PC)`, `STANDEE`, `KEY`, `FIGURE`, `BADGE`, `CLEAR FILE`, `DOLL`, `KHÁC`; ẩn `Mẫu Thẻ Sưu Tầm`) chỉ khi có sản phẩm khớp; hỗ trợ lọc kết hợp, Active Filter Chips và ngăn kéo lọc Mobile `>= 44px`.
- **Tư vấn & Chốt đơn Web 1 (Chat Web · Facebook · Chép link SP)**: Hộp tư vấn `Cần vid check hoặc tư vấn chọn hàng?` trên PDP & Giỏ hàng cùng Widget nổi không Zalo/SĐT (riêng Web 2 vẫn giữ đủ 3 kênh cấu hình động).
- **Đặt hàng tối giản, Phí gói 5.000đ, ĐVVC Viettel Post & VietQR + Upload bill CK**: Form `/shop/address` Web 1 rút gọn còn 3 ô (`Tên fb`, `Link fb`, `Thông tin ship`) + 3 cấp địa giới VN; Giỏ hàng cộng **Phí gói `5.000đ/đơn`** thay Thuế; Vận chuyển duy nhất **`ĐVVC VIETTEL POST`** (`12.000đ – 20.000đ`); Thanh toán **chỉ CK trước** qua tài khoản Vietcombank chính thức hoặc QR chủ shop / EMVCo + **Upload ảnh chụp màn hình CK** đính kèm đơn hàng.
- **Mô phỏng Thanh toán 1-Click (`v0.4.3`)**: Nút test `⚡ Mô phỏng chuyển tiền thành công (Test Local)` trên `/payment/status` hoặc chạy script `scripts/mock_bank_payment.ps1` / `scripts/mock_bank_payment.py` để duyệt đơn tự động ngay tại local.
- **Triển khai Server Linux 1 lệnh**: File script `scripts/deploy_linux_server.sh` tự động pull code, kiểm tra docker compose, chạy migration `apply_cr_manhdaodao.py`, đồng bộ logo/favicon và xóa sạch cache assets.

### 2.5. Hệ Thống Blog & Cẩm Nang Otaku (`website_blog` — Mới Hoàn Thành `v0.4.5`)
- **Tên chuyên mục Blog**: **`Góc Chia Sẻ Otaku · Cẩm Nang Anime Goods`** (đã loại bỏ hoàn toàn chữ *"Du lịch"* mặc định của Odoo core vi_VN).
- **Đường dẫn truy cập**: [http://localhost:1901/blog](http://localhost:1901/blog) (tự động điều hướng SEO-friendly vào `/blog/goc-chia-se-otaku-cam-nang-anime-goods-1`).
- **Thanh menu điều hướng**: Đã gắn sẵn mục **`Cẩm Nang Otaku`** trên Top Menu Web 1 (Manh Dao Dao) và **`Lookbook & Blog`** trên Top Menu Web 2 (Thời Trang).
- **Bộ 4 bài viết chuẩn SEO chuyên sâu & thực tế**:
  1. **Hướng Dẫn Tắm & Chăm Sóc Búp Bê Bông Cotton Doll 20cm Chuẩn Spa Tại Nhà**: Cẩm nang vệ sinh body bông thêu, giặt đồ outfit, sấy mát định hình và mẹo bảo quản má hồng cho doll.
  2. **Thuật Ngữ Sưu Tầm Anime Goods A-Z: Df, Mddf, Keep Hàng, Cond Là Gì?**: Bảng tra cứu thuật ngữ đầy đủ (df, mddf, keep, cond, split deal, off/fanmade) giúp khách mới hiểu rõ văn hóa giao dịch của shop.
  3. **Bí Quyết Phân Biệt Card Bo Góc Anime Thật (Official) vs Card Giả (Fake/Fanmade)**: 5 dấu hiệu nhận biết card chính hãng (chất giấy ivory, góc bo CNC mượt, hạt hologram mịn, độ sắc nét bản in, mã vạch copyright sau lưng).
  4. **Quy Định Quay Video Unbox & Chính Sách Giao Nhận Tại Manh Dao Dao**: Hướng dẫn chi tiết góc quay video 6 mặt bưu kiện còn nguyên tem niêm phong Viettel Post để được hỗ trợ 100% khi phát sinh sự cố giao hàng.
- **Hệ thống 5 Thẻ phân loại (`blog.tag`)**: `Búp Bê Doll`, `Card Bo Góc`, `Kinh Nghiệm Sưu Tầm`, `Quy Định Shop`, `Lookbook & Streetwear`.
- **Giao diện & Trải nghiệm đọc (`theme_gift_store`)**:
  - Thẻ bài viết bo góc tròn 12px, viền mảnh `#DCE4F0`, đổ bóng êm ái, hover nhấc nhẹ theo chuẩn Blue-Black Design System.
  - Header bài viết dạng banner tối màu tương phản cao, phủ hình nền anime poster sắc nét.
  - Định dạng Typography bài viết dễ đọc, chuẩn tương phản WCAG AA >= 4.5:1, hỗ trợ khối bảng thuật ngữ so sánh và callout lưu ý nổi bật.

---

## 3. CHI TIẾT CỬA HÀNG 2: THỜI TRANG & LOOKBOOK (HOÀN TẤT TRIỂN KHAI v0.4.6)

- **Định vị**: Dòng sản phẩm thời trang phong cách tối giản (Minimalist, Streetwear & Unisex Lookbook).
- **Tên website & Truy cập Local**: **`Cửa Hàng Thời Trang — Quần Áo & Lookbook`** 👉 [http://fashion.localhost:1901/](http://fashion.localhost:1901/) *(Windows & trình duyệt hiện đại tự động phân giải `*.localhost` về `127.0.0.1`)*.
- **Bảng màu & Design System**: Đen than `#111111`, Be cát `#C8B6A6`, Xám đá `#F5F5F3`, Thẻ trắng `#FFFFFF`, Viền mảnh `#EAEAEA`.
- **Tỷ lệ hình ảnh**: Chuẩn dọc Lookbook `3:4` (`object-fit: cover`).
- **Thanh Menu Điều Hướng (100% Tiếng Việt)**:
  1. `Trang Chủ` (`/`)
  2. `Cửa Hàng Thời Trang` (`/shop`)
  3. `Lookbook Editorial` (`/lookbook`)
  4. `Xu Hướng & Cẩm Nang` (`/blog`)
  5. `Liên Hệ` (`/contactus`)

### 3.1. Danh Mục 8 Sản Phẩm Chuẩn Editorial (Kèm 64 Biến Thể, Tồn Kho & Giá So Sánh)
| Mã SKU | Tên sản phẩm | Giá bán | Giá so sánh | Biến thể (Size / Màu) | Tồn kho (WH/Stock) |
|---|---|:---:|:---:|:---:|:---:|
| `FSH-TS-001` | Áo Thun Cotton 250gsm Form Oversize Tối Giản Basic | 250.000 đ | 320.000 đ | S, M, L, XL · Đen / Trắng / Be (8 biến thể) | 50 cái / biến thể |
| `FSH-JN-001` | Quần Jeans Ống Rộng Unisex Retro Vintage Wash | 380.000 đ | 460.000 đ | S, M, L, XL · Xanh Navy / Đen (3 biến thể) | 30 cái / biến thể |
| `FSH-SET-001` | Set Đồ Phối Sẵn Summer Lookbook 01 (Áo Boxy + Quần Short) | 490.000 đ | 600.000 đ | S, M, L, XL · Be / Đen (2 biến thể) | 25 set / biến thể |
| `FSH-HD-001` | Áo Khoác Zip Hoodie Heavyweight Nỉ Chân Cua 400gsm | 450.000 đ | 550.000 đ | M, L, XL · Đen / Xám / Navy (9 biến thể) | 35 cái / biến thể |
| `FSH-SH-001` | Áo Sơ Mi Cuban Collar Dệt Tổ Ong Thoáng Mát Form Boxy | 320.000 đ | 390.000 đ | M, L, XL · Be / Trắng / Navy (9 biến thể) | 40 cái / biến thể |
| `FSH-JK-001` | Áo Khoác Gió Bomber Vintage 2 Lớp Chống Nước Nhẹ | 520.000 đ | 650.000 đ | M, L, XL · Đen / Nâu Cacao / Navy (9 biến thể) | 25 cái / biến thể |
| `FSH-PA-001` | Quần Cargo Parachute Pants Ống Rộng Dây Rút Gấu Chun | 390.000 đ | 480.000 đ | S, M, L, XL · Đen / Xám / Be (12 biến thể) | 45 cái / biến thể |
| `FSH-SH-002` | Quần Sweat Shorts Cotton Nỉ Chân Cua Lưng Thun Dạo Phố | 220.000 đ | 280.000 đ | S, M, L, XL · Đen / Xám / Be (12 biến thể) | 60 cái / biến thể |

> **Lệnh nạp & đồng bộ sản phẩm Web 2**:  
> `docker exec -i web-ban-hang-app odoo shell -c /etc/odoo/odoo.conf -d web_ban_hang_dev --no-http < /mnt/extra-addons/wbh_core/scripts/seed_fashion_products.py`

### 3.2. Hệ Thống Blog & Lookbook Web 2 (`website_blog` — `blog_fashion_store`)
- **Tên chuyên mục**: **`Lookbook & Xu Hướng Thời Trang`** 👉 [http://fashion.localhost:1901/blog](http://fashion.localhost:1901/blog) (tự động điều hướng SEO-friendly vào `/blog/lookbook-xu-huong-thoi-trang-4`).
- **Bộ 4 bài viết chuyên sâu & cẩm nang phong cách tối giản**:
  1. **Lookbook Mùa Mới: Nghệ Thuật Phối Đồ Streetwear & Oversize Tối Giản**: Công thức phối 3 sắc độ trung tính (Đen Than, Be Cát, Xám Đá), quy tắc cân bằng tỷ lệ "Trên rộng - Dưới đứng form", gợi ý 3 looks mẫu.
  2. **Bảng Size Chuẩn & Hướng Dẫn Đo Thông Số Cơ Thể Khi Mua Quần Áo Online**: 2 bảng thông số chi tiết (Áo Thun Boxy & Quần Ống Rộng) kèm hướng dẫn đo vòng ngực, dài áo, vòng eo, mông và dài quần tại nhà.
  3. **Bí Quyết Giặt & Bảo Quản Áo Thun Cotton 100% 250gsm Không Co Rút, Xù Lông**: Quy tắc 4 bước giặt ủi chuẩn xưởng may: nhiệt độ nước mát < 30°C, lộn trái áo, phơi ngang thân áo chống dão cổ và ủi mặt trái.
  4. **Phong Cách Thời Trang Unisex: Xu Hướng Mặc Đẹp Tự Do Của Giới Trẻ**: Tuyên ngôn thời trang phi giới tính, ưu điểm form boxy tôn dáng và bí quyết xây dựng tủ đồ con nhộng (Capsule Wardrobe) bền vững.
- **Trang Lookbook Độc Lập**: 👉 [http://fashion.localhost:1901/lookbook](http://fashion.localhost:1901/lookbook) tích hợp 3 khối giao diện mẫu Lookbook Hero (`s_fashion_lookbook_hero`), Lưới danh mục (`s_fashion_category_strip`) và Lưới Editorial 3:4 (`s_fashion_editorial_grid`).

---

## 4. HƯỚNG DẪN TRUY CẬP & QUẢN TRỊ CHO SẾP

1. **Trang Chủ Cửa Hàng Bán Hàng**:
   👉 [http://localhost:1901/](http://localhost:1901/)
2. **Khu Vực Bán Hàng Anime Goods & Doll 20cm**:
   👉 [http://localhost:1901/shop/category/anime-goods-merch-21](http://localhost:1901/shop/category/anime-goods-merch-21)
3. **Trang Xem Trước Hệ Thống Thiết Kế (Design System Preview)**:
   👉 Mở trực tiếp file: `f:\BACKUP_LINUX\web_ban_hang\html\preview.html`
4. **Trang Quản Trị Backend Odoo (Admin)**:
   👉 [http://localhost:1901/web/login](http://localhost:1901/web/login)
   - Quản lý sản phẩm, đơn hàng, khách hàng, tồn kho và bảng giá.
5. **Kiểm Thử Thanh Toán Tự Động 1-Click (Sandbox Không Cần Tiền Thật)**:
   - Trên màn hình thanh toán `/payment/status`: Bấm nút **`⚡ Mô phỏng chuyển tiền thành công (Test Local)`** để hệ thống tự động xác nhận giao dịch, chuyển `sale.order` sang trạng thái Đơn hàng bán (`sale`) và tạo phiếu xuất kho `stock.picking`.
   - Hoặc chạy nhanh qua dòng lệnh:
     ```powershell
     powershell -ExecutionPolicy Bypass -File scripts/mock_bank_payment.ps1
     ```
6. **Triển Khai Lên Server Linux 1 Lệnh**:
   - Chạy trên server Linux:
     ```bash
     bash scripts/deploy_linux_server.sh
     ```
7. **Cẩm Nang & Video Hướng Dẫn Khách Hàng Thêm / Sửa / Xóa Sản Phẩm**:
   - 📖 **Cẩm nang hướng dẫn chi tiết**: [HUONG_DAN_QUAN_TRI_SAN_PHAM.md](file:///F:/BACKUP_LINUX/web_ban_hang/docs/HUONG_DAN_QUAN_TRI_SAN_PHAM.md) (Hướng dẫn 6 bước thêm mới, sửa nhanh bảng Excel < 60s, biến thể, lưu trữ an toàn & dọn dẹp hàng mẫu AI).
   - 🎥 **Video thực hành trực quan (1080p kèm Voiceover tiếng Việt)**: [huong_dan_quan_tri_san_pham.mp4](file:///F:/BACKUP_LINUX/web_ban_hang/docs/video_assets/huong_dan_quan_tri_san_pham.mp4) (Thời lượng 2 phút 6 giây, 6 phân cảnh minh họa trực tiếp trên Odoo 19.0 Community).

---

## 5. HƯỚNG DẪN PUBLIC WEBSITE RA INTERNET & GẮN DOMAIN MIỄN PHÍ (MÁY Ở NHÀ)

Địa chỉ hiện tại `http://100.64.56.52:1901` là IP nội bộ **Tailscale / CGNAT** (chưa có HTTPS và chưa có tên miền). Để bạn bè dùng 4G/Wifi bên ngoài truy cập mượt qua tên miền `https://manhdaodao...` (bỏ cổng `:1901`, không cần mở port modem/router ở nhà), anh có thể dùng **Cách 1 (Cloudflare Tunnel — chuẩn lâu dài)** hoặc **Cách 2 (Tailscale Funnel — chạy thử nhanh trong 1 phút)**.

### Cách 1 — Gắn Domain miễn phí `manhdaodao.*` + Cloudflare Tunnel (Khuyên dùng)

#### Gợi ý chọn đuôi tên miền miễn phí (tương thích Cloudflare DNS)
| Tên miền gợi ý | Chi phí | Ghi chú |
|---|---|---|
| **`manhdaodao.id.vn`** | **Miễn phí 2 năm đầu** | Chương trình VNNIC cho công dân VN 18–23 tuổi (đăng ký tại `tenten.vn`, `nhanhoa.com`, `pavietnam.vn`). Đẹp và uy tín nhất để gửi bạn bè. |
| **`manhdaodao.dpdns.org`** | **Miễn phí** | Đăng ký tại `https://dash.domain.digitalplat.org`, hỗ trợ trỏ Nameserver về Cloudflare Free. |
| **`manhdaodao.pp.ua`** | **Miễn phí** | Đăng ký cộng đồng, cho trỏ Nameserver về Cloudflare Free. |
| **`manhdaodao.shop` / `.store`** | ~25.000đ – 50.000đ/năm đầu | Tùy chọn mua rẻ (Porkbun/Namecheap/Cloudflare) nếu muốn đuôi quốc tế chuyên nghiệp không cần chờ duyệt. |

> **Lưu ý:** Không dùng `duckdns.org` cho Cloudflare Tunnel vì DuckDNS không cho đổi Nameserver sang Cloudflare.

#### 5 bước triển khai chi tiết
1. **Bước 1 — Đăng ký tên miền & đưa lên Cloudflare Free (`\$0`)**:
   - Đăng ký 1 tên miền `manhdaodao.<đuôi>` ở bảng trên.
   - Đăng nhập `https://dash.cloudflare.com` ➜ **Add a domain** ➜ nhập `manhdaodao.<đuôi>` ➜ chọn gói **Free (`\$0`)**.
   - Lấy 2 dòng **Nameserver** do Cloudflare cấp (`*.ns.cloudflare.com`), dán thay thế vào trang quản lý tên miền vừa đăng ký và đợi Cloudflare báo **Active**.
2. **Bước 2 — Tạo Cloudflare Tunnel & lấy Token**:
   - Trong Cloudflare, mở **Zero Trust** (gói Free) ➜ **Networks** ➜ **Tunnels** ➜ **Create a tunnel**.
   - Chọn **Cloudflared** ➜ đặt tên `manhdaodao-home` ➜ copy chuỗi **`CLOUDFLARE_TUNNEL_TOKEN`** (`eyJhIjo...`) và **tuyệt đối không commit lên Git**.
3. **Bước 3 — Khai báo Public Hostname trong Tunnel**:
   - **Web 1 (Manh Dao Dao)**: Domain `manhdaodao.<đuôi>` (để trống Subdomain) ➜ Type: `HTTP` ➜ URL: `odoo:8069`.
   - **Web 2 (Thời trang — tùy chọn)**: Subdomain `fashion`, Domain `manhdaodao.<đuôi>` ➜ Type: `HTTP` ➜ URL: `odoo:8069`.
   - *(Lưu ý khi lên Giai đoạn 3 Livechat)*: thêm rule cho đường dẫn `/websocket` trỏ về `odoo:8072`.
4. **Bước 4 — Bật `cloudflared` trong Docker trên máy ở nhà**:
   ```bash
   git pull origin main
   ```
   Mở tệp `.env` trên máy server ở nhà (tệp này đã có trong `.gitignore`), bỏ dấu `#` ở dòng `COMPOSE_PROFILES=tunnel` và dán token vào:
   ```env
   COMPOSE_PROFILES=tunnel
   CLOUDFLARED_IMAGE=cloudflare/cloudflared:latest
   CLOUDFLARE_TUNNEL_TOKEN=<dan_token_cloudflare_vao_day>
   ```
   Khởi chạy container Tunnel và kiểm tra log kết nối:
   ```bash
   docker compose --profile tunnel up -d
   docker compose logs -f cloudflared
   ```
5. **Bước 5 — Cấu hình Domain chuẩn trong Odoo Backend**:
   - Đăng nhập Backend Odoo ➜ **Website ➜ Cấu hình ➜ Website**, chọn từng website và điền **Tên miền (Domain)** là `https://manhdaodao.<đuôi>` (không kèm `:1901`).
   - Vào **Cài đặt ➜ Kỹ thuật ➜ Tham số hệ thống**: đặt `web.base.url` = `https://manhdaodao.<đuôi>` và thêm/đặt `web.base.url.freeze` = `True` (tránh bị Odoo tự ghi đè lại IP `100.64.56.52:1901` mỗi khi admin đăng nhập bằng IP nội bộ).
   - *(Ghi chú: Tệp `config/odoo.conf` đã bật sẵn `proxy_mode = True` nên Odoo tự nhận diện HTTPS chuẩn từ Cloudflare Tunnel.)*

### Cách 2 — Bật nhanh trong 1 phút chưa cần đăng ký Domain (Tailscale Funnel)

Nếu muốn gửi ngay đường dẫn có HTTPS cho bạn bè test trước khi kịp đăng ký domain:
1. Vào `https://login.tailscale.com/admin/machines`, đổi tên máy server thành `manhdaodao`.
2. Vào tab **DNS** (`https://login.tailscale.com/admin/dns`), bật **MagicDNS** và **HTTPS Certificates**.
3. Chạy 1 lệnh trên máy server ở nhà:
   ```bash
   tailscale funnel --bg 1901
   ```
4. Chia sẻ đường dẫn trả về dạng `https://manhdaodao.<tailnet>.ts.net` cho bạn bè truy cập bình thường bằng 4G/Wifi mà không cần cài Tailscale.

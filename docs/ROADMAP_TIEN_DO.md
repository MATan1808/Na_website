# LỘ TRÌNH PHÁT TRIỂN & THEO DÕI TIẾN ĐỘ — 4 GIAI ĐOẠN (`web_ban_hang`)

> **Thương hiệu triển khai**:  
> - **Web 1**: **Manh Dao Dao — Anime Goods & Quà Tặng** (`http://localhost:1901`)  
> - **Web 2**: **Cửa Hàng Thời Trang — Quần Áo & Lookbook** (`http://fashion.localhost:1901`)  
> *(Hệ sinh thái Multi-Website Odoo 19.0 Community LGPL-3, cách ly 100%)*  
> **Phiên bản tài liệu**: `v0.4.11` · **Cập nhật lần cuối**: `2026-11-29`  
> **Môi trường đang chạy live**: Local Server `http://100.64.56.52:1901` (LAN: `http://192.168.1.37:1901`)  
> **Repository GitHub**: `https://github.com/MATan1808/Na_website.git` (nhánh `main`)  
> **Bộ công cụ UI/UX chuẩn (`360-frontend-polish`)**: `GSAP 3.15.1 (ScrollTrigger)` · `Lucide 1.82.0` · `Impeccable 4.11.1` · `Front-End Checklist` · `UI UX Pro Max`

---

## 1. Bảng Tổng Quan Tiến Độ 4 Giai Đoạn

| Giai đoạn | Trọng tâm & Mục tiêu cốt lõi | Trạng thái hiện tại | Tiến độ | Module phụ trách |
|---|---|---|:---:|---|
| **Giai đoạn 1** | **Website & Quản trị Sản phẩm CRUD đầy đủ** *(Thêm · Xem · Sửa · Xóa/Lưu trữ + Đánh bóng UI/UX)* | Hoàn thành *(Form nhanh <60s, Giá gốc gạch ngang & Badge `-XX%`, Sửa nhanh `<list editable="bottom">`)* | **100%** | `wbh_core`, `theme_gift_store`, `theme_fashion_store` |
| **Giai đoạn 2** | **Bộ lọc Sản phẩm Linh động 100% — Cấm Hardcode** *(Giá · Nhân vật · Phân loại · Nhãn ưu đãi/giảm giá động)* | Hoàn thành *(100% động từ `wbh_filter_ctx`: `product.tag`, `wbh.price.range`, `no_variant`, tự ẩn count=0)* | **100%** | `wbh_core`, `theme_gift_store`, `theme_fashion_store` |
| **Giai đoạn 3** | **Tương tác & Tư vấn Chốt đơn 3 Kênh** *(Web Chat · Facebook · Zalo)* | Hoàn thành *(Cấu hình động trên `website`, hộp 3 kênh PDP/Cart, Floating 3-in-1 + Chép link)* | **100%** | `wbh_core`, `website_livechat`, `theme_gift_store`, `theme_fashion_store` |
| **Giai đoạn 4** | **Thanh toán & Vận chuyển VN** *(VietQR · COD · Gom đơn · GHN/GHTK)* | Hoàn thành *(VietQR EMVCo offline + SePay Webhook + COD rules + Địa giới VN 3 cấp + Gom đơn 0đ + GHN)* | **100%** | `wbh_payment_vietqr`, `wbh_delivery_vn` |

---

## 2. Chi Tiết Từng Giai Đoạn & Checklist Kiểm Soát

---

### GIAI ĐOẠN 1 — Xây dựng Website & Quản trị Sản phẩm CRUD (`100%`)

**Mục tiêu**: Website hoạt động ổn định trên cả điện thoại và máy tính; chủ shop đăng nhập Backend có thể **Thêm – Xem – Sửa – Xóa / Lưu trữ** sản phẩm trơn tru, quản lý được giá, tồn kho, biến thể và ảnh chụp thực tế.

#### 1.1. Nghiệp vụ CRUD chi tiết
- **Thêm sản phẩm (`Create`)**:
  - Nhập Tên sản phẩm, Mã SKU nội bộ, Giá bán (`list_price`), Giá gốc gạch ngang (`compare_list_price` — hiển thị khuyến mãi).
  - Nhập Tồn kho ban đầu (`qty_available`), Ngưỡng cảnh báo sắp hết hàng (`wbh_low_stock_threshold`).
  - Tải Ảnh đại diện vuông `1:1` + **Album nhiều ảnh phụ** (chụp cận khuôn mặt doll, tem tag off, vết xước/cond card, phụ kiện kèm theo).
  - Khai báo **Biến thể bán hàng** (VD: *Fullset 380k / Body trần 280k / Outfit rời 120k* hoặc *Card thường / Hologram*).
  - Nhập **Điểm nổi bật ngắn** (`wbh_short_highlight`) hiện ngay dưới tên SP và **Lưu ý tình trạng / bảo quản** (`wbh_care_note`) hiện trong mục thu gọn.
- **Xem & Hiển thị (`Read`)**:
  - Trang chủ có Hero Banner, thanh dịp mua/nhân vật, lưới sản phẩm nổi bật; trang `/shop` chia cột responsive rõ đẹp trên Mobile & Desktop.
  - Tìm kiếm theo từ khóa tên sản phẩm/mã SKU; nhãn trạng thái tồn kho tự động (*Sẵn hàng giao ngay* / *Sắp hết hàng* / *Tạm hết hàng*).
  - Trang chi tiết sản phẩm có phóng to ảnh, chọn biến thể dạng nút chạm to dễ bấm trên mobile và thanh Sticky Bottom Bar luôn hiển thị nút Mua.
- **Sửa nhanh (`Update`)**:
  - Cập nhật giá bán, giá gạch ngang, số lượng tồn kho, thêm/bớt ảnh chi tiết, chỉnh mô tả bất cứ lúc nào.
  - Công tắc **Xuất bản (`is_published`)** bật/tắt 1 chạm ngay trên web hoặc trong Backend để ẩn/hiện sản phẩm tức thì.
  - Hỗ trợ sửa hàng loạt trên màn hình danh sách (`List View` editable) khi cần chỉnh giá hoặc trạng thái nhiều món cùng lúc.
- **Xóa & Lưu trữ (`Delete / Archive`)**:
  - **Xóa hẳn (`Delete`)**: Cho phép xóa vĩnh viễn các sản phẩm tạo nháp hoặc tạo nhầm chưa từng phát sinh đơn hàng.
  - **Lưu trữ (`Archive`)**: Các sản phẩm đã bán hết và từng có đơn hàng cũ có thể bấm *Lưu trữ* để biến mất 100% khỏi cửa hàng mà vẫn giữ toàn vẹn lịch sử doanh thu và đơn hàng.

#### 1.2. Checklist tiến độ Giai đoạn 1
- [x] Hạ tầng Docker di động (`odoo:19.0` Community + `postgres:15-bookworm`) chạy live trên Local Server `100.64.56.52:1901`.
- [x] Giao diện `theme_gift_store` + Bộ nhận diện **Manh Dao Dao** (Logo ngang `1020x280`, Favicon cận mặt, sửa triệt để lặp 2 footer & scrolltop mobile).
- [x] Fix tận gốc quyền đọc tồn kho trang `/shop` cho khách vãng lai (`compute_sudo=True` trên `wbh_is_low_stock` & `product.sudo().qty_available`).
- [x] Tích hợp & nâng cấp live bộ công cụ UI/UX từ MochiStudio qua skill `360-frontend-polish` (`GSAP 3.15.1 + ScrollTrigger`, `Lucide 1.82.0` self-hosted, kiểm định `Impeccable`, `Front-End Checklist` & `UI UX Pro Max`, WCAG AA `>= 4.5:1`, vùng chạm `>= 44px`).
- [x] Nạp bộ sản phẩm mẫu Anime Goods (Cotton Doll 20cm Bakugo, Card/Can Badge/Mochi Todoroki, Shikishi) đầy đủ biến thể.
- [x] Chuẩn hóa & nạp live **10 lô sản phẩm + 37 biến thể + 49 ảnh thật** từ Facebook *Manh Dao Dao* (`fb_manhdaodao_products.json`/`.csv` & `import_fb_products.py`).
- [x] **Tối ưu Form đăng nhanh sản phẩm Anime Goods (`< 60 giây/món`)**: Gom toàn bộ ô cần thiết (*Tên, Giá bán, Giá gốc, Website, Ảnh/Album `product_template_image_ids`, Tồn kho, Nhãn lọc `product_tag_ids`*) vào nhóm `wbh_store_info` ngay tab Thông tin chung, kèm view `Sửa nhanh Giá & Nhãn` (`<list editable="bottom">`).
- [x] **Hiển thị Giá gốc gạch ngang & Badge `% giảm`** tự động (`wbh_discount_percent`, `wbh_has_discount`) trên thẻ sản phẩm `/shop` và trang chi tiết khi `compare_list_price > list_price`.
- [x] **Xây dựng hoàn chỉnh Hệ thống Blog & Cẩm nang Otaku (`website_blog` — `v0.4.5`)**:
  - Chuyên mục chuẩn thương hiệu: **`Góc Chia Sẻ Otaku · Cẩm Nang Anime Goods`** (Web 1) & **`Lookbook & Xu Hướng Thời Trang`** (Web 2), triệt tiêu chữ *"Du lịch"* của Odoo core `vi_VN`.
  - Tự động gắn menu **`Cẩm Nang Otaku`** và **`Lookbook & Blog`** trên Top Menu điều hướng.
  - Nạp 4 bài viết thực tế chuẩn SEO: *Hướng dẫn tắm doll bông 20cm, Bảng thuật ngữ Anime Goods (df/mddf/keep), Phân biệt card bo góc thật/giả, Quy định quay video unbox*.
  - Định dạng giao diện Blog theo chuẩn Blue-Black Design System: thẻ card bo tròn 12px, hover lift, header banner tối màu, typography đạt WCAG AA >= 4.5:1.
- [x] **Triển khai hoàn thiện Cửa Hàng 2 Thời Trang & Lookbook Editorial (`v0.4.7`)**:
  - Tên cửa hàng & domain local: **`Cửa Hàng Thời Trang — Quần Áo & Lookbook`** 👉 `http://fashion.localhost:1901/`.
  - Danh mục 8 sản phẩm thời trang mẫu chuẩn phong cách Editorial (`FSH-TS-001` đến `FSH-SH-002`) đầy đủ 64 biến thể S/M/L/XL, Color Swatch, giá bán, giá so sánh gạch ngang và tồn kho thực tế `WH/Stock`.
  - Hệ thống Blog Lookbook 4 bài viết chuyên sâu: Phối đồ Streetwear & Oversize tối giản, Bảng size chuẩn & tự đo tại nhà, Bí quyết giặt áo cotton 250gsm, Phong cách Unisex phi giới tính.
  - Trang độc lập `/lookbook` tích hợp 3 khối kéo-thả: Hero Lookbook, Dải danh mục thời trang và Lưới Editorial 3:4.
  - Tinh chỉnh SCSS phong cách Editorial trong `theme_fashion.scss`: Bo góc sắc nét 2px, thẻ bài viết hover đổ bóng nhẹ, typography Plus Jakarta Sans & Inter.
  - Chuẩn hóa Menu điều hướng 100% tiếng Việt: `Trang Chủ`, `Cửa Hàng Thời Trang`, `Lookbook Editorial`, `Xu Hướng & Cẩm Nang`, `Liên Hệ`.
  - Bộ 10 Test Cases tự động kiểm thử độc lập (`addons/wbh_core/scripts/test_web2_suite.py`) đạt 10/10 PASS (100%).
- [x] **Kiểm thử trọn vẹn thao tác CRUD** (Tạo mới ➜ Sửa giá/ảnh ➜ Ẩn/Hiện ➜ Lưu trữ & Xóa nháp + Unit tests) trên môi trường Docker cô lập.

---

### GIAI ĐOẠN 2 — Bộ lọc Sản phẩm Linh động 100%, Không Hardcode (`100%`)

> **NGUYÊN TẮC CỨNG CỦA GIAI ĐOẠN 2 (TUYỆT ĐỐI KHÔNG HARDCODE)**  
> **Cấm tuyệt đối** viết cứng tên nhân vật (*Bakugo, Todoroki...*), tên bộ Anime (*MHA...*), loại sản phẩm (*Doll, Off...*) hay trạng thái (*Giảm giá...*) trong code XML/Python/JS.  
> Mọi tiêu chí lọc ngoài trang `/shop` **BẮT BUỘC tự động sinh ra** từ dữ liệu chủ shop tạo và tích chọn lúc thêm/sửa sản phẩm. Nhãn/nhân vật nào chưa có sản phẩm đang đăng bán thì tự ẩn, ngay khi chủ shop gắn cho sản phẩm đầu tiên thì tự động hiện lên bộ lọc!

#### 2.1. Bốn trục bộ lọc động hoàn toàn
1. **Lọc theo Khoảng giá (Dynamic Price Filter)**:
   - Thanh trượt kéo `Từ giá – Đến giá` tự động co giãn theo mức giá `Min – Max` thực tế của các sản phẩm đang bán trên website.
   - Hỗ trợ thêm các nút bấm nhanh khoảng giá (VD: *Dưới 50k · 50k–150k · 150k–300k · Trên 300k*) cấu hình động trong Backend, không viết cứng trong template.
2. **Lọc theo Nhãn Trạng thái / Ưu đãi động (`Dynamic Filter Tags` — đúng ví dụ của Sếp)**:
   - Xây dựng từ `product.tag` (gắn cờ `wbh_show_in_filter = True` và màu sắc huy hiệu `wbh_tag_color`).
   - **Cách vận hành cho chủ shop**: Khi thêm hoặc sửa sản phẩm (VD: *Búp bê Bakugo 20cm*), chủ shop chỉ cần tích chọn nhãn **`Đang giảm giá`** (hoặc tự tạo thêm bất kỳ nhãn mới nào ngay tại ô nhập như `Hàng hiếm / Secret`, `Pre-order`, `Hàng sẵn`, `Mới về`, `Pass lỗ`) ➜ Ngoài trang `/shop` tự động xuất hiện mục lọc tương ứng (kèm số lượng món khớp) và tự gắn huy hiệu màu lên thẻ sản phẩm.
   - Hỗ trợ thêm quy tắc tiện lợi: nếu sản phẩm có *Giá gốc > Giá bán*, có thể gợi ý/tự động gắn vào nhóm *Đang giảm giá*.
3. **Lọc theo Nhân vật & Bộ Anime (`No-Variant Attributes`)**:
   - Dùng `product.attribute` với chế độ **`create_variant = 'no_variant'`** (thuộc tính chỉ dùng để mô tả & lọc, **không** đẻ ra biến thể SKU phức tạp).
   - Khi đăng sản phẩm mới của nhân vật/bộ phim nào (VD gõ thêm `Gojo Satoru` hoặc `Jujutsu Kaisen`), hệ thống tự ghi nhận vào bộ lọc **Nhân vật** và **Bộ Anime** ngoài `/shop` ngay lập tức.
4. **Lọc theo Phân loại hàng (`Doll` / `Goods Off` / `Fanmade` / `Card` / `Badge` / `Outfit`)**:
   - Kết hợp **Danh mục Website đa cấp** (`product.public.category` — do chủ shop tự thêm/sửa/xóa/sắp xếp thứ tự) và thuộc tính phân loại động `no_variant` (VD phân loại *Hàng Chính Hãng / Official Goods* vs *Cotton Doll* vs *Fanmade*).

#### 2.2. Trải nghiệm lọc mượt cho người mua
- Cho phép **lọc kết hợp nhiều điều kiện cùng lúc** (VD: `Nhân vật: Bakugo` + `Loại: Cotton Doll` + `Ưu đãi: Đang giảm giá` + `Giá: 200k–400k`).
- Hiển thị thanh **Chip bộ lọc đang chọn** ngay đầu danh sách sản phẩm kèm dấu `×` để bỏ từng điều kiện hoặc bấm *Xóa tất cả* trong 1 chạm.
- Giao diện ngăn kéo trượt (**Offcanvas Drawer Filter**) tối ưu ngón tay trên điện thoại (`touch target >= 44px`), dùng biểu tượng **Lucide** + chuyển động mượt **GSAP** đạt `0` lỗi `Impeccable`, kèm sắp xếp động (*Mới nhất · Giá thấp ➜ cao · Giá cao ➜ thấp*).

#### 2.3. Checklist tiến độ Giai đoạn 2
- [x] Khởi tạo khung Danh mục Website (`product.public.category`) và 7 Thuộc tính mẫu trong `wbh_core`.
- [x] Bật sẵn sidebar danh mục & thuộc tính trong `theme_gift_store/data/presets.xml`.
- [x] Khởi tạo sẵn dữ liệu 2 thuộc tính `no_variant` thực tế (*Bộ Phim (Anime)* và *Nhân Vật (Bias)*) khi nạp 10 lô sản phẩm Facebook để chuẩn bị cho bộ lọc động.
- [x] Mở rộng `product.tag` trong `wbh_core`: thêm cờ `wbh_show_in_filter`, `wbh_badge_hex`, `wbh_filter_group` và hiển thị ngay ô chọn nổi bật khi thêm/sửa sản phẩm.
- [x] Tạo model `wbh.price.range` (`data/wbh_filter_data.xml` `noupdate="1"`) cùng các thuộc tính `no_variant` chuẩn cho Anime Goods giúp gõ mới nhân vật trực tiếp ngay lúc up SP mà không sinh SKU thừa.
- [x] Controller `WbhWebsiteSale` (`controllers/shop.py`) & Template `/shop` đọc động **nhãn `product.tag` + thuộc tính `no_variant` + khoảng giá + Đang giảm giá** (tự ẩn nhóm rỗng `count == 0`, đếm số SP thực tế chống N+1, hỗ trợ lọc nhiều tiêu chí đồng thời).
- [x] Thiết kế UI ngăn kéo lọc Mobile (Offcanvas) + dải Chip bộ lọc đang áp dụng (`×` & `Xóa tất cả`) + tối đa 2 Huy hiệu badge trên thẻ sản phẩm.
- [x] Kiểm thử: `TestWbhShopDynamicFilters` kiểm chứng thêm tag / khoảng giá mới ➜ `/shop` tự hiện, ẩn SP ➜ tự ẩn 100%.

---

### GIAI ĐOẠN 3 — Tương tác & Tư vấn Chốt đơn 3 Kênh: Web · Facebook · Zalo (`100%`)

**Mục tiêu**: Khách hàng đang xem bất kỳ món đồ nào muốn hỏi tình trạng (cond card, quay video doll, mặc thử outfit, chốt đơn nhanh) đều có thể liên hệ ngay với shop qua **đúng 3 kênh quen thuộc** và chủ shop trả lời được thuận tiện:

#### 3.1. Chi tiết 3 kênh tương tác
1. **Kênh 1 — Chat trực tiếp ngay trên Website (`Odoo Livechat`)**:
   - Khách bấm là chat được ngay trên trình duyệt điện thoại/máy tính mà **không cần đăng nhập tài khoản**.
   - Tin nhắn báo trực tiếp về màn hình quản trị Odoo (`Discuss / Livechat`) để chủ shop hoặc nhân viên trả lời tức thì.
   - Tự động đính kèm **tên + link sản phẩm khách đang xem** vào tin nhắn đầu tiên để shop biết ngay khách hỏi món nào.
   - Khi shop offline ngoài giờ, khung chat tự hiển thị lời nhắn hẹn phản hồi kèm gợi ý chuyển sang Facebook/Zalo.
2. **Kênh 2 — Facebook Messenger (`m.me/...`)**:
   - Nút bấm mở thẳng khung chat Fanpage / Facebook cá nhân của shop (mở app Messenger trên điện thoại hoặc tab mới trên máy tính).
   - Hỗ trợ nút phụ *"Chép tên & link sản phẩm"* (hoặc pre-fill tin nhắn) để khách dán gửi qua Messenger hỏi hàng trong 1 giây.
3. **Kênh 3 — Zalo (`zalo.me/...`)**:
   - Nút bấm mở thẳng cửa sổ chat Zalo / Zalo OA của shop trên cả Mobile & Desktop.

#### 3.2. Bố cục hiển thị & Cấu hình động
- **Trên trang Chi tiết sản phẩm (Product Detail)** và **Giỏ hàng**: Hiển thị cụm **3 nút hành động rõ ràng** (*Chat tại Web · Nhắn Facebook · Nhắn Zalo*) ngay dưới nút Mua hàng.
- **Nút nổi đa kênh (Floating 3-in-1 Contact Widget)**: Gọn gàng ở góc màn hình, dùng icon **Lucide** sắc nét và hiệu ứng xòe mượt **GSAP** (Web Chat / Messenger / Zalo), vùng chạm `>= 44px`, tính toán vị trí chuẩn để không đè lên nút cuộn `#o_footer_scrolltop` hay Sticky Bottom Bar trên điện thoại (đạt `Impeccable` & `Front-End Checklist`).
- **Cấu hình không hardcode**: Bổ sung các trường cấu hình ngay trong *Website ➜ Cấu hình ➜ Thông tin liên hệ 3 kênh* (Link Facebook Messenger, Link/SĐT Zalo, Bật/Tắt từng kênh, Câu chào gợi ý).

#### 3.3. Checklist tiến độ Giai đoạn 3
- [x] Cài đặt sẵn module chuẩn `im_livechat` & `website_livechat` trong Odoo 19.0 Community.
- [x] Gắn nút Zalo cơ bản ở Topbar và Footer của `theme_gift_store`.
- [x] Bổ sung trường cấu hình 3 kênh động trên model `website` (`wbh_fb_messenger_url`, `wbh_support_zalo_url`, `wbh_livechat_enabled`, `wbh_contact_prompt`).
- [x] Tạo Hộp tư vấn 3 kênh (*Chat tại Web · Nhắn Facebook · Nhắn Zalo · Chép tên & link SP*) trên trang Chi tiết sản phẩm (PDP) và Giỏ hàng (`/shop/cart`) cho cả `theme_gift_store` & `theme_fashion_store`.
- [x] Thiết kế Widget Liên hệ nổi 3 trong 1 responsive mobile (đặt `bottom: 88px` không đè `#o_footer_scrolltop` và sticky bar) + tự chép tên/link SP & mở Odoo Livechat trong Shadow DOM.
- [x] Kiểm thử luồng khách bấm cả 3 kênh trên Mobile (`390x844`) & Desktop (`1440x900`).

---

### GIAI ĐOẠN 4 — Thanh toán & Vận chuyển (`100%`)

**Mục tiêu**: Hoàn thiện luồng thanh toán tiện lợi, miễn phí lâu dài cho shop cá nhân/D2C và tự động hóa tính phí – tạo đơn vận chuyển nội địa Việt Nam.

#### 4.1. Thanh toán (`wbh_payment_vietqr`)
- **VietQR động chuẩn EMVCo / Napas 247**: Tự sinh mã QR chuyển khoản ngay trong Python/Odoo (miễn phí 100%, hỗ trợ mọi ngân hàng Việt Nam), tự điền sẵn số tài khoản chủ shop, **đúng số tiền đơn hàng** và **nội dung chuyển khoản chứa mã đơn** để không chuyển nhầm.
- **Đối soát tự động (Webhook)**: Tích hợp sẵn Adapter **SePay Free** (mở sẵn interface cho PayOS / Casso) nhận biến động số dư và tự động xác nhận đơn hàng đã thanh toán (*Idempotent — chống xác nhận trùng*).
- **Thanh toán khi nhận hàng (`COD`) & Quy tắc đặt cọc**:
  - Hỗ trợ bật/tắt COD linh hoạt theo từng sản phẩm hoặc giá trị đơn (VD: cho COD với hàng có sẵn, bắt buộc chuyển khoản cọc trước với đơn Pre-order hoặc đơn giá trị lớn).

#### 4.2. Vận chuyển & Gom đơn (`wbh_delivery_vn`)
- **Địa giới hành chính Việt Nam 3 cấp**: Tỉnh/Thành phố ➜ Quận/Huyện ➜ Phường/Xã rõ ràng khi khách nhập địa chỉ giao hàng.
- **Chính sách Ship nội bộ / Đồng giá & Gom đơn**:
  - Cấu hình phí ship đồng giá (VD nội thành 20k, tỉnh 30k), tự động **Freeship** khi đạt giá trị đơn tối thiểu.
  - Tùy chọn **"Gom đơn / Giữ hàng tại shop" (`0đ ship`)**: Phục vụ khách mua card/badge nhỏ lẻ muốn giữ đơn chờ gộp chung chuyến ship sau *(đặc thù cực kỳ cần thiết của Anime Goods Shop)*.
- **Kết nối hãng vận chuyển (`GHN` ➜ `GHTK` & `Viettel Post`)**:
  - Ưu tiên tích hợp **GHN** trước (API miễn phí 100%, có Sandbox test), tự động tính cước phí theo khối lượng/kích thước gói hàng, đẩy tạo mã vận đơn từ Backend và đồng bộ trạng thái hành trình giao hàng.

#### 4.3. Checklist tiến độ Giai đoạn 4
- [x] Thiết kế & xây dựng module `wbh_payment_vietqr` (`v19.0.1.0.0`, `LGPL-3`): EMVCo QR offline (`CRC16-CCITT 0x1021`), SePay Free webhook (`hmac.compare_digest`, idempotent), API polling `/payment/vietqr/status/<ref>` và quy tắc COD/Đặt cọc.
- [x] Thiết kế & xây dựng module `wbh_delivery_vn` (`v19.0.1.0.0`, `LGPL-3`): Địa giới VN 3 cấp (`wbh.vn.province`/`district`/`ward` + cascade checkout), Đồng giá/Freeship/Gom đơn 0đ (`wbh_is_hold_order`) và API GHN Sandbox/Prod kèm fallback.
- [x] Sẵn sàng hook mở rộng GHTK / Viettel Post & tra cứu mã vận đơn + trạng thái Gom đơn 0đ ngay trên trang tài khoản khách hàng (Portal `/my/orders/<id>`).
- [x] Kiểm thử unit tests (`test_vietqr.py`, `test_delivery_vn.py`) & luồng checkout đạt chuẩn **Lucide**, vùng chạm `>= 44px` và `Impeccable` `0` lỗi trên code mới.
- [x] **Triển khai trọn bộ CR-01..CR-10 Manh Dao Dao (`v0.4.1`)**: Form checkout 3 ô tối giản, Phí gói 5.000đ thay thuế, ĐVVC Viettel Post duy nhất (12k–20k), tắt hoàn toàn COD, hỗ trợ Upload bill CK.
- [x] **Cấu hình VietQR Vietcombank chính thức (`v0.4.2`)**: Gắn tài khoản VCB `1044819384` (BIN `970436`), chủ TK `DAO DRUH SI MANH`, tự động sinh mã VietQR Napas 247 chính xác số tiền và cú pháp `WBH...`.
- [x] **Tích hợp Ngân hàng giả lập Test Sandbox 1-Click (`v0.4.3`)**: Nút test `⚡ Mô phỏng chuyển tiền thành công (Test Local)` trên `/payment/status`, endpoint backend `POST /payment/vietqr/mock_bank_transfer`, và bộ script test 1-click `scripts/mock_bank_payment.ps1` / `scripts/mock_bank_payment.py`.
- [x] **Tự động hóa triển khai Linux 1 lệnh**: File `scripts/deploy_linux_server.sh` tự động pull, migrate DB, đồng bộ logo/favicon và dọn asset cache.

---

## 3. Ghi Chú Vận Hành & Đồng Bộ

- **Mọi phát triển UI ở cả 4 giai đoạn** bắt buộc tuân thủ **100% Odoo 19.0 Community (`LGPL-3`)**, kích hoạt skill `360-frontend-polish` (**Lucide** + **GSAP** + **UI UX Pro Max** + **Front-End Checklist** + kiểm định `Impeccable` `0` lỗi) và quy trình `Dev Local ➜ Git Commit & Push (Na_website.git) ➜ Pull & Upgrade trên Local Server (100.64.56.52)`.
- Sau mỗi hạng mục hoàn thành trong checklist ở trên, cập nhật lại `% tiến độ` và dấu `[x]` trực tiếp trong file này kèm [CHANGELOGS.md](file:///F:/BACKUP_LINUX/web_ban_hang/docs/CHANGELOGS.md).

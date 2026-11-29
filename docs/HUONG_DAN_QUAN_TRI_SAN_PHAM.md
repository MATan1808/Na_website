# CẨM NANG HƯỚNG DẪN QUẢN TRỊ SẢN PHẨM — ODOO 19.0 COMMUNITY
## Hệ Thống 2 Cửa Hàng: Manh Dao Dao Anime Goods (Web 1) & Thời Trang Lookbook (Web 2)

> **Dành cho**: Chủ shop, Quản lý cửa hàng, Nhân viên phụ trách đăng bán & kho vận.  
> **Địa chỉ quản trị Backend**: [http://localhost:1901/web/login](http://localhost:1901/web/login) *(hoặc theo IP/Domain do admin cung cấp)*  
> **Video Hướng Dẫn Thực Hành Trực Quan (1080p kèm Voiceover)**: `F:\BACKUP_LINUX\web_ban_hang\docs\video_assets\huong_dan_quan_tri_san_pham.mp4` (Thời lượng 2 phút 6 giây).  
> **Nguyên tắc cốt lõi**: Bộ lọc trên website là **TỰ ĐỘNG 100%**. Sản phẩm được gắn Danh mục, Nhãn (Tag), Thuộc tính và Giá gì thì ngoài website sẽ tự động hiển thị tương ứng, không cần can thiệp code.

---

## MỤC LỤC
1. [Cách Đăng Nhập Trang Quản Trị](#1-cách-đăng-nhập-trang-quản-trị)
2. [Khu Vực Quản Trị Chuyên Dụng: Menu "2 Cửa Hàng (WBH)"](#2-khu-vực-quản-trị-chuyên-dụng-menu-2-cửa-hàng-wbh)
3. [Quy Trình 6 Bước Thêm Mới Sản Phẩm](#3-quy-trình-6-bước-thêm-mới-sản-phẩm)
4. [Hướng Dẫn Thêm Biến Thể Sản Phẩm (Nhiều Deal / Size / Màu / Phân Loại)](#4-hướng-dẫn-thêm-biến-thể-sản-phẩm-nhiều-deal--size--màu--phân-loại)
5. [Hướng Dẫn Chỉnh Sửa Sản Phẩm](#5-hướng-dẫn-chỉnh-sửa-sản-phẩm)
   - [Cách 1: Sửa chi tiết trong từng sản phẩm](#cách-1-sửa-chi-tiết-trong-từng-sản-phẩm)
   - [Cách 2: Sửa nhanh hàng loạt qua bảng "Sửa nhanh Giá & Nhãn" (< 60 giây/món)](#cách-2-sửa-nhanh-hàng-loạt-qua-bảng-sửa-nhanh-giá--nhãn--60-giâymón)
   - [Cách cập nhật Tồn kho / Số lượng hàng có sẵn](#cách-cập-nhật-tồn-kho--số-lượng-hàng-có-sẵn)
6. [Hướng Dẫn Xóa, Ẩn hoặc Lưu Trữ (Archive) Sản Phẩm](#6-hướng-dẫn-xóa-ẩn-hoặc-lưu-trữ-archive-sản-phẩm)
   - [Phân biệt: Ẩn tạm thời vs Lưu trữ vs Xóa hẳn](#phân-biệt-ẩn-tạm-thời-vs-lưu-trữ-vs-xóa-hẳn)
7. [Xử Lý Các Sản Phẩm Do AI Nạp Sẵn Trên Web (Seed Data)](#7-xử-lý-các-sản-phẩm-do-ai-nạp-sẵn-trên-web-seed-data)
8. [Những Lưu Ý Quan Trọng Để Website Hiển Thị Chuẩn Đẹp](#8-những-lưu-ý-quan-trọng-để-website-hiển-thị-chuẩn-đẹp)

---

## 1. CÁCH ĐĂNG NHẬP TRANG QUẢN TRỊ

1. Mở trình duyệt web (Chrome, Edge, Cốc Cốc, Safari...).
2. Truy cập vào đường dẫn đăng nhập:
   - **Máy chủ nội bộ / Local**: `http://localhost:1901/web/login` *(hoặc `http://100.64.56.52:1901/web/login` qua Tailscale)*.
   - **Khi đã gắn tên miền chính thức**: `https://manhdaodao.<tên_miền>/web/login`.
3. Nhập **Email / Tên đăng nhập** và **Mật khẩu** tài khoản quản trị viên do shop cấp.
4. Bấm **Đăng nhập**.

---

## 2. KHU VỰC QUẢN TRỊ CHUYÊN DỤNG: MENU "2 CỬA HÀNG (WBH)"

Ngay trên thanh điều hướng đầu trang (hoặc bấm vào biểu tượng menu 9 chấm ở góc trái trên), shop sẽ thấy một menu chuyên dụng được thiết kế riêng: **`2 Cửa Hàng (WBH)`**.

Toàn bộ công cụ quản lý bán hàng nằm gọn tại đây:
- **`Sản phẩm Web 1 — Quà tặng`**: Quản lý toàn bộ Anime Goods, Búp bê Doll 20cm, Card bo góc, Huy hiệu Can Badge, Blind Box của shop Manh Dao Dao.
- **`Sản phẩm Web 2 — Thời trang`**: Quản lý quần áo, váy, đồ unisex, lookbook thời trang.
- **`Sửa nhanh Giá & Nhãn`**: Màn hình bảng dạng Excel — sửa giá bán, giá gạch ngang, tags và bật/tắt đăng bán hàng loạt siêu tốc trong dưới 60 giây.
- **`Danh mục Website`**: Cây thư mục ngành hàng hiển thị trên thanh menu ngoài website.
- **`Thuộc tính & Biến thể`**: Quản lý các nhóm lựa chọn như *Loại goods (Doll, Card, Badge...)*, *Size (S, M, L...)*, *Màu sắc*.
- **`Nhãn lọc Sản phẩm (Tags)`**: Quản lý các huy hiệu như *Hot, Sale, New, Tên nhân vật (Bakugo, Todoroki...)*.
- **`Khoảng giá lọc nhanh`**: Cấu hình các nút lọc giá (Dưới 50k, 50k - 100k, v.v.).
- **`Đơn hàng 2 Website`**: Xem và xử lý các đơn hàng khách vừa đặt qua mạng.

---

## 3. QUY TRÌNH 6 BƯỚC THÊM MỚI SẢN PHẨM

Khi có hàng mới về cần đăng lên website, thực hiện tuần tự 6 bước sau:

### Bước 1: Mở màn hình Thêm mới
- Vào menu **`2 Cửa Hàng (WBH)`** ➜ Bấm vào **`Sản phẩm Web 1 — Quà tặng`** *(hoặc Web 2 nếu là quần áo)*.
- Bấm nút **`Mới`** (hoặc `New`) ở góc trên bên trái màn hình.

### Bước 2: Điền thông tin cơ bản
1. **Tên sản phẩm**: Đặt tên rõ ràng, thu hút.
   - *Ví dụ Web 1*: `Búp Bê Bông Cotton Doll 20cm Bakugo Katsuki (Kèm Outfit Zip)`.
   - *Ví dụ Web 2*: `Áo Thun Cotton 250gsm Form Oversize Tối Giản Basic`.
2. **Ảnh đại diện chính**:
   - Ở góc trên bên phải khung thông tin có một khung vuông hình máy ảnh.
   - Bấm vào biểu tượng cây bút chì để tải ảnh đại diện đẹp nhất của sản phẩm lên.
   - *Mẹo*: Ảnh nên là hình vuông (tỷ lệ `1:1`) cho Web 1 Anime, hoặc hình chữ nhật đứng (`3:4`) cho Web 2 Thời trang.
3. **Giá bán (list_price)**:
   - Nhập số tiền bán thực tế cho khách (Ví dụ: `250000` = 250.000 đ).
4. **Loại sản phẩm (Product Type)**:
   - Mặc định là **`Hàng có thể lưu kho`** (Storable Product) để theo dõi số lượng tồn kho và tạo phiếu xuất kho khi khách mua.

### Bước 3: Thiết lập Đăng bán & Giá khuyến mãi (Nhóm "Thông tin Đăng bán WBH")
Ngay trong tab **`Thông tin chung`**, hệ thống đã gom sẵn khối **`Thông tin Đăng bán WBH`**:

1. **Cửa hàng đăng bán (`wbh_store_scope`)**:
   - Chọn:
     + `Web 1 — Quà tặng`: Chỉ xuất hiện trên website Manh Dao Dao Anime Goods.
     + `Web 2 — Thời trang`: Chỉ xuất hiện trên website Cửa hàng Thời trang Lookbook.
     + `Hiển thị Cả 2 Website`: Xuất hiện trên cả 2 website.
2. **Giá gốc (gạch ngang) (`compare_list_price`)**:
   - Nếu sản phẩm đang sale, nhập mức giá ban đầu trước khi giảm (Ví dụ: `320000`).
   - **Tự động hóa**: Hệ thống sẽ **tự động tính phần trăm giảm giá** (Ví dụ: `-22%`) và ngoài website sẽ tự hiện huy hiệu giảm giá màu đỏ kèm gạch ngang giá gốc. Nếu không giảm giá, để trống ô này.
3. **Danh mục Website (`public_categ_ids`)**:
   - Bấm chọn danh mục tương ứng (Ví dụ: `Búp Bê Bông (Doll 20cm)`, `Card Bo Góc & Photocards`, `Huy Hiệu & Can Badge`...).
   - *Lưu ý*: Có thể chọn 1 hoặc nhiều danh mục nếu sản phẩm thuộc cả combo.
4. **Nhãn lọc Sản phẩm (`product_tag_ids`)**:
   - Gắn các tag để khách lọc nhanh ngoài web (Ví dụ: `Mới Về`, `Hàng Hot`, `Bakugo Katsuki`, `Todoroki Shoto`...).
   - Nếu chưa có tag mong muốn, gõ tên tag mới và nhấn `Tạo` (Create) ngay tại chỗ.

### Bước 4: Thêm tóm tắt nổi bật & Lưu ý bảo quản
1. **Điểm nổi bật ngắn**:
   - Điền 1 dòng tóm tắt đắt giá nhất (Ví dụ: `Bông PP siêu mềm, tặng kèm outfit áo khoác zip thể thao`). Dòng này sẽ hiển thị ngay dưới tên sản phẩm để khách đọc nhanh.
2. **Hướng dẫn bảo quản / Lưu ý**:
   - Ghi chú các điều kiện bảo quản hoặc quy định của shop (Ví dụ: `Hàng mddf sẽ note rõ · Giặt tay bằng nước mát · Quay video 6 mặt khi unbox hàng`). Nội dung này sẽ hiển thị trong khung đóng/mở (accordion) ở trang chi tiết sản phẩm.

### Bước 5: Đăng Album ảnh chi tiết (Nhiều ảnh)
- Kéo xuống mục **`Album ảnh sản phẩm`** ngay bên dưới.
- Bấm vào nút **`Thêm ảnh`**.
- Có thể chọn cùng lúc nhiều ảnh chi tiết góc chụp khác nhau, ảnh mặt trước, mặt sau, cận cảnh chất liệu.
- Hệ thống hỗ trợ xem trước thumbnail mượt mà và tự tối ưu hiển thị nhanh.

### Bước 6: Bật Đăng bán lên Website (Publish)
- Tìm công tắc **`Đã đăng bán`** (`is_published`):
  - Gạt công tắc sang màu **Xanh (Bật)**.
- Bấm biểu tượng **Đám mây lưu** (hoặc Odoo tự động lưu sau khi rời con trỏ chuột).
- Để kiểm tra thực tế: Bấm vào nút thông minh **`Xem trên Website`** ở góc trên bên phải màn hình để xem sản phẩm vừa đăng trông như thế nào ngoài đời thực.

---

## 4. HƯỚNG DẪN THÊM BIẾN THỂ SẢN PHẨM (NHIỀU DEAL / SIZE / MÀU / PHÂN LOẠI)

Áp dụng cho các sản phẩm có nhiều lựa chọn khác nhau (Ví dụ: Búp bê có lựa chọn "Chỉ Body" hoặc "Full Set"; hoặc Quần áo có Size S, M, L, XL; hoặc Deal chia lẻ A, B, C):

1. Trong giao diện chỉnh sửa sản phẩm, chuyển sang tab **`Thuộc tính & Biến thể`** (Attributes & Variants).
2. Bấm dòng **`Thêm một dòng`**:
   - **Cột Thuộc tính**: Chọn thuộc tính có sẵn, ví dụ:
     + `Loại goods` (cho Web 1): Chọn các giá trị như `DOLL`, `CARD`, `BADGE`, `STANDEE`...
     + `Kích thước / Size` (cho Web 2): Chọn `S`, `M`, `L`, `XL`.
     + `Màu sắc`: Chọn `Đen`, `Trắng`, `Be`...
   - **Cột Giá trị**: Bấm vào để chọn các lựa chọn cụ thể mà sản phẩm này có.
3. **Cài đặt Giá cộng thêm (Chênh lệch giá cho từng biến thể)**:
   - Bấm vào nút **`Định cấu hình`** (Configure) ngay cạnh dòng thuộc tính, hoặc bấm nút **`Giá phụ`** (Extra Prices).
   - Ví dụ: Giá gốc sản phẩm là `280.000 đ` (Chỉ Body Bông).
     + Biến thể "Chỉ Body": Phụ thu `0 đ` ➜ Giá bán: `280.000 đ`.
     + Biến thể "Full Set Kèm Đồ": Phụ thu `+100.000 đ` ➜ Ngoài web khách chọn vào sẽ tự nhảy giá `380.000 đ`.
4. Khi thêm xong, Odoo sẽ tự động sinh ra các phiên bản sản phẩm con tương ứng trong kho.

---

## 5. HƯỚNG DẪN CHỈNH SỬA SẢN PHẨM

### Cách 1: Sửa chi tiết trong từng sản phẩm
1. Vào menu **`2 Cửa Hàng (WBH)` ➜ `Sản phẩm Web 1`** (hoặc Web 2).
2. Dùng thanh tìm kiếm gõ tên sản phẩm, mã SKU hoặc tên nhân vật.
3. Bấm vào sản phẩm cần sửa.
4. Bấm trực tiếp vào các ô thông tin để sửa:
   - Đổi giá bán, cập nhật giá gốc gạch ngang.
   - Thêm/bớt ảnh trong album ảnh.
   - Thay đổi danh mục hoặc gắn thêm tag.
   - Tắt/bật công tắc `Đã đăng bán`.
5. Hệ thống tự động lưu lại.

---

### Cách 2: Sửa nhanh hàng loạt qua bảng "Sửa nhanh Giá & Nhãn" (< 60 giây/món)
Đây là tính năng độc quyền cực nhanh được tối ưu cho shop:

1. Vào menu **`2 Cửa Hàng (WBH)` ➜ `Sửa nhanh Giá & Nhãn`**.
2. Một bảng danh sách đầy đủ sản phẩm sẽ hiện ra giống hệt phần mềm Excel:
   - **Cột Giá bán**: Bấm thẳng vào số tiền để gõ giá mới.
   - **Cột Giá gốc**: Bấm để sửa giá gạch ngang (khuyến mãi).
   - **Cột % Giảm**: Tự động tính toán lại ngay tức thì.
   - **Cột Danh mục Web & Nhãn Tags**: Bấm vào để thêm/xóa tag trực tiếp trên từng dòng.
   - **Cột Đã đăng bán**: Gạt bật/tắt xanh/xám ngay trên dòng mà không cần mở form chi tiết.
   - **Cột kéo thả thứ tự (`website_sequence`)**: Bấm giữ vào biểu tượng 6 chấm ở đầu dòng và kéo thả lên/xuống để đổi thứ tự ưu tiên hiển thị trước/sau ngoài trang chủ!
3. Bấm ra ngoài là hệ thống tự lưu xong. Có thể sửa 20 sản phẩm chỉ trong 1 - 2 phút.

---

### Cách cập nhật Tồn kho / Số lượng hàng có sẵn
Nếu sản phẩm được quản lý theo số lượng có sẵn trong kho:

1. Mở chi tiết sản phẩm.
2. Ở góc trên bên phải màn hình có nút thống kê **`Số lượng thực tế`** (On Hand) hoặc **`Cập nhật số lượng`** (Update Quantity).
3. Bấm vào nút này:
   - Nhập số lượng thực tế shop đang có sẵn (Ví dụ: `15`).
   - Bấm **`Áp dụng`** (Apply).
4. Ngoài website, khi khách đặt hết số lượng tồn kho này thì hệ thống sẽ tự động báo hết hàng hoặc cảnh báo theo thiết lập.

---

## 6. HƯỚNG DẪN XÓA, ẨN HOẶC LƯU TRỮ (ARCHIVE) SẢN PHẨM

Khi một sản phẩm hết hàng hoặc ngừng bán, việc xử lý đúng cách rất quan trọng để tránh làm hỏng các đơn hàng cũ trong quá khứ:

### Phân biệt: Ẩn tạm thời vs Lưu trữ vs Xóa hẳn

| Hành động | Thao tác | Khi nào nên dùng? | Kết quả |
|---|---|---|---|
| **1. Ẩn Tạm Thời (Unpublish)** | Gạt tắt công tắc **`Đã đăng bán`** (`is_published` = Xám) | Hết hàng tạm thời, hoặc đang chuẩn bị soạn thông tin chưa muốn khách thấy. | Sản phẩm biến mất khỏi website bán hàng. Trong trang quản trị Admin vẫn thấy và sửa bình thường. Khi có hàng lại chỉ cần gạt Bật là xong. |
| **2. Lưu Trữ (Archive) — KHUYÊN DÙNG NHẤT** | Bấm menu bánh răng **`Hành động`** (Action) ➜ Chọn **`Lưu trữ`** (Archive) | Sản phẩm ngừng kinh doanh hẳn, không bán nữa. | Sản phẩm biến mất hoàn toàn khỏi website và khỏi danh sách quản trị mặc định. **Lịch sử các đơn hàng cũ mà khách từng mua món này vẫn giữ nguyên vẹn 100%**. Khi cần có thể lọc "Bao gồm lưu trữ" để khôi phục lại bất kỳ lúc nào. |
| **3. Xóa Vĩnh Viễn (Delete)** | Bấm menu bánh răng **`Hành động`** ➜ Chọn **`Xóa`** (Delete) | Chỉ dùng khi **vừa tạo nhầm sản phẩm và CHƯA TỪNG có khách nào đặt mua**. | Xóa sạch hoàn toàn khỏi cơ sở dữ liệu. **LƯU Ý**: Nếu sản phẩm đã từng có khách đặt đơn (kể cả đơn nháp hay phiếu kho), Odoo sẽ **chặn lại và báo lỗi không cho xóa** để bảo vệ dữ liệu kế toán và kho vận. Lúc này bắt buộc phải dùng tính năng **Lưu trữ**. |

### Cách Khôi phục một sản phẩm đã Lưu trữ:
1. Vào màn hình danh sách sản phẩm.
2. Trên thanh tìm kiếm, bấm vào biểu tượng lọc (hình phễu) ➜ Chọn **`Lưu trữ`** (Archived).
3. Bấm vào sản phẩm muốn lấy lại ➜ Bấm menu **`Hành động`** ➜ Chọn **`Bỏ lưu trữ`** (Unarchive).

---

## 7. XỬ LÝ CÁC SẢN PHẨM DO AI NẠP SẴN TRÊN WEB (SEED DATA)

Hiện tại trên website có một số sản phẩm và bài viết do AI nạp sẵn để làm mẫu giao diện ban đầu (10 lô hàng FB `MDD-FB-001` đến `MDD-FB-010` và các món mẫu thời trang). Khi shop bắt đầu bán hàng thật, shop có 2 cách xử lý:

### Cách A: Tận dụng sửa lại sản phẩm mẫu (Nhanh nhất)
1. Vào **`2 Cửa Hàng (WBH)` ➜ `Sản phẩm Web 1 — Quà tặng`**.
2. Bấm vào một sản phẩm mẫu bất kỳ (Ví dụ: `MDD-FB-001`).
3. Đổi tên sản phẩm thành tên hàng thật của shop.
4. Đổi ảnh đại diện và thêm ảnh thật của shop vào mục Album ảnh.
5. Cập nhật lại giá bán và giá gốc.
6. Gạt công tắc `Đã đăng bán` sang màu Xanh.
7. Bấm Lưu là sản phẩm thật của shop sẽ thay thế vị trí của sản phẩm mẫu ngay lập tức.

### Cách B: Ẩn hoặc Lưu trữ toàn bộ hàng mẫu của AI để bắt đầu từ con số 0
Nếu shop muốn xóa trắng dữ liệu mẫu để tự tay thêm mới 100% sản phẩm của mình:
1. Vào **`2 Cửa Hàng (WBH)` ➜ `Sản phẩm Web 1 — Quà tặng`**.
2. Bấm chuyển sang dạng xem **Danh sách** (biểu tượng các dòng kẻ ở góc trên bên phải màn hình).
3. Tích chọn ô vuông ở đầu bảng để **chọn tất cả các sản phẩm**.
4. Bấm vào menu **`Hành động`** (Action) ở giữa thanh công cụ đầu bảng.
5. Chọn **`Lưu trữ`** (Archive) và bấm Xác nhận.
6. Ngay lập tức toàn bộ hàng mẫu sẽ được ẩn đi sạch sẽ. Giao diện quản trị sẽ trống hoàn toàn sẵn sàng để shop bấm nút **`Mới`** và đăng hàng thật.

---

## 8. NHỮNG LƯU Ý QUAN TRỌNG ĐỂ WEBSITE HIỂN THỊ CHUẨN ĐẸP

1. **Quy chuẩn tỷ lệ ảnh**:
   - **Web 1 (Manh Dao Dao Anime Goods)**: Toàn bộ thẻ sản phẩm được thiết kế chuẩn khung vuông **`1:1`** (Ví dụ kích thước: `800x800 px` hoặc `1000x1000 px`). Hãy chụp hoặc crop ảnh vuông để búp bê bông, card và goods không bị cắt lẹm.
   - **Web 2 (Thời trang Lookbook)**: Thiết kế chuẩn khung dọc Editorial **`3:4`** (Ví dụ: `750x1000 px` hoặc `900x1200 px`) để tôn dáng người mẫu và form quần áo.
2. **Cơ chế tính phần trăm giảm giá tự động**:
   - Chỉ cần điền **Giá gốc (gạch ngang)** lớn hơn **Giá bán**, hệ thống sẽ tự động tính phần trăm giảm giá và hiện huy hiệu `-XX%` màu đỏ nổi bật ngoài trang chủ.
   - Tuyệt đối không nhập Giá gốc nhỏ hơn hoặc bằng Giá bán (hệ thống sẽ tự tắt huy hiệu giảm giá).
3. **Bộ lọc trên trang Cửa hàng (`/shop`) tự động cập nhật**:
   - **Bộ lọc Nhãn**: Khi shop gắn tag mới vào sản phẩm, thanh lọc bên trái trang web sẽ tự động xuất hiện tên tag đó. Khi không có sản phẩm nào mang tag đó, bộ lọc sẽ tự động ẩn đi để không bị rác.
   - **Bộ lọc Loại Goods**: Được sinh tự động từ các thuộc tính `Loại goods` (Card, Badge, Doll, Standee...).
   - **Bộ lọc Khoảng giá**: Tự động lọc theo đúng mức giá của sản phẩm đang bán.
4. **Quy định bán hàng & Thông tin liên hệ Web 1**:
   - Web 1 đã được cấu hình hiển thị cố định **4 Quy định bán hàng của Manh Dao Dao** trên trang chi tiết sản phẩm và tự động cộng **Phí gói hàng `5.000 đ/đơn`** vào giỏ hàng.
   - Kênh chốt đơn chính trên Web 1 là **Chat trực tiếp trên Website** và **Facebook Fanpage**. Hãy luôn để ý thông báo chat ở góc dưới màn hình Odoo để phản hồi khách ngay lập tức.
5. **Thanh toán VietQR chính thức**:
   - Mọi đơn hàng trên Web 1 đều tự động sinh mã VietQR Napas 247 chính xác số tiền vào tài khoản Vietcombank của shop:
     + Ngân hàng: **Vietcombank (VCB)**
     + Số tài khoản: **`1044819384`**
     + Tên thụ hưởng: **`DAO DRUH SI MANH`**
     + Nội dung chuyển khoản: Tự động điền dạng **`WBH<Mã_đơn_hàng>`**.
   - Khách chuyển khoản xong có thể tải ảnh chụp màn hình chuyển khoản (bill) trực tiếp lên web. Shop vào đơn hàng trong Odoo sẽ thấy ngay ảnh bill khách gửi đính kèm để xác nhận và đóng hàng giao đi.

---
*Tài liệu được quản lý tập trung bởi AIaC 3.0 — Dự án `web_ban_hang`.*  
*Đường dẫn tệp gốc: `F:\BACKUP_LINUX\web_ban_hang\docs\HUONG_DAN_QUAN_TRI_SAN_PHAM.md`*

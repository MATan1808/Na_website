# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Theme Web 1 — Manh Dao Dao (Boku no Hero Academia Anime Goods Shop)',
    'version': '19.0.1.10.0',
    'category': 'Theme/eCommerce',
    'summary': 'Giao diện Manh Dao Dao - Boku no Hero Academia Anime Goods Shop chuẩn Upgrade-Safe Odoo 19.0 Community',
    'description': """
Theme Web 1 — Manh Dao Dao — Changelog
======================================

v19.0.1.10.0 (2026-11-29)
-------------------------
- [FIX] Sửa triệt để lỗi mất chữ bản quyền chân trang (#bottom.o_footer .o_footer_copyright .text-muted và .o_footer_copyright_name) trên nền xanh navy đậm, đảm bảo tương phản WCAG AAA >= 8.4:1.
- [FIX] Chuẩn hóa nút cuộn đầu trang (#o_footer_scrolltop) tròn đều 44px x 44px với padding 0 và aspect-ratio 1:1 đạt chuẩn touch target >= 44px.
- [FIX] Bổ sung safeguard cưỡng chế tương phản cho class .text-secondary và sửa màu chữ khối điều hướng bài viết tiếp theo trên Blog (#o_wblog_next_container).

v19.0.1.9.0 (2026-11-29)
------------------------
- [REFACTOR] Tinh chỉnh toàn diện giao diện theo bộ tiêu chuẩn Unslopping (9 passes):
  - Xóa bỏ triệt để các ký tự trang trí `✦` và emoji thừa `🍊` trong nội dung mô tả, giữ copy điềm tĩnh và chân thực.
  - Loại bỏ các icon `sparkles` vô cớ trong nút bấm và kicker; thay bằng icon công năng chuẩn xác (`camera`, `box`, `shapes`, `tag`, `arrow-right`).
  - Làm phẳng nút FAB tư vấn, xóa bỏ `linear-gradient` và đổ bóng màu, chuyển sang nền phẳng `#2563EB` và đổ bóng trung tính mềm mại `0 4px 16px rgba(15, 23, 42, 0.18)` đạt tương phản WCAG 5.18:1.

v19.0.1.8.0 (2026-11-29)
------------------------
- [REFACTOR] Lột xác toàn diện giao diện Web 1 theo phong cách Kawaii Anime Blue System dành riêng cho fangirls và cộng đồng yêu thích anime:
  - Màu xanh dương anime tươi sáng làm chủ đạo (#2563EB / #3B82F6) phối cùng xanh navy bầu trời (#1E3A8A) và nền mây pastel ánh xanh (#F0F6FF / #F8FAFD), loại bỏ cảm giác xanh đen tối lạnh.
  - Tích hợp điểm nhấn pastel dễ thương: Sakura Pink (#F43F5E / #FFF1F2) cho huy hiệu giảm giá và ưu đãi, Citrus Tangerine (#FB923C) cho slogan "quýt về ngay 🍊".
  - Bo tròn mềm mại kiểu Bubble/Chibi: Nút bấm và huy hiệu bo tròn viên thuốc (9999px), thẻ sản phẩm bo 18px-20px với shadow êm dịu như mây (cloud shadow).
  - Vi tương tác sinh động: Icon xoay nhẹ 5 độ khi hover thẻ nhóm goods, FAB liên hệ hiệu ứng gradient ánh xanh dịu mắt, toast acrylic navy sang trọng.
  - Đảm bảo 100% chuẩn tương phản WCAG AA >= 4.5:1, giao diện tiếng Việt trong sáng, thân thiện và ấm áp.

v19.0.1.7.0 (2026-11-29)
------------------------
- [NEW] Xây dựng Building Block Showcase 3D Goods Tương Tác (`s_gift_3d_showcase.xml`) theo triết lý Emil Kowalski Interaction Craft & 3D Cylinder Motion:
  - Bố trí 7 mẫu goods tiêu biểu của Manh Dao Dao (Doll 20cm fullset, card bo góc, standee acrylic, badge can...) vào hình trụ đa giác 3D với bán kính toán học r = w / (2 * tan(pi / n)).
  - Hỗ trợ kéo chuột / vuốt tay (pointer drag) có quán tính (momentum physics), con lăn chuột ngang nhẹ nhàng, nút xoay trước/sau và hệ thống chấm indicator chuyển góc tức thì.
  - Tích hợp 1-touch copy tên sản phẩm với hiệu ứng pop-bounce checkmark và toast thông báo không gây che khuất.
  - Đảm bảo chuẩn tiếp cận A11y: tự động chuyển sang layout tĩnh dạng flex scroll khi bật prefers-reduced-motion hoặc ở chế độ Website Builder Edit Mode.
- [IMPROVE] Nâng cấp phản hồi xúc giác Tactile Buttons & Glow Cards trên toàn bộ Web 1:
  - Áp dụng spring timing :active { transform: scale(0.96); transition-duration: 70ms; } với đường cong bezier (0.16, 1, 0.3, 1) cho mọi nút bấm, thẻ sản phẩm và nút chép thông tin.
  - Nâng cấp toast thông báo bo tròn viên thuốc (pill) với backdrop blur 12px và border sáng tinh tế.

v19.0.1.5.0 (2026-11-29)
------------------------
- [NEW] Tích hợp bộ quy chuẩn giao diện Blog / Cẩm Nang Otaku (`.o_wblog_index`, `.o_wblog_post_card`, `.wbh-blog-article`): Định dạng thẻ bài viết bo góc 12px viền `#DCE4F0` shadow êm, header banner xanh đen đồng bộ nhận diện, định dạng typography bài viết chuẩn tương phản WCAG AA kèm bảng thuật ngữ và các khối thông báo sinh động.

v19.0.1.4.0 (2026-11-28)
------------------------
- [NEW] Cập nhật bộ nhận diện mới (CR-01): logo mèo đen mắt xanh dương + lựu đạn xanh dương (`brand_logo_dark.jpg`, `brand_logo_light.jpg`, `logo_emblem_transparent.png`, `favicon.ico` 32x32/64x64 và `logo.png` ngang giữ chữ MANH DAO DAO · ANIME GOODS SHOP).
- [IMPROVE] Chuyển toàn bộ bảng màu Web 1 trong `.wbh-store-gift` và `primary_variables.scss` sang hệ Xanh dương – Đen đồng bộ logo (`#0B1220` / `#0F172A`, nền `#F4F7FB`, surface `#FFFFFF`, viền `#DCE4F0`, primary `#1D4ED8` / hover `#1E40AF`, đạt WCAG AA >= 4.5:1) theo chuẩn `360-frontend-polish` & 9 passes `unslop`.
- [IMPROVE] Cập nhật Topbar, Hero, Footer, Sidebar `/shop`, PDP và Giỏ hàng theo CR-01..CR-07: slogan `Tiền trao tay, quýt về ngay` với icon Lucide `citrus`, xóa hoàn toàn SĐT `0900 000 001` và kênh Zalo, trỏ duy nhất Facebook CSKH qua `website.wbh_support_facebook_url` + Chat tại Web; đổi nội dung Hero & Khám phá nhanh sang goods Boku no Hero; chuẩn hóa nhãn lọc `Loại goods`, ẩn `Mẫu Thẻ Sưu Tầm` và bỏ `,00` thập phân trên thanh khoảng giá.
- [IMPROVE] Thay khối chính sách mặc định trên PDP bằng 4 quy định của shop (mddf/df nặng sẽ note, đi đơn Chủ Nhật, quay video unbox, ĐVVC Viettel Post), xóa khối gập `Hướng dẫn bảo quản & Lưu ý quà tặng` và đổi tiêu đề khối tư vấn sang `Cần vid check hoặc tư vấn chọn hàng?`.

v19.0.1.3.0 (2026-11-28)
------------------------
- [NEW] Giai đoạn 1 UI: Hiển thị giá gốc gạch ngang `compare_list_price` (chống trùng với core) kèm huy hiệu giảm giá `-XX%` trên thẻ sản phẩm `/shop` và trang chi tiết sản phẩm (PDP).
- [NEW] Giai đoạn 2 UI: Tích hợp bộ lọc động 100% từ `wbh_filter_ctx` (Đang giảm giá, Khoảng giá, Nhãn & Chủ đề) cho cả Sidebar Desktop và Offcanvas Mobile; thêm thanh Active Filter Chips có nút `×` và `Xóa tất cả`, gắn tối đa 2 nhãn động lên thẻ `/shop`, nâng cấp nút `Bộ lọc` mobile đạt vùng chạm `>= 44px` kèm bộ đếm số lượng đang lọc.
- [NEW] Giai đoạn 3 UI: Nâng cấp hộp tư vấn 3 kênh trên PDP và thêm thanh tư vấn trên `/shop/cart` (`Chat tại Web` kích hoạt Livechat + chép tên & link SP, `Nhắn Facebook`, `Nhắn Zalo`, `Chép tên & link SP`); bổ sung Widget Liên hệ nổi 3 trong 1 dùng Lucide + GSAP (có đủ 3 chốt bảo vệ) đặt phía trên nút cuộn đầu trang và thanh sticky mobile.

v19.0.1.2.2 (2026-11-28)
------------------------
- [FIX] Sửa đúng selector `footer.o_footer, #bottom.o_footer` (thay cho `#footer.o_footer`) để nút cuộn đầu trang `#o_footer_scrolltop_wrapper` hiển thị tròn đầy không bị cắt nửa dưới; thêm `overflow-x: clip` và `table-layout: fixed` chống tràn ngang PDP mobile.

v19.0.1.2.1 (2026-11-28)
------------------------
- [FIX] Ghi đè triệt để SVG arrow mặc định của Odoo `select.form-select.css_attribute_select` và ép `max-width: 100%` tránh tràn mobile 416px.
- [FIX] Bọc 2 hàng cho toolbar `/shop` trên mobile (`< 768px`) để ô tìm kiếm đủ rộng và không cắt nút `Bộ lọc`; hiện nút Wishlist trên mobile; mở chiều cao `#o_footer_scrolltop_wrapper` hết bị che nửa dưới.
- [FIX] Tắt `website.header_text_element` (+1 555-555-5556) và `website.header_call_to_action` (nút Contact Us thừa) trong `presets.xml` và `theme.utils`.

v19.0.1.2.0 (2026-11-28)
------------------------
- [IMPROVE] Áp dụng 9 passes của heydamir/unslop (CC-BY-4.0) dựa trên kiểm định live: gỡ bỏ bẫy GSAP opacity:0 khi tải/cuộn nhanh, thay toàn bộ khối icon pastel "AI slop" bằng ảnh chụp sản phẩm thật (Cotton Doll 20cm, Card Bo Góc, Shikishi) trên nền Warm Paper (#F7F4EE).
- [FIX] Ẩn đoạn mô tả dài (.oe_subdescription) gây phình thẻ sản phẩm /shop (720-845px), giữ chiều cao card đồng đều, bọc nền trắng cho nút Wishlist và mũi tên slider ảnh PDP.
- [FIX] Sửa triệt để lỗi <select class="form-select"> bị lặp 2 mũi tên (double-caret) & cắt chữ; chuẩn hóa mọi nút bấm inline-flex căn giữa dọc, cố định topbar 1 dòng trên mobile 390px và nới ô tìm kiếm /shop.

v19.0.1.1.0 (2026-11-27)
------------------------
- [IMPROVE] Tích hợp Lucide Icons & GSAP + ScrollTrigger (theme_gift_motion.js) với 3 chốt bảo vệ (scope .wbh-store-gift, Website Builder edit mode, prefers-reduced-motion).
- [IMPROVE] Đánh bóng UI/UX theo chuẩn Impeccable & Front-End Checklist: tăng tương phản topbar/CTA đạt WCAG AA (>= 4.5:1), thay side-tab bằng full border, bỏ inline onclick, bổ sung preconnect font, theme-color, focus-visible và IntersectionObserver cho sticky bar mobile.

v19.0.1.0.2 (2026-11-27)
------------------------
- [FIX] Tắt khối footer tiếng Anh mẫu mặc định (website.footer_custom) để triệt tiêu lỗi lặp 2 footer.
- [FIX] Đặt dải .wbh-gift-footer-band lên trước #footer và nâng z-index cho #o_footer_scrolltop_wrapper giúp nút cuộn tròn hiển thị trọn vẹn không bị che trên mobile.
- [IMPROVE] Hiển thị dòng bản quyền động theo tên Website thay thế cho chuỗi mẫu "Company name".

v19.0.1.0.1 (2026-11-27)
------------------------
- [NEW] Bổ sung bộ nhận diện thương hiệu Manh Dao Dao Anime Goods Shop (logo.png ngang chuẩn eCommerce, logo_emblem_transparent.png tách nền trong suốt, favicon.ico).
- [IMPROVE] Tối ưu CSS chiều cao logo Navbar 60px (desktop) / 46px (mobile) trong scope .wbh-store-gift.
- [FIX] Đọc tồn kho qua product.sudo().qty_available trên thẻ sản phẩm /shop để tương thích quyền Public user.

v19.0.1.0.0 (2026-11-26)
------------------------
- [NEW] Khởi tạo module giao diện `theme_gift_store` thuần Odoo 19.0 Community (LGPL-3), chuẩn Theme Upgrade-Safe.
- [NEW] Bảng màu quà tặng ấm áp (`$o-color-1..5`: Hồng san hô, Vàng mật ong, Kem ấm, Trắng, Nâu cacao) kèm typography tiếng Việt `Be Vietnam Pro` / `Quicksand`.
- [NEW] Cô lập tuyệt đối Multi-Website bằng class `.wbh-store-gift` và điều kiện `website.wbh_store_type == 'gift'` (không ghi đè sang Web 2 `theme_fashion_store`).
- [NEW] Cấu hình `data/presets.xml` và `theme.utils._theme_gift_store_post_copy` bật bộ lọc thuộc tính, danh mục Shop, Wishlist và nút cuộn đầu trang.
- [NEW] Xây dựng trang chủ mẫu `views/pages/home.xml` và 3 Building Blocks kéo-thả (`s_gift_hero`, `s_gift_occasion_bar`, `s_gift_featured_grid`).
- [NEW] Tùy biến trang Shop & Chi tiết sản phẩm (tỷ lệ ảnh 1:1, bo góc 16px, badge `wbh_short_highlight`, accordion `wbh_care_note`, sticky bottom bar mobile) kèm 3 QWeb extension slots cho Milestone 2 & 3 (`wbh_gift_options_slot`, `wbh_gift_size_compare_slot`, `wbh_flash_sale_banner_slot`).
    """,
    'author': '360org',
    'license': 'LGPL-3',
    'depends': [
        'wbh_core',
        'theme_default',
    ],
    'data': [
        'data/presets.xml',
        'views/layout.xml',
        'views/snippets/s_gift_hero.xml',
        'views/snippets/s_gift_occasion_bar.xml',
        'views/snippets/s_gift_3d_showcase.xml',
        'views/snippets/s_gift_featured_grid.xml',
        'views/snippets/snippets.xml',
        'views/pages/home.xml',
        'views/shop_templates.xml',
    ],
    'assets': {
        'web._assets_primary_variables': [
            'theme_gift_store/static/src/scss/primary_variables.scss',
        ],
        'web.assets_frontend': [
            'theme_gift_store/static/src/scss/theme_gift.scss',
            'theme_gift_store/static/src/js/theme_gift_motion.js',
        ],
        'website.assets_wysiwyg': [
            'theme_gift_store/static/src/scss/theme_gift_editor.scss',
        ],
    },
    'installable': True,
    'auto_install': False,
}

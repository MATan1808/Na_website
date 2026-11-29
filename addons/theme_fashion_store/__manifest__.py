# -*- coding: utf-8 -*-
# Part of 360org WBH Multi-Store. See LICENSE file for full copyright and licensing details.

{
    'name': 'Theme Web 2 — Cửa Hàng Thời Trang (Quần Áo & Lookbook)',
    'version': '19.0.1.6.0',
    'category': 'Theme/eCommerce',
    'summary': 'Giao diện tối giản phong cách Editorial & Lookbook dành riêng cho Web 2 Thời trang (Odoo 19.0 Community)',
    'description': """
Theme Web 2 — Cửa Hàng Thời Trang (Quần Áo & Lookbook) — Changelog
==================================================================

v19.0.1.6.0 (2026-11-29)
------------------------
- [IMPROVE] Tinh chỉnh Unslop Polish: Chuyển khẩu hiệu topbar sang Sentence case tự nhiên, giữ trọn nhịp đọc thanh lịch và điềm tĩnh của phong cách Editorial tối giản.

v19.0.1.5.0 (2026-11-29)
------------------------
- [IMPROVE] Áp dụng chuẩn quốc tế Anti UI Slop, Taste Skill (Leonxlnx), Emil Kowalski và Vercel A11y Guidelines:
  - Tạo 8 vector SVG tối giản chuẩn studio (lookbook_hero.svg, 4 danh mục cat_*.svg, 3 lookbook look_*.svg), xóa bỏ hoàn toàn wireframe boxes và blank gradient placeholder.
  - Chuẩn hóa Lucide SVG (arrow-right), xóa bỏ ký tự mũi tên thô Unicode (→).
  - Tích hợp phản hồi cơ học xúc giác (tactile micro-interactions) :active { transform: scale(0.97); } (100ms) trên các nút bấm, size pills, wishlist icon.
  - Nâng nhẹ thẻ 2px (translateY(-2px)) khi hover và zoom ảnh 1.03x có overflow: hidden.
  - Đảm bảo vùng chạm mobile đạt >= 44px x 44px, viền lấy nét trợ năng :focus-visible { outline: 2px solid; outline-offset: 2px; } và độ dài dòng đọc tối ưu max-width: 65ch.

v19.0.1.4.0 (2026-11-29)
------------------------
- [NEW] Tích hợp hệ thống phong cách Editorial cho Blog & Lookbook Web 2 (.o_wblog_index, .o_wblog_post_card, .o_wblog_post_page, .wbh-fashion-blog-article): Hero cover bảng màu trung tính, card sắc nét border-radius 2px, typography Plus Jakarta Sans, bảng size & hộp bí quyết bảo quản chuẩn xưởng may.

v19.0.1.3.0 (2026-11-28)
------------------------
- [NEW] Giai đoạn 1 UI: Hiển thị giá gốc gạch ngang `compare_list_price` (chống trùng với core) kèm huy hiệu giảm giá `-XX%` phong cách Editorial trên thẻ `/shop` và PDP.
- [NEW] Giai đoạn 2 UI: Bộ lọc động 100% từ `wbh_filter_ctx` (Đang giảm giá, Khoảng giá, Nhãn & Bộ sưu tập) trên Sidebar Desktop và Offcanvas Mobile; thanh Active Filter Chips có nút `×` và `Xóa tất cả`, gắn tối đa 2 nhãn động lên thẻ `/shop`, nút `Bộ lọc` mobile đạt `>= 44px` kèm số bộ lọc đang bật.
- [NEW] Giai đoạn 3 UI: Bổ sung hộp tư vấn 3 kênh trên PDP và `/shop/cart` (`Chat tại Web` mở Livechat + chép tên & link SP, `Nhắn Facebook`, `Nhắn Zalo`, `Chép tên & link SP`); thêm Widget Liên hệ nổi 3 trong 1 dùng Lucide + GSAP (có đủ 3 chốt bảo vệ) đặt phía trên `#o_footer_scrolltop_wrapper` và `.wbh-fashion-mobile-sticky-bar`.

v19.0.1.2.2 (2026-11-28)
------------------------
- [FIX] Sửa đúng selector `footer.o_footer, #bottom.o_footer` cho nút cuộn đầu trang và thêm `overflow-x: clip` chống tràn ngang mobile.

v19.0.1.2.1 (2026-11-28)
------------------------
- [FIX] Ghi đè SVG arrow của `select.form-select.css_attribute_select`, bọc toolbar `/shop` trên mobile (`< 768px`) và tắt `website.header_text_element` / `website.header_call_to_action`.

v19.0.1.2.0 (2026-11-28)
------------------------
- [IMPROVE] Áp dụng chuẩn heydamir/unslop: gỡ bỏ bẫy GSAP opacity:0 khi tải/cuộn nhanh, ẩn .oe_subdescription trên thẻ lưới /shop để đồng đều chiều cao, thêm nền trắng cho nút Wishlist và tabular-nums cho giá bán.
- [FIX] Chuẩn hóa <select class="form-select"> (triệt tiêu lỗi lặp 2 mũi tên & cắt chữ) và căn giữa dọc mọi nút bấm Editorial bằng inline-flex.

v19.0.1.1.0 (2026-11-27)
------------------------
- [IMPROVE] Tích hợp Lucide Icons & GSAP + ScrollTrigger (theme_fashion_motion.js) phong cách Editorial mượt mà với 3 chốt bảo vệ (scope .wbh-store-fashion, Website Builder edit mode, prefers-reduced-motion).
- [IMPROVE] Đánh bóng UI/UX theo chuẩn Impeccable & Front-End Checklist: hiệu ứng phóng ảnh hover scale(1.04) cho Lookbook & /shop 3:4, bỏ inline onclick và inline style, bổ sung preconnect font, theme-color, focus-visible và IntersectionObserver cho sticky bar mobile.

v19.0.1.0.1 (2026-11-27)
------------------------
- [FIX] Tắt footer tiếng Anh mẫu mặc định (website.footer_custom) và đưa .wbh-fashion-footer-band lên trước #footer để không lặp 2 footer và không che nút scrolltop.

v19.0.1.0.0 (2026-11-26)
------------------------
- [NEW] Khởi tạo Custom Theme Upgrade-Safe cho Web 2 Thời trang chuẩn Odoo 19.0 Community (LGPL-3, 0% Enterprise).
- [NEW] Cô lập tuyệt đối Multi-Website bằng phạm vi `website.wbh_store_type == 'fashion'` và class `.wbh-store-fashion`.
- [NEW] Xây dựng bảng màu SCSS tối giản Editorial (#111111, #C8B6A6, #F5F5F3, #FFFFFF, #222222) cùng bộ font tiếng Việt Plus Jakarta Sans & Inter.
- [NEW] Bổ sung 3 Building Blocks kéo-thả chuẩn Odoo 19.0: `s_fashion_lookbook_hero`, `s_fashion_category_strip`, `s_fashion_editorial_grid`.
- [NEW] Tối ưu trang Shop & Chi tiết sản phẩm: khung ảnh dọc 3:4 (`object-fit: cover`), Color Swatch rõ nét, Size pills lớn dễ chạm mobile, `wbh_short_highlight`, accordion `wbh_care_note`, thanh sticky bottom Add-to-Cart trên mobile.
- [NEW] Mở sẵn 4 Extension Slots cho Milestone 2 & 3: `wbh_fashion_size_advisor_slot`, `wbh_fashion_video_gallery_slot`, `wbh_fashion_shop_the_look_slot`, `wbh_flash_sale_banner_slot`.
    """,
    'author': '360org',
    'website': 'https://360.org.vn',
    'license': 'LGPL-3',
    'depends': [
        'wbh_core',
        'theme_default',
    ],
    'data': [
        'data/presets.xml',
        'views/layout.xml',
        'views/snippets/s_fashion_lookbook_hero.xml',
        'views/snippets/s_fashion_category_strip.xml',
        'views/snippets/s_fashion_editorial_grid.xml',
        'views/snippets/snippets.xml',
        'views/pages/home.xml',
        'views/shop_templates.xml',
    ],
    'assets': {
        'web._assets_primary_variables': [
            'theme_fashion_store/static/src/scss/primary_variables.scss',
        ],
        'web.assets_frontend': [
            'theme_fashion_store/static/src/scss/theme_fashion.scss',
            'theme_fashion_store/static/src/js/theme_fashion_motion.js',
        ],
        'website.assets_wysiwyg': [
            'theme_fashion_store/static/src/scss/theme_fashion_editor.scss',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
}

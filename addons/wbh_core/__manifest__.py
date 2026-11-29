# -*- coding: utf-8 -*-
{
    'name': 'WBH Core — Hạ Tầng Đa Cửa Hàng Quà Tặng & Thời Trang',
    'version': '19.0.1.8.0',
    'category': 'Website/Website',
    'summary': 'Hạ tầng lõi Multi-Website thuần Odoo 19.0 Community cho 2 cửa hàng Quà tặng & Thời trang.',
    'description': """
WBH Core — Hạ Tầng Đa Cửa Hàng Quà Tặng & Thời Trang — Changelog
================================================================

v19.0.1.8.0 (2026-11-29)
------------------------
- [NEW] Thêm sản phẩm thực tế Deal Todoroki Shoto (`MDD-FB-011`) từ ảnh chụp thực tế với 8 lựa chọn biến thể giá chia lẻ (15k - 130k), tự động nhảy giá ngoài Storefront.
- [NEW] Sản xuất video hướng dẫn quản trị sản phẩm Full HD 1080p kèm voiceover tiếng Việt chuẩn AIaC 360-video (`docs/video_assets/huong_dan_quan_tri_san_pham.mp4`).
- [NEW] Biên soạn cẩm nang quản trị sản phẩm chi tiết 6 bước cho khách hàng (`docs/HUONG_DAN_QUAN_TRI_SAN_PHAM.md`).
- [IMPROVE] Ẩn ô nhập mã giảm giá (Coupon Code) trên Web 1 & Web 2 theo đúng quy chuẩn bán hàng của shop (không áp mã coupon).

v19.0.1.7.0 (2026-11-29)
------------------------
- [FIX] Loại bỏ hoàn toàn class `text-secondary` gây chìm chữ (màu kem nhạt #F0CDA8 tương phản yếu 1.5:1) trên 4 trang Chính sách TMĐT và trang Tra cứu đơn hàng, chuyển sang màu Slate 700 `#334155` rõ nét đạt chuẩn WCAG AAA >= 10.35:1.

v19.0.1.6.0 (2026-11-29)
------------------------
- [NEW] Triển khai hệ thống Mã Giảm Giá (Discount & Loyalty) chuẩn Odoo 19 Community: Nạp 4 chương trình thực tế (MANHDAO10 giảm 10% max 50k cho Web 1, FASHION10 giảm 10% max 100k cho Web 2, FREESHIP miễn phí vận chuyển từ 250k, GIAM30K giảm 30k từ 150k).
- [IMPROVE] Việt hóa toàn diện thanh menu Backend Odoo Core thành 'Chương Trình Khuyến Mãi & Mã Giảm Giá' và bổ sung shortcut điều hướng trong menu root '2 Cửa Hàng (WBH)'.
- [NEW] Kích hoạt và đồng bộ hệ thống Đánh giá 5 sao sản phẩm ('website_sale.product_comment') qua preset và init hook trên cả 2 website.
- [NEW] Xây dựng trang Tra cứu đơn hàng nhanh cho khách vãng lai ('/tra-cuu-don-hang'): Tìm kiếm linh hoạt theo Mã đơn + 9 số cuối SĐT nhận hàng, bảo vệ quyền riêng tư bằng cách ẩn 3 chữ số giữa ('098***4321'), hiển thị timeline 4 bước và nút CSKH 1 chạm.
- [NEW] Xây dựng bộ 4 trang Chính sách thương mại điện tử chuẩn pháp lý Việt Nam: Đổi trả & hoàn tiền ('/chinh-sach-doi-tra'), Vận chuyển & gom đơn 0đ ('/chinh-sach-van-chuyen'), Bảo mật thông tin NĐ 13/2023 ('/chinh-sach-bao-mat'), Điều khoản dịch vụ ('/dieu-khoan-dich-vu').
- [IMPROVE] Gắn liên kết Tra cứu đơn hàng và 4 trang Chính sách vào Footer của cả 2 Storefront (Theme Gift Store & Theme Fashion Store).
- [TEST] Xây dựng suite kiểm thử tự động 10 test cases ('test_ecommerce_features_suite.py'), đạt 100% PASS.

v19.0.1.5.0 (2026-11-29)
------------------------
- [NEW] Hoàn thiện hệ thống Blog Lookbook cho Web 2 Thời Trang (`blog_fashion_store`): Nạp 4 bài viết chuyên sâu chuẩn SEO & phong cách tối giản (Lookbook mùa mới streetwear & oversize, Bảng size chuẩn & hướng dẫn tự đo, Bí quyết bảo quản áo thun cotton 100% 250gsm, Phong cách thời trang Unisex phi giới tính).
- [NEW] Xây dựng danh mục 8 sản phẩm thời trang mẫu chuẩn Editorial (Heavyweight Tees, Zip Hoodies, Cuban Shirts, Vintage Bombers, Retro Wide Jeans, Parachute Pants, Sweat Shorts, Lookbook Sets) đầy đủ biến thể Size & Màu sắc cho Web 2.

v19.0.1.4.0 (2026-11-29)
------------------------
- [NEW] Xây dựng hệ thống Blog / Cẩm nang Otaku cho Web 1 Manh Dao Dao (`website_blog`): Tùy biến blog `Góc Chia Sẻ Otaku · Cẩm Nang Anime Goods` thay thế chữ `Du lịch` mặc định, nạp 4 bài viết chuẩn SEO chuyên sâu về búp bê Cotton Doll 20cm, thuật ngữ sưu tầm (df/mddf/keep), phân biệt card official vs fake và quy định unbox hàng.
- [NEW] Thêm blog riêng `Lookbook & Xu Hướng Thời Trang` cho Web 2 Thời Trang.

v19.0.1.3.0 (2026-11-28)
------------------------
- [NEW] CR-01/CR-02/CR-03: Cập nhật dữ liệu mặc định Web 1 (`Manh Dao Dao - Boku no Hero Academia Anime Goods Shop`, slogan `Tiền trao tay, quýt về ngay`), bỏ hotline & Zalo, bổ sung trường `wbh_support_facebook_url` đồng bộ hai chiều với `wbh_fb_messenger_url`.
- [NEW] CR-04/CR-05: Bổ sung thuộc tính `Loại goods` (`no_variant`) kèm 9 giá trị chuẩn (`CARD`, `POSTCARD (PC)`, `STANDEE`, `KEY`, `FIGURE`, `BADGE`, `CLEAR FILE`, `DOLL`, `KHÁC`), ẩn `Mẫu Thẻ Sưu Tầm` khỏi sidebar `/shop` và loại bỏ `,00` thập phân trên bộ lọc khoảng giá VNĐ.
- [NEW] CR-07: Bổ sung `wbh_packaging_fee` (5.000đ) và `wbh_packaging_fee_enabled` trên `website`, tự động đồng bộ dòng `Phí gói` không thuế trên `sale.order` Web 1, ẩn dòng `Thuế` và hiển thị rõ `Thành tiền + Phí gói + Giao hàng = Tổng` trên `/shop/cart`, `/shop/checkout`, `/shop/payment`.
- [NEW] Bổ sung script idempotent `scripts/apply_cr_manhdaodao.py` đồng bộ DB đang chạy theo toàn bộ yêu cầu Manh Dao Dao.

v19.0.1.2.0 (2026-11-28)
------------------------
- [NEW] Giai đoạn 1: Bổ sung `wbh_discount_percent` và `wbh_has_discount` trên `product.template`, đưa album ảnh `product_template_image_ids`, `product_tag_ids`, `compare_list_price` lên ngay tab Thông tin chung, kèm view sửa nhanh `<list editable="bottom">` và bộ lọc `Đang giảm giá`.
- [NEW] Giai đoạn 2: Mở rộng `product.tag` (`wbh_show_in_filter`, `wbh_filter_group`, `wbh_badge_hex`), tạo model `wbh.price.range` cấu hình khoảng giá theo website (`data/wbh_filter_data.xml`) và controller `controllers/shop.py` lọc kết hợp động 100% (`tags`, `attrib`/`attribute_values`, `min_price`/`max_price`, `category`, `search`, `wbh_on_sale=1`), tự ẩn hoàn toàn nhãn/thuộc tính/khoảng giá có count = 0.
- [NEW] Giai đoạn 3: Mở rộng model `website` (`wbh_fb_messenger_url`, `wbh_livechat_enabled`, `wbh_contact_prompt`) phục vụ hộp tư vấn 3 kênh (Web Livechat, Facebook Messenger, Zalo).

v19.0.1.1.3 (2026-11-28)
------------------------
- [FIX] Việt hóa triệt để các nhãn core còn lẫn tiếng Anh trên Breadcrumb & Trang chi tiết sản phẩm (`Tất cả sản phẩm`, `Thêm vào giỏ hàng`, `So sánh sản phẩm`) qua `views/website_sale_vi_templates.xml`.

v19.0.1.1.2 (2026-11-27)
------------------------
- [FIX] Kích hoạt mặc định tiền tệ `VND (₫)` trong `data/website_data.xml` và bổ sung bước chuyển Công ty + Bảng giá sang `VNĐ (₫)` trong `scripts/import_fb_products.py` để khắc phục hiển thị `$ USD` trên `/shop`.
- [IMPROVE] Tự động dọn sản phẩm test rác (`T1`), ẩn sản phẩm dịch vụ trên `/shop`, cô lập đúng `website_id` giữa Web 1 & Web 2 và ưu tiên `website_sequence` đưa 15 sản phẩm thật Anime Goods lên đầu Trang 1 `/shop`.

v19.0.1.1.1 (2026-11-27)
------------------------
- [NEW] Bổ sung bộ dữ liệu thật 10 lô sản phẩm (37 biến thể) & 49 ảnh từ Facebook Manh Dao Dao (`data/fb_manhdaodao_products.json`/`.csv`, `static/src/img/fb_manhdaodao/`) cùng script import idempotent `scripts/import_fb_products.py`.

v19.0.1.1.0 (2026-11-27)
------------------------
- [NEW] Đóng gói self-hosted GSAP v3.15.1 (kèm ScrollTrigger) và Lucide Icons v1.82.0 vào static/lib/ và đăng ký trong web.assets_frontend dùng chung cho cả 2 storefront (Web 1 & Web 2).

v19.0.1.0.1 (2026-11-27)
------------------------
- [FIX] Bổ sung compute_sudo=True khi tính toán nhãn sắp hết hàng (wbh_is_low_stock) giúp khách vãng lai xem trang /shop an toàn không cần mở quyền đọc trực tiếp stock.move.

v19.0.1.0.0 (2026-11-26)
------------------------
- [NEW] Khởi tạo hạ tầng 2 Website độc lập (Web 1 Quà tặng & Web 2 Thời trang) với specific_user_account=True tách biệt tài khoản khách hàng.
- [NEW] Mở rộng model website (wbh_store_type, wbh_brand_tagline, wbh_support_hotline, wbh_support_zalo_url) kèm models.Index chuẩn Odoo 19.0.
- [NEW] Mở rộng model product.template (wbh_store_scope, wbh_short_highlight, wbh_care_note, wbh_low_stock_threshold, wbh_is_low_stock) tự động đồng bộ website_id theo phạm vi cửa hàng và models.Constraint kiểm soát ngưỡng tồn kho.
- [NEW] Khởi tạo dữ liệu mẫu noupdate=1 gồm cây danh mục cho 2 website và bộ 7 thuộc tính biến thể chuẩn (Màu sắc swatch, Size Quần Áo, Kích thước Gấu Bông, Chất liệu, Form dáng, Dịp tặng quà, Phiên bản Blind Box).
- [NEW] Xây dựng bộ Backend Views tối ưu upload sản phẩm nhanh và menu điều phối "2 Cửa Hàng (WBH)".
- [NEW] Thiết lập phân quyền chuẩn Odoo 19.0 (res.groups.privilege, group_wbh_catalog_user, group_wbh_manager), ir.model.access.csv và ir.rule cô lập sản phẩm Public/Portal theo website và công ty.
    """,
    'author': '360org',
    'website': 'https://360.org.vn',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'website',
        'website_sale',
        'website_sale_loyalty',
        'website_sale_wishlist',
        'website_sale_comparison',
        'website_sale_stock',
        'website_blog',
        'sale_management',
        'sale_stock',
        'stock',
        'product',
        'contacts',
        'portal',
    ],
    'data': [
        'security/wbh_security.xml',
        'security/ir.model.access.csv',
        'data/website_data.xml',
        'data/blog_data.xml',
        'data/loyalty_data.xml',
        'data/wbh_packaging_data.xml',
        'data/product_public_category_data.xml',
        'data/product_attribute_data.xml',
        'data/wbh_filter_data.xml',
        'views/website_views.xml',
        'views/product_tag_views.xml',
        'views/wbh_price_range_views.xml',
        'views/product_template_views.xml',
        'views/wbh_menus.xml',
        'views/website_sale_vi_templates.xml',
        'views/order_tracking_templates.xml',
        'views/policy_pages_templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'wbh_core/static/lib/gsap/gsap.min.js',
            'wbh_core/static/lib/gsap/ScrollTrigger.min.js',
            'wbh_core/static/lib/lucide/lucide.min.js',
            'wbh_core/static/src/js/wbh_price_format.js',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
    'post_init_hook': 'post_init_hook',
    'uninstall_hook': 'uninstall_hook',
}

# -*- coding: utf-8 -*-
"""
Script seed dữ liệu danh mục 8 sản phẩm thời trang mẫu cho Cửa Hàng 2 (Web 2 Thời Trang & Lookbook)
Tương thích 100% Odoo 19.0 Community (LGPL-3).
Idempotent: chạy nhiều lần an toàn, không tạo sản phẩm trùng lặp.
"""
import logging
from odoo import fields, Command

_logger = logging.getLogger('wbh.seed_fashion')

def run_seed(env):
    print("=== BẮT ĐẦU NẠP DANH MỤC SẢN PHẨM WEB 2 (THỜI TRANG & LOOKBOOK) ===")

    # 1. Định vị Website 2 & Địa điểm kho
    w2 = env.ref('wbh_core.website_fashion_store', raise_if_not_found=False)
    if not w2:
        raise ValueError("Không tìm thấy website_fashion_store!")
    print(f"-> Website 2: ID {w2.id} - {w2.name}")

    loc = env.ref('stock.stock_location_stock', raise_if_not_found=False)
    if not loc:
        loc = env['stock.location'].search([('usage', '=', 'internal')], limit=1)
    print(f"-> Kho hàng nội bộ: ID {loc.id} - {loc.display_name}")

    # 2. Thuộc tính & Giá trị (Size, Màu sắc)
    attr_size = env.ref('wbh_core.attr_fashion_size', raise_if_not_found=False)
    attr_color = env.ref('wbh_core.attr_color_swatch', raise_if_not_found=False)

    size_s = env.ref('wbh_core.attr_val_fashion_size_s', raise_if_not_found=False)
    size_m = env.ref('wbh_core.attr_val_fashion_size_m', raise_if_not_found=False)
    size_l = env.ref('wbh_core.attr_val_fashion_size_l', raise_if_not_found=False)
    size_xl = env.ref('wbh_core.attr_val_fashion_size_xl', raise_if_not_found=False)

    color_black = env.ref('wbh_core.attr_val_color_black', raise_if_not_found=False)
    color_white = env.ref('wbh_core.attr_val_color_white', raise_if_not_found=False)
    color_beige = env.ref('wbh_core.attr_val_color_beige', raise_if_not_found=False)
    color_navy = env.ref('wbh_core.attr_val_color_navy', raise_if_not_found=False)
    color_gray = env.ref('wbh_core.attr_val_color_gray', raise_if_not_found=False)
    color_cocoa = env.ref('wbh_core.attr_val_color_cocoa', raise_if_not_found=False)

    # 3. Danh mục sản phẩm Web 2
    cat_tops = env.ref('wbh_core.pub_cat_fashion_tops')
    cat_tshirt = env.ref('wbh_core.pub_cat_fashion_tops_tshirt')
    cat_shirt = env.ref('wbh_core.pub_cat_fashion_tops_shirt')
    cat_jacket = env.ref('wbh_core.pub_cat_fashion_tops_jacket')

    cat_bottoms = env.ref('wbh_core.pub_cat_fashion_bottoms')
    cat_jeans = env.ref('wbh_core.pub_cat_fashion_bottoms_jeans')
    cat_wide = env.ref('wbh_core.pub_cat_fashion_bottoms_wide')
    cat_shorts = env.ref('wbh_core.pub_cat_fashion_bottoms_shorts')
    cat_sets = env.ref('wbh_core.pub_cat_fashion_sets')

    # Danh sách 8 sản phẩm chuẩn Editorial cho Web 2
    catalog = [
        {
            'legacy_id': 34,
            'default_code': 'FSH-TS-001',
            'name': 'Áo Thun Cotton 250gsm Form Oversize Tối Giản Basic',
            'list_price': 250000.0,
            'compare_list_price': 320000.0,
            'categories': [cat_tops, cat_tshirt],
            'highlight': 'Chất liệu Combed Cotton 100% 250gsm đầm tay, bo cổ dệt rib 2.5cm chống dão, form boxy fit hiện đại',
            'care': 'Giặt nước lạnh dưới 30°C, lộn trái áo khi giặt máy và phơi ngang thân áo tránh dão cổ',
            'seq': 10,
            'sizes': [size_s, size_m, size_l, size_xl],
            'colors': [color_black, color_white, color_beige],
            'qty': 50,
        },
        {
            'legacy_id': 35,
            'default_code': 'FSH-JN-001',
            'name': 'Quần Jeans Ống Rộng Unisex Retro Vintage Wash',
            'list_price': 380000.0,
            'compare_list_price': 460000.0,
            'categories': [cat_bottoms, cat_jeans],
            'highlight': 'Chất liệu Denim 13oz dệt chéo dày dặn, wash màu retro xám khói, form ống suông rộng tôn dáng',
            'care': 'Giặt riêng trong 1-2 lần đầu để tránh phai màu sang quần áo sáng, không dùng chất tẩy mạnh',
            'seq': 20,
            'sizes': [size_s, size_m, size_l, size_xl],
            'colors': [color_navy, color_black],
            'qty': 30,
        },
        {
            'legacy_id': 36,
            'default_code': 'FSH-SET-001',
            'name': 'Set Đồ Phối Sẵn Summer Lookbook 01 (Áo Thun Boxy + Quần Short Linen)',
            'list_price': 490000.0,
            'compare_list_price': 600000.0,
            'categories': [cat_sets],
            'highlight': 'Set phối sẵn chuẩn Lookbook gồm Áo thun Boxy Cotton + Quần short vải đũi linen thoáng mát, tiết kiệm 110k',
            'care': 'Ủi ở nhiệt độ trung bình, giặt nhẹ nhàng và phơi nơi râm mát',
            'seq': 30,
            'sizes': [size_s, size_m, size_l, size_xl],
            'colors': [color_beige, color_black],
            'qty': 25,
        },
        {
            'default_code': 'FSH-HD-001',
            'name': 'Áo Khoác Zip Hoodie Heavyweight Nỉ Chân Cua 400gsm Form Rộng',
            'list_price': 450000.0,
            'compare_list_price': 550000.0,
            'categories': [cat_tops, cat_jacket],
            'highlight': 'Vải nỉ chân cua 100% cotton định lượng 400gsm cực dày dặn, khóa kéo kim loại 2 chiều trơn mượt, mũ trùm 2 lớp đứng form',
            'care': 'Kéo khóa kín trước khi giặt máy, phơi khô tự nhiên ở nơi thoáng gió',
            'seq': 40,
            'sizes': [size_m, size_l, size_xl],
            'colors': [color_black, color_gray, color_navy],
            'qty': 35,
        },
        {
            'default_code': 'FSH-SH-001',
            'name': 'Áo Sơ Mi Cuban Collar Dệt Tổ Ong Thoáng Mát Form Boxy',
            'list_price': 320000.0,
            'compare_list_price': 390000.0,
            'categories': [cat_tops, cat_shirt],
            'highlight': 'Cổ áo danton (Cuban collar) phóng khoáng, dệt vân tổ ong waffle thoáng khí, cúc ngọc trai sang trọng',
            'care': 'Ủi hơi nước nhẹ nhàng, giặt nước mát để giữ cấu trúc sợi dệt xốp tự nhiên',
            'seq': 50,
            'sizes': [size_m, size_l, size_xl],
            'colors': [color_beige, color_white, color_navy],
            'qty': 40,
        },
        {
            'default_code': 'FSH-JK-001',
            'name': 'Áo Khoác Gió Bomber Vintage 2 Lớp Chống Nước Nhẹ',
            'list_price': 520000.0,
            'compare_list_price': 650000.0,
            'categories': [cat_tops, cat_jacket],
            'highlight': 'Vải dù micro cao cấp cản gió và trượt nước nhẹ, lót trong lụa habutai êm ái, bo dệt kim cổ và cổ tay cổ điển',
            'care': 'Lau sạch vết bẩn nhẹ bằng khăn ẩm, không giặt sấy nhiệt độ cao',
            'seq': 60,
            'sizes': [size_m, size_l, size_xl],
            'colors': [color_black, color_cocoa, color_navy],
            'qty': 25,
        },
        {
            'default_code': 'FSH-PA-001',
            'name': 'Quần Cargo Parachute Pants Ống Rộng Dây Rút Gấu Chun',
            'list_price': 390000.0,
            'compare_list_price': 480000.0,
            'categories': [cat_bottoms, cat_wide],
            'highlight': 'Phong cách Streetwear Y2K với túi hộp 3D hai bên đùi, dây rút stopper tùy chỉnh ống suông hoặc túm jogger linh hoạt',
            'care': 'Buộc gọn dây rút trước khi cho vào máy giặt, phơi nơi râm mát',
            'seq': 70,
            'sizes': [size_s, size_m, size_l, size_xl],
            'colors': [color_black, color_gray, color_beige],
            'qty': 45,
        },
        {
            'default_code': 'FSH-SH-002',
            'name': 'Quần Sweat Shorts Cotton Nỉ Chân Cua Lưng Thun Dạo Phố',
            'list_price': 220000.0,
            'compare_list_price': 280000.0,
            'categories': [cat_bottoms, cat_shorts],
            'highlight': 'Dài trên gối năng động, cạp thun co giãn kèm dây rút bản to cao cấp, túi sâu đựng vừa điện thoại không lo rơi',
            'care': 'Giặt máy thoải mái với nước lạnh, không dùng thuốc tẩy chứa clo',
            'seq': 80,
            'sizes': [size_s, size_m, size_l, size_xl],
            'colors': [color_black, color_gray, color_beige],
            'qty': 60,
        },
    ]

    ProductTemplate = env['product.template']
    created_count = 0
    updated_count = 0

    for item in catalog:
        tmpl = None
        # Tìm theo legacy_id trước nếu có
        if item.get('legacy_id'):
            tmpl = ProductTemplate.browse(item['legacy_id'])
            if not tmpl.exists():
                tmpl = None

        # Hoặc tìm theo default_code
        if not tmpl:
            tmpl = ProductTemplate.search([('default_code', '=', item['default_code'])], limit=1)

        # Hoặc tìm theo tên
        if not tmpl:
            tmpl = ProductTemplate.search([('name', '=', item['name'])], limit=1)

        valid_cats = [c for c in item['categories'] if c]

        if tmpl and tmpl.exists():
            # Cập nhật sản phẩm cũ
            update_vals = {
                'name': item['name'],
                'default_code': item['default_code'],
                'wbh_store_scope': 'fashion',
                'website_id': w2.id,
                'is_published': True,
                'is_storable': True,
                'list_price': item['list_price'],
                'compare_list_price': item['compare_list_price'],
                'wbh_short_highlight': item['highlight'],
                'wbh_care_note': item['care'],
                'website_sequence': item['seq'],
            }
            if valid_cats:
                update_vals['public_categ_ids'] = [Command.set([c.id for c in valid_cats])]

            tmpl.write(update_vals)
            updated_count += 1
            print(f"  [UPDATE] SP ID {tmpl.id}: {tmpl.name} (Code: {item['default_code']})")
        else:
            # Tạo mới sản phẩm
            attr_lines = []
            if attr_size and item.get('sizes'):
                valid_sizes = [s.id for s in item['sizes'] if s]
                if valid_sizes:
                    attr_lines.append(Command.create({
                        'attribute_id': attr_size.id,
                        'value_ids': [Command.set(valid_sizes)],
                    }))
            if attr_color and item.get('colors'):
                valid_colors = [c.id for c in item['colors'] if c]
                if valid_colors:
                    attr_lines.append(Command.create({
                        'attribute_id': attr_color.id,
                        'value_ids': [Command.set(valid_colors)],
                    }))

            create_vals = {
                'name': item['name'],
                'default_code': item['default_code'],
                'wbh_store_scope': 'fashion',
                'website_id': w2.id,
                'is_published': True,
                'is_storable': True,
                'list_price': item['list_price'],
                'compare_list_price': item['compare_list_price'],
                'wbh_short_highlight': item['highlight'],
                'wbh_care_note': item['care'],
                'website_sequence': item['seq'],
                'public_categ_ids': [Command.set([c.id for c in valid_cats])] if valid_cats else False,
                'attribute_line_ids': attr_lines,
            }
            tmpl = ProductTemplate.create(create_vals)
            created_count += 1
            print(f"  [CREATE] SP ID {tmpl.id}: {tmpl.name} (Code: {item['default_code']})")

        # Cập nhật tồn kho cho từng biến thể của sản phẩm
        variants = tmpl.product_variant_ids
        for var in variants:
            try:
                quant = env['stock.quant'].search([
                    ('product_id', '=', var.id),
                    ('location_id', '=', loc.id),
                ], limit=1)
                target_qty = float(item.get('qty', 30))
                if not quant or quant.quantity <= 0:
                    env['stock.quant']._update_available_quantity(var, loc, target_qty)
            except Exception as e:
                print(f"    ! Cảnh báo tồn kho var {var.id}: {e}")

    env.cr.commit()
    print(f"\n=> HOÀN TẤT NẠP SẢN PHẨM: Đã cập nhật {updated_count} SP, Tạo mới {created_count} SP.")
    print("=> TỔNG CỘNG DANH MỤC WEB 2: 8 SẢN PHẨM HOÀN CHỈNH KÈM BIẾN THỂ VÀ TỒN KHO.")

if __name__ == '__main__':
    # Chạy trực tiếp trong odoo shell
    run_seed(env)

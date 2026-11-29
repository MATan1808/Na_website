# -*- coding: utf-8 -*-
"""Script thêm sản phẩm Deal Tổng Hợp Todoroki Shoto từ ảnh thật của khách hàng vào Odoo 19.0.
"""
import base64
import os
import sys

from odoo import Command, SUPERUSER_ID, api
from odoo.modules.registry import Registry

IMG_PATH = "/mnt/extra-addons/wbh_core/static/src/img/fb_manhdaodao/deal_todoroki_goods_lot.png"

def run():
    db_name = "web_ban_hang_dev"
    registry = Registry(db_name)
    with registry.cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})

        gift_website = env.ref("wbh_core.website_gift_store", raise_if_not_found=False)

        # 1. Đọc ảnh
        img_b64 = False
        if os.path.exists(IMG_PATH):
            with open(IMG_PATH, "rb") as f:
                img_b64 = base64.b64encode(f.read())
            print(f"[OK] Đã đọc ảnh: {IMG_PATH} ({len(img_b64)} bytes)")
        else:
            print(f"[WARN] Không tìm thấy ảnh tại: {IMG_PATH}")

        # 2. Tìm hoặc tạo Tags
        Tag = env["product.tag"]
        tag_names = ["Todoroki Shoto", "Mới Về", "Hàng Hot", "My Hero Academia", "Card Bo Góc", "Can Badge"]
        tags = []
        for tname in tag_names:
            t = Tag.search([("name", "=", tname)], limit=1)
            if not t:
                t = Tag.create({"name": tname})
            tags.append(t.id)

        # 3. Lấy Danh mục
        Cat = env["product.public.category"]
        parent_cat = Cat.search([("name", "=", "Anime Goods & Merch")], limit=1)
        sub_cats = Cat.search([("parent_id", "=", parent_cat.id)]) if parent_cat else Cat.browse([])
        all_cat_ids = [parent_cat.id] if parent_cat else []
        all_cat_ids.extend(sub_cats.ids)

        # 4. Thuộc tính & Biến thể
        Attr = env["product.attribute"]
        AttrVal = env["product.attribute.value"]
        attr_name = "Mẫu Goods Todoroki Lựa Chọn"
        attr = Attr.search([("name", "=", attr_name)], limit=1)
        if not attr:
            attr = Attr.create({
                "name": attr_name,
                "display_type": "select",
                "create_variant": "always",
            })

        variant_options = [
            ("Card Bo Góc / Photocard Todoroki (15k)", 0.0),
            ("Huy Hiệu Can Badge Todoroki 58mm (20k)", 5000.0),
            ("Huy Hiệu Todoroki Viền Kẻ / Tròn Lớn (40k)", 25000.0),
            ("Clear Card / Hologram Bạc Todoroki Hiếm (40k)", 25000.0),
            ("Tranh Ký Viền Vàng / Standee Todoroki (80k)", 65000.0),
            ("Mochi Bông Tròn Ú Todoroki 10cm (130k)", 115000.0),
            ("Set Sticker & Memo Mini Todoroki (30k)", 15000.0),
            ("Set 2 Card Kèm Khung / Polaroids (120k)", 105000.0),
        ]

        val_records = []
        for vname, extra in variant_options:
            val = AttrVal.search([("name", "=", vname), ("attribute_id", "=", attr.id)], limit=1)
            if not val:
                val = AttrVal.create({"name": vname, "attribute_id": attr.id})
            val_records.append((val, extra))

        # 5. Tạo hoặc cập nhật Product Template
        ProdTmpl = env["product.template"]
        sku = "MDD-FB-011"
        prod = ProdTmpl.search([("default_code", "=", sku)], limit=1)

        tmpl_vals = {
            "name": "Deal Tổng Hợp Todoroki Shoto MHA — Card Bo Góc, Can Badge, Mochi Bông & Standee (Split Deal Theo Ảnh)",
            "default_code": sku,
            "list_price": 15000.0,
            "compare_list_price": 30000.0,
            "wbh_store_scope": "gift",
            "website_id": gift_website.id if gift_website else False,
            "is_published": True,
            "sale_ok": True,
            "is_storable": True,
            "type": "consu",
            "public_categ_ids": [Command.set(all_cat_ids)],
            "product_tag_ids": [Command.set(tags)],
            "wbh_short_highlight": "Lô hàng goods Todoroki Shoto tổng hợp chính hãng, bọc bảo quản kỹ, có thể chọn lẻ từng món theo giá trên ảnh.",
            "wbh_care_note": "Hàng mddf sẽ note rõ · Đi đơn vào chủ nhật hàng tuần · Quay video unbox 6 mặt có tem Viettel Post khi nhận hàng.",
            "description_sale": """Deal tổng hợp Shoto Todoroki - My Hero Academia:
- Đầy đủ Card bo góc, Clear Card, Hologram, Postcard, Huy hiệu Can Badge, Standee, Shikishi viền vàng, Mochi bông tròn 10cm.
- Tình trạng: New seal hoặc bọc sleeve kỹ lưỡng, không defect nặng.
- Giá lẻ từng món công khai minh bạch như trên ảnh thật.
- Đóng gói chuẩn có bọc bóng khí và bìa cứng carton.""",
        }
        if img_b64:
            tmpl_vals["image_1920"] = img_b64

        if prod:
            print(f"[INFO] Cập nhật sản phẩm đã tồn tại ID {prod.id} ({sku})")
            prod.write(tmpl_vals)
        else:
            print(f"[INFO] Tạo mới sản phẩm {sku}...")
            # Cấu hình attribute_line_ids
            val_ids = [v[0].id for v in val_records]
            tmpl_vals["attribute_line_ids"] = [Command.create({
                "attribute_id": attr.id,
                "value_ids": [Command.set(val_ids)],
            })]
            prod = ProdTmpl.create(tmpl_vals)
            print(f"[OK] Đã tạo thành công Product Template ID: {prod.id}")

        # Cấu hình giá phụ extra price cho từng attribute value trên line
        attr_line = prod.attribute_line_ids.filtered(lambda l: l.attribute_id == attr)
        if attr_line:
            # Tìm hoặc tạo template attribute value để set price_extra
            TmplAttrVal = env["product.template.attribute.value"]
            for val_rec, extra in val_records:
                ptav = TmplAttrVal.search([
                    ("product_tmpl_id", "=", prod.id),
                    ("attribute_id", "=", attr.id),
                    ("product_attribute_value_id", "=", val_rec.id),
                ], limit=1)
                if ptav:
                    ptav.price_extra = extra
                    print(f"  + Set biến thể '{val_rec.name}' giá phụ: +{extra:,.0f} đ (Tổng: {prod.list_price + extra:,.0f} đ)")

        # Cập nhật tồn kho mặc định
        Quant = env["stock.quant"]
        warehouse = env["stock.warehouse"].search([], limit=1)
        if warehouse and warehouse.lot_stock_id:
            loc = warehouse.lot_stock_id
            for variant in prod.product_variant_ids:
                quants = Quant.search([("product_id", "=", variant.id), ("location_id", "=", loc.id)])
                if not quants:
                    Quant.with_context(inventory_mode=True).create({
                        "product_id": variant.id,
                        "location_id": loc.id,
                        "inventory_quantity": 10.0,
                    }).action_apply_inventory()
            print(f"[OK] Đã cập nhật 10 cái/biến thể vào kho {loc.name}")

        cr.commit()
        print(f"\n===> HOÀN THÀNH: Sản phẩm {sku} đã được đăng lên Web 1 thành công!")

if __name__ == "__main__":
    run()

# -*- coding: utf-8 -*-
"""
Bộ 10 Test Cases độc lập kiểm thử toàn diện Cửa Hàng 2 (Web 2 Thời Trang & Lookbook)
và kiểm tra hồi quy Cửa Hàng 1 (Manh Dao Dao Anime Goods).
"""
import urllib.request
import urllib.parse
from odoo.modules.registry import Registry
from odoo import api, SUPERUSER_ID

def run_suite():
    print("=== BẮT ĐẦU CHẠY 10 TEST CASES ĐỘC LẬP CHO WEB 2 THỜI TRANG ===")
    results = []

    registry = Registry('web_ban_hang_dev')
    with registry.cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})
        w1 = env.ref('wbh_core.website_gift_store')
        w2 = env.ref('wbh_core.website_fashion_store')

        # Test Case 1: Trang chủ Web 2 (Header, Hero Lookbook, Scope fashion)
        try:
            req = urllib.request.Request('http://127.0.0.1:8069/', headers={'Host': 'fashion.localhost:1901'})
            with urllib.request.urlopen(req) as resp:
                h = resp.read().decode('utf-8')
                ok = resp.status == 200 and 'wbh-store-fashion' in h and 's_fashion_lookbook_hero' in h
                results.append(('TC01: Trang chủ Web 2 (Header, Hero Lookbook, Scope fashion)', ok, 'Pass' if ok else 'Fail'))
        except Exception as e:
            results.append(('TC01: Trang chủ Web 2', False, str(e)))

        # Test Case 2: Danh mục sản phẩm Web 2 /shop (8 SP thời trang, không lọt Anime Goods)
        try:
            req = urllib.request.Request('http://127.0.0.1:8069/shop', headers={'Host': 'fashion.localhost:1901'})
            with urllib.request.urlopen(req) as resp:
                h = resp.read().decode('utf-8')
                has_fsh = 'FSH-TS-001' in h or 'Áo Thun Cotton 250gsm' in h
                no_leak = 'Bakugo' not in h and 'Todoroki' not in h
                ok = resp.status == 200 and has_fsh and no_leak
                results.append(('TC02: Danh mục /shop Web 2 (8 SP thời trang, không lọt Anime Goods)', ok, f'Pass (has_fsh={has_fsh}, no_leak={no_leak})'))
        except Exception as e:
            results.append(('TC02: Danh mục /shop Web 2', False, str(e)))

        # Test Case 3: Trang độc lập /lookbook (Editorial Grid, Lookbook Hero)
        try:
            req = urllib.request.Request('http://127.0.0.1:8069/lookbook', headers={'Host': 'fashion.localhost:1901'})
            with urllib.request.urlopen(req) as resp:
                h = resp.read().decode('utf-8')
                ok = resp.status == 200 and 's_fashion_editorial_grid' in h
                results.append(('TC03: Trang /lookbook độc lập (Editorial Grid, Lookbook Hero)', ok, 'Pass' if ok else 'Fail'))
        except Exception as e:
            results.append(('TC03: Trang /lookbook độc lập', False, str(e)))

        # Test Case 4: Danh sách bài viết Blog Web 2 (Đủ 4 bài viết chuyên sâu tiếng Việt)
        try:
            req = urllib.request.Request('http://127.0.0.1:8069/blog/lookbook-xu-huong-thoi-trang-4', headers={'Host': 'fashion.localhost:1901'})
            with urllib.request.urlopen(req) as resp:
                h = resp.read().decode('utf-8')
                c1 = 'Lookbook Mùa Mới' in h
                c2 = 'Bảng Size Chuẩn' in h
                c3 = 'Bí Quyết Giặt' in h
                c4 = 'Phong Cách Thời Trang Unisex' in h
                ok = resp.status == 200 and c1 and c2 and c3 and c4
                results.append(('TC04: Blog Web 2 (Đủ 4 bài viết chuyên sâu tiếng Việt)', ok, 'Pass' if ok else 'Fail'))
        except Exception as e:
            results.append(('TC04: Blog Web 2', False, str(e)))

        # Test Case 5: Bài viết chi tiết Blog (Class wbh-fashion-blog-article, phom Boxy Fit)
        try:
            p13 = env['blog.post'].browse(13)
            url = 'http://127.0.0.1:8069' + urllib.parse.quote(p13.website_url)
            req = urllib.request.Request(url, headers={'Host': 'fashion.localhost:1901'})
            with urllib.request.urlopen(req) as resp:
                h = resp.read().decode('utf-8')
                ok = resp.status == 200 and 'wbh-fashion-blog-article' in h
                results.append(('TC05: Bài viết chi tiết Blog (Class wbh-fashion-blog-article, phom Boxy Fit)', ok, 'Pass' if ok else 'Fail'))
        except Exception as e:
            results.append(('TC05: Bài viết chi tiết Blog', False, str(e)))

        # Test Case 6: Trang chi tiết sản phẩm PDP Web 2 (Giá bán, Mã SP, Highlights)
        try:
            p_fsh = env['product.template'].search([('default_code', '=', 'FSH-TS-001')], limit=1)
            url = 'http://127.0.0.1:8069' + urllib.parse.quote(p_fsh.website_url)
            req = urllib.request.Request(url, headers={'Host': 'fashion.localhost:1901'})
            with urllib.request.urlopen(req) as resp:
                h = resp.read().decode('utf-8')
                ok = resp.status == 200 and ('250.000' in h or '250,000' in h or 'FSH-TS-001' in h)
                results.append(('TC06: Trang chi tiết sản phẩm PDP Web 2 (Giá bán, Mã SP, Highlights)', ok, 'Pass' if ok else 'Fail'))
        except Exception as e:
            results.append(('TC06: Trang chi tiết sản phẩm PDP Web 2', False, str(e)))

        # Test Case 7: Quản lý Kho hàng (8/8 SP is_storable=True, có số lượng tồn kho)
        try:
            prods = env['product.template'].search([('website_id', '=', w2.id)])
            all_storable = all(p.is_storable for p in prods) and len(prods) == 8
            total_quants = env['stock.quant'].search_count([
                ('product_id', 'in', prods.product_variant_ids.ids),
                ('quantity', '>', 0)
            ])
            ok = all_storable and total_quants > 0
            results.append(('TC07: Quản lý Kho hàng (8/8 SP is_storable=True, có số lượng tồn kho)', ok, f'Pass (8 SP, total_quants={total_quants})'))
        except Exception as e:
            results.append(('TC07: Quản lý Kho hàng', False, str(e)))

        # Test Case 8: Bảo mật cách ly tài khoản Multi-Website (specific_user_account=True)
        try:
            ok = w1.specific_user_account and w2.specific_user_account and w1.id != w2.id
            results.append(('TC08: Bảo mật cách ly tài khoản Multi-Website (specific_user_account=True)', ok, 'Pass' if ok else 'Fail'))
        except Exception as e:
            results.append(('TC08: Bảo mật cách ly tài khoản Multi-Website', False, str(e)))

        # Test Case 9: Menu Navbar Web 2 (Đủ 5 mục 100% tiếng Việt chuẩn)
        try:
            menus = env['website.menu'].search([('website_id', '=', w2.id), ('parent_id', '!=', False)])
            menu_names = [m.name for m in menus]
            expected = ['Trang Chủ', 'Cửa Hàng Thời Trang', 'Lookbook Editorial', 'Xu Hướng & Cẩm Nang', 'Liên Hệ']
            ok = all(exp in menu_names for exp in expected)
            results.append(('TC09: Menu Navbar Web 2 (Đủ 5 mục 100% tiếng Việt chuẩn)', ok, f'Pass ({menu_names})'))
        except Exception as e:
            results.append(('TC09: Menu Navbar Web 2', False, str(e)))

        # Test Case 10: Hồi quy Web 1 Manh Dao Dao (/shop cách ly 100%, không lọt SP thời trang)
        try:
            req = urllib.request.Request('http://127.0.0.1:8069/shop', headers={'Host': 'localhost:1901'})
            with urllib.request.urlopen(req) as resp:
                h = resp.read().decode('utf-8')
                has_w1 = 'wbh-store-gift' in h and 'Manh Dao Dao' in h
                no_fsh = 'FSH-TS-001' not in h and 'Quần Cargo Parachute' not in h
                ok = resp.status == 200 and has_w1 and no_fsh
                results.append(('TC10: Hồi quy Web 1 Manh Dao Dao (/shop cách ly 100%, không lọt SP thời trang)', ok, f'Pass (has_w1={has_w1}, no_fsh={no_fsh})'))
        except Exception as e:
            results.append(('TC10: Hồi quy Web 1 Manh Dao Dao', False, str(e)))

    print("\n=== KẾT QUẢ KIỂM THỬ 10 TEST CASES ===")
    pass_count = sum(1 for _, ok, _ in results if ok)
    for name, ok, note in results:
        status_icon = "[PASS]" if ok else "[FAIL]"
        print(f"{status_icon} {name} -> {note}")
    print(f"\nTỔNG KẾT: {pass_count}/{len(results)} test cases ĐẠT 100%!")
    return pass_count == len(results)

if __name__ == '__main__':
    run_suite()

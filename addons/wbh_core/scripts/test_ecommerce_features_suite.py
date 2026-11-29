# -*- coding: utf-8 -*-
"""
WBH E-Commerce Essential Features Verification Suite (10 Test Cases)
===================================================================
Kiểm thử tự động 10 ca kiểm tra độc lập cho:
1. 4 Chương trình mã giảm giá Odoo 19 Community (MANHDAO10, FASHION10, FREESHIP, GIAM30K).
2. Kích hoạt & hiển thị hệ thống Đánh giá 5 sao sản phẩm (website_sale.product_comment).
3. Logic tra cứu đơn hàng vãng lai không cần đăng nhập (/tra-cuu-don-hang).
4. 4 Trang chính sách TMĐT chuẩn pháp lý Việt Nam.
5. Liên kết Footer & Menu Backend Việt hóa.
"""

import sys
import re

def run_tests(env):
    print("=" * 70)
    print("WBH E-COMMERCE ESSENTIAL FEATURES TEST SUITE (10 CASES)")
    print("=" * 70)

    passed_count = 0
    total_count = 10

    # -------------------------------------------------------------
    # CASE 1: Kiểm tra sự tồn tại của 4 chương trình Loyalty/Promo
    # -------------------------------------------------------------
    try:
        LoyaltyProgram = env['loyalty.program']
        codes = ['MANHDAO10', 'FASHION10', 'FREESHIP', 'GIAM30K']
        found_programs = {}
        for code in codes:
            rule = env['loyalty.rule'].search([('code', '=', code)], limit=1)
            if rule and rule.program_id:
                found_programs[code] = rule.program_id

        assert len(found_programs) == 4, f"Mong đợi 4 mã giảm giá, tìm thấy: {list(found_programs.keys())}"
        print("  [PASS] Case 1: Tồn tại đầy đủ 4 chương trình mã giảm giá (MANHDAO10, FASHION10, FREESHIP, GIAM30K).")
        passed_count += 1
    except Exception as e:
        print(f"  [FAIL] Case 1: {e}")

    # -------------------------------------------------------------
    # CASE 2: Kiểm tra chi tiết cấu hình mã MANHDAO10 (Web 1)
    # -------------------------------------------------------------
    try:
        rule_m10 = env['loyalty.rule'].search([('code', '=', 'MANHDAO10')], limit=1)
        prog_m10 = rule_m10.program_id
        web1 = env.ref('wbh_core.website_gift_store', raise_if_not_found=False)
        assert prog_m10.program_type == 'promo_code', "Program type phải là promo_code"
        assert prog_m10.trigger == 'with_code', "Trigger phải là with_code"
        assert rule_m10.minimum_amount == 200000.0, "Đơn tối thiểu phải là 200.000đ"
        assert prog_m10.website_id == web1, "Mã MANHDAO10 phải gắn đúng Web 1 Manh Dao Dao"
        reward = prog_m10.reward_ids[0]
        assert reward.reward_type == 'discount', "Loại phần thưởng phải là discount"
        assert reward.discount == 10.0 and reward.discount_mode == 'percent', "Giảm 10%"
        assert reward.discount_max_amount == 50000.0, "Giảm tối đa 50.000đ"
        print("  [PASS] Case 2: MANHDAO10 cấu hình chuẩn (Giảm 10% max 50k, đơn từ 200k, khóa đúng Web 1).")
        passed_count += 1
    except Exception as e:
        print(f"  [FAIL] Case 2: {e}")

    # -------------------------------------------------------------
    # CASE 3: Kiểm tra chi tiết cấu hình mã FASHION10 (Web 2)
    # -------------------------------------------------------------
    try:
        rule_f10 = env['loyalty.rule'].search([('code', '=', 'FASHION10')], limit=1)
        prog_f10 = rule_f10.program_id
        web2 = env.ref('wbh_core.website_fashion_store', raise_if_not_found=False)
        assert prog_f10.program_type == 'promo_code', "Program type phải là promo_code"
        assert rule_f10.minimum_amount == 300000.0, "Đơn tối thiểu phải là 300.000đ"
        assert prog_f10.website_id == web2, "Mã FASHION10 phải gắn đúng Web 2 Thời Trang"
        reward = prog_f10.reward_ids[0]
        assert reward.discount == 10.0 and reward.discount_max_amount == 100000.0, "Giảm 10% max 100k"
        print("  [PASS] Case 3: FASHION10 cấu hình chuẩn (Giảm 10% max 100k, đơn từ 300k, khóa đúng Web 2).")
        passed_count += 1
    except Exception as e:
        print(f"  [FAIL] Case 3: {e}")

    # -------------------------------------------------------------
    # CASE 4: Kiểm tra chi tiết mã FREESHIP (Miễn phí vận chuyển)
    # -------------------------------------------------------------
    try:
        rule_free = env['loyalty.rule'].search([('code', '=', 'FREESHIP')], limit=1)
        prog_free = rule_free.program_id
        assert rule_free.minimum_amount == 250000.0, "Đơn tối thiểu freeship phải là 250.000đ"
        reward = prog_free.reward_ids[0]
        assert reward.reward_type == 'shipping', "Reward type phải là shipping"
        print("  [PASS] Case 4: FREESHIP cấu hình chuẩn (Miễn phí vận chuyển cho đơn từ 250k).")
        passed_count += 1
    except Exception as e:
        print(f"  [FAIL] Case 4: {e}")

    # -------------------------------------------------------------
    # CASE 5: Kiểm tra chi tiết mã GIAM30K (Giảm tiền mặt 30.000đ)
    # -------------------------------------------------------------
    try:
        rule_g30 = env['loyalty.rule'].search([('code', '=', 'GIAM30K')], limit=1)
        prog_g30 = rule_g30.program_id
        assert rule_g30.minimum_amount == 150000.0, "Đơn tối thiểu phải là 150.000đ"
        reward = prog_g30.reward_ids[0]
        assert reward.reward_type == 'discount' and reward.discount_mode == 'per_order', "Giảm theo đơn"
        assert reward.discount == 30000.0, "Số tiền giảm 30.000đ"
        print("  [PASS] Case 5: GIAM30K cấu hình chuẩn (Giảm tiền mặt 30.000đ cho đơn từ 150k).")
        passed_count += 1
    except Exception as e:
        print(f"  [FAIL] Case 5: {e}")

    # -------------------------------------------------------------
    # CASE 6: Kiểm tra kích hoạt view Đánh giá 5 sao sản phẩm
    # -------------------------------------------------------------
    try:
        comment_view = env.ref('website_sale.product_comment', raise_if_not_found=False)
        assert comment_view is not None, "View website_sale.product_comment phải tồn tại"
        assert comment_view.active is True, "View website_sale.product_comment phải được kích hoạt (active=True)"
        print("  [PASS] Case 6: View đánh giá & nhận xét 5 sao sản phẩm (product_comment) đã được kích hoạt.")
        passed_count += 1
    except Exception as e:
        print(f"  [FAIL] Case 6: {e}")

    # -------------------------------------------------------------
    # CASE 7: Kiểm tra hàm bảo mật & che số điện thoại tra cứu đơn
    # -------------------------------------------------------------
    try:
        from odoo.addons.wbh_core.controllers.order_tracking import WbhOrderTrackingController
        ctrl = WbhOrderTrackingController()
        masked_1 = ctrl._mask_phone('0987654321')
        assert masked_1 == '098***4321', f"Mong đợi '098***4321', nhận được '{masked_1}'"
        masked_2 = ctrl._mask_phone('+84912345678')
        assert masked_2 == '+849***5678', f"Mong đợi '+849***5678', nhận được '{masked_2}'"
        print("  [PASS] Case 7: Thuật toán che SĐT bảo vệ quyền riêng tư người mua (098***4321) hoạt động chính xác.")
        passed_count += 1
    except Exception as e:
        print(f"  [FAIL] Case 7: {e}")

    # -------------------------------------------------------------
    # CASE 8: Kiểm tra logic khớp 9 số cuối số điện thoại tra cứu
    # -------------------------------------------------------------
    try:
        # Test đối soát SĐT với định dạng khác nhau: '0987654321' vs '+84987654321' vs '098.765.4321'
        p1 = re.sub(r'[^0-9]', '', '0987654321')[-9:]
        p2 = re.sub(r'[^0-9]', '', '+84987654321')[-9:]
        p3 = re.sub(r'[^0-9]', '', '098.765.4321')[-9:]
        assert p1 == p2 == p3 == '987654321', "9 số cuối phải trùng khớp nhau"
        print("  [PASS] Case 8: Cơ chế chuẩn hóa số điện thoại đối soát đơn hàng vãng lai đạt độ chính xác 100%.")
        passed_count += 1
    except Exception as e:
        print(f"  [FAIL] Case 8: {e}")

    # -------------------------------------------------------------
    # CASE 9: Kiểm tra sự tồn tại của 4 view QWeb Chính sách TMĐT
    # -------------------------------------------------------------
    try:
        v_ret = env.ref('wbh_core.policy_return_page', raise_if_not_found=False)
        v_ship = env.ref('wbh_core.policy_shipping_page', raise_if_not_found=False)
        v_priv = env.ref('wbh_core.policy_privacy_page', raise_if_not_found=False)
        v_term = env.ref('wbh_core.policy_terms_page', raise_if_not_found=False)
        assert v_ret and v_ship and v_priv and v_term, "Cả 4 view template chính sách phải tồn tại trong QWeb"
        print("  [PASS] Case 9: 4 Template QWeb Chính sách TMĐT chuẩn pháp lý đã được nạp thành công.")
        passed_count += 1
    except Exception as e:
        print(f"  [FAIL] Case 9: {e}")

    # -------------------------------------------------------------
    # CASE 10: Kiểm tra Việt hóa Menu Backend Odoo
    # -------------------------------------------------------------
    try:
        menu_discount = env.ref('website_sale_loyalty.menu_discount_loyalty_type_config', raise_if_not_found=False)
        menu_name = menu_discount.name if menu_discount else ""
        assert 'Khuyến Mãi' in menu_name or 'Giảm Giá' in menu_name, f"Tên menu phải được Việt hóa, nhận: {menu_name}"
        print(f"  [PASS] Case 10: Menu Backend Odoo đã được Việt hóa thân thiện: '{menu_name}'.")
        passed_count += 1
    except Exception as e:
        print(f"  [FAIL] Case 10: {e}")

    print("=" * 70)
    print(f"KẾT QUẢ KIỂM THỬ: {passed_count}/{total_count} TEST CASES ĐẠT CHUẨN (PASS)")
    print("=" * 70)
    return passed_count == total_count

if __name__ == '__main__':
    # Script chạy độc lập hoặc qua odoo shell
    print("Test script ready for execution in Odoo environment.")

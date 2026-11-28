# -*- coding: utf-8 -*-
"""Script mô phỏng Ngân Hàng Giả Lập chuyển tiền thành công cho đơn hàng VietQR trên Local.

Cách dùng:
  1. Mô phỏng đơn hàng mới nhất đang chờ thanh toán:
     python3 /mnt/extra-addons/wbh_core/scripts/mock_bank_transfer.py
  2. Mô phỏng đơn hàng cụ thể:
     python3 /mnt/extra-addons/wbh_core/scripts/mock_bank_transfer.py S00002
     python3 /mnt/extra-addons/wbh_core/scripts/mock_bank_transfer.py WBHS00002
"""
import os
import sys

from markupsafe import Markup, escape

import odoo
from odoo import SUPERUSER_ID, api, fields
from odoo.modules.registry import Registry


def run_mock_transfer(db_name, target_ref=None):
    odoo.tools.config.parse_config(['-c', '/etc/odoo/odoo.conf', '-d', db_name])
    registry = Registry(db_name)
    with registry.cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})
        Tx = env['payment.transaction']

        if target_ref:
            clean_ref = target_ref.strip()
            tx = Tx.search([
                '|', '|',
                ('reference', '=ilike', clean_ref),
                ('wbh_vietqr_reference', '=ilike', clean_ref),
                ('sale_order_ids.name', '=ilike', clean_ref),
            ], order='id desc', limit=1)
        else:
            # Tự động tìm giao dịch VietQR mới nhất đang chờ thanh toán (pending hoặc draft)
            tx = Tx.search([
                ('provider_code', '=', 'vietqr'),
                ('state', 'in', ('pending', 'draft')),
            ], order='id desc', limit=1)
            if not tx:
                # Nếu không có pending, lấy giao dịch mới nhất bất kỳ để xem
                tx = Tx.search([('provider_code', '=', 'vietqr')], order='id desc', limit=1)

        if not tx:
            print("======================================================================")
            print("[NGÂN HÀNG GIẢ LẬP] Không tìm thấy giao dịch VietQR nào trên hệ thống.")
            print("Vui lòng vào web http://localhost:1901 đặt 1 đơn hàng thử trước.")
            print("======================================================================")
            return False

        order = tx.sale_order_ids[:1]
        order_name = order.name if order else tx.reference
        customer = order.partner_id.name if order else tx.partner_id.name

        print("======================================================================")
        print("          NGÂN HÀNG GIẢ LẬP VIETCOMBANK - LOCAL SANDBOX               ")
        print("======================================================================")
        print(f"  * Đơn hàng        : {order_name}")
        print(f"  * Khách hàng      : {customer}")
        print(f"  * Mã GD Odoo      : {tx.reference}")
        print(f"  * Mã nội dung QR  : {tx.wbh_vietqr_reference or tx.reference}")
        print(f"  * Số tiền cần CK  : {int(round(tx.amount)):,} VND")
        print(f"  * Trạng thái trước: {tx.state.upper()}")

        if tx.state == 'done':
            print("----------------------------------------------------------------------")
            print("  >>> Đơn hàng này ĐÃ ĐƯỢC XÁC NHẬN THANH TOÁN trước đó rồi!")
            if order:
                print(f"  >>> Trạng thái Sale Order: {order.state.upper()}")
                print(f"  >>> Phiếu xuất kho       : {', '.join(order.picking_ids.mapped('name')) or 'Chưa có'}")
            print("======================================================================")
            return True

        mock_tx_id = f"MOCK_VCB_{fields.Datetime.now().strftime('%Y%m%d%H%M%S')}"
        tx.write({
            'wbh_gateway_tx_id': mock_tx_id,
            'provider_reference': mock_tx_id,
        })
        tx._set_done(
            state_message=(
                f"Đã xác nhận thanh toán qua Ngân Hàng Giả Lập Vietcombank (Sandbox Test). "
                f"Số tiền: {int(round(tx.amount)):,} VND | Mã GD: {mock_tx_id}"
            )
        )
        tx._post_process()

        audit_body = Markup(
            "<p><strong>[Ngân Hàng Giả Lập Vietcombank]</strong> "
            "Đã mô phỏng chuyển khoản thành công đơn hàng <code>%s</code> "
            "— Số tiền: <strong>%s đ</strong> — Mã GD: <code>%s</code>.</p>"
        ) % (
            escape(tx.reference),
            escape(f"{int(round(tx.amount)):,}"),
            escape(mock_tx_id),
        )
        if order:
            order.message_post(body=audit_body)

        cr.commit()

        print("----------------------------------------------------------------------")
        print("  >>> XÁC NHẬN CHUYỂN KHOẢN THÀNH CÔNG! <<<")
        print(f"  * Trạng thái sau  : {tx.state.upper()} (Đã nhận tiền)")
        print(f"  * Mã GD Ngân hàng : {mock_tx_id}")
        if order:
            print(f"  * Trạng thái Đơn  : {order.state.upper()} (Chính thức thành Đơn hàng bán)")
            pickings = order.picking_ids.mapped('name')
            print(f"  * Phiếu xuất kho  : {', '.join(pickings) or 'Đang xử lý xuất kho'}")
            for m in order.picking_ids.mapped('move_ids'):
                print(f"    - Giữ kho SP    : {m.product_id.name} | Số lượng: {m.product_uom_qty} | Kho: {m.state}")
        print("======================================================================")
        print("  Giao diện web http://localhost:1901/payment/status sẽ tự động nhảy")
        print("  sang trang Cảm ơn / Xác nhận đơn hàng (/shop/confirmation)!")
        print("======================================================================")
        return True


if __name__ == '__main__':
    db = os.environ.get('ODOO_DB', 'web_ban_hang_dev')
    ref = sys.argv[1] if len(sys.argv) > 1 else None
    run_mock_transfer(db, ref)

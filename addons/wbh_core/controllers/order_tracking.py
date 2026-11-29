# -*- coding: utf-8 -*-
import re
from odoo import http, _
from odoo.http import request


class WbhOrderTrackingController(http.Controller):

    @staticmethod
    def _mask_phone(phone_str):
        """Che các chữ số giữa của số điện thoại: 0987654321 -> 098***4321, +84912345678 -> +849***5678"""
        if not phone_str:
            return ''
        clean = str(phone_str).strip()
        if len(clean) >= 9:
            prefix_len = 4 if clean.startswith('+') else 3
            suffix_len = 4
            if len(clean) > (prefix_len + suffix_len):
                return f"{clean[:prefix_len]}***{clean[-suffix_len:]}"
        return clean

    @http.route(
        ['/tra-cuu-don-hang'],
        type='http',
        auth='public',
        website=True,
        sitemap=True,
        methods=['GET', 'POST'],
    )
    def track_order(self, order_ref=None, phone=None, **kwargs):
        """Trang tra cứu hành trình đơn hàng nhanh cho khách vãng lai không cần đăng nhập."""
        website = request.website
        values = {
            'order_ref': order_ref or '',
            'phone': phone or '',
            'order': None,
            'error': None,
            'searched': False,
            'website': website,
            'mask_phone': self._mask_phone,
        }

        # Nếu người dùng gửi yêu cầu tra cứu
        if order_ref or phone:
            values['searched'] = True
            clean_ref = (order_ref or '').strip().lstrip('#')
            clean_phone = re.sub(r'\D', '', (phone or '').strip())

            if not clean_ref or not clean_phone:
                values['error'] = _("Vui lòng nhập đầy đủ Mã đơn hàng và Số điện thoại đặt hàng.")
                return request.render('wbh_core.order_tracking_page', values)

            # Lấy 9 chữ số cuối của SĐT để so khớp linh hoạt (+84 / 0...)
            phone_suffix = clean_phone[-9:] if len(clean_phone) >= 9 else clean_phone

            # Tìm kiếm các đơn hàng có mã phù hợp
            domain = [
                '|', '|',
                ('name', '=ilike', clean_ref),
                ('client_order_ref', '=ilike', clean_ref),
                ('transaction_ids.reference', '=ilike', f'%{clean_ref}%'),
            ]
            if website:
                domain = [('website_id', 'in', [website.id, False])] + domain

            candidates = request.env['sale.order'].sudo().search(domain, limit=10)

            matched_order = None
            for candidate in candidates:
                # Thu thập các số điện thoại liên quan
                contact_phones = []
                for partner in (candidate.partner_shipping_id, candidate.partner_id, candidate.partner_invoice_id):
                    if partner:
                        if partner.phone:
                            contact_phones.append(re.sub(r'\D', '', partner.phone))
                        if partner.mobile:
                            contact_phones.append(re.sub(r'\D', '', partner.mobile))

                # Kiểm tra cả ghi chú thông tin ship nếu có
                if hasattr(candidate, 'wbh_shipping_info_note') and candidate.wbh_shipping_info_note:
                    digits = re.findall(r'\d{9,11}', candidate.wbh_shipping_info_note)
                    contact_phones.extend(digits)

                # Đối chiếu số điện thoại
                for cp in contact_phones:
                    if cp and (cp[-9:] == phone_suffix or cp == clean_phone):
                        matched_order = candidate
                        break

                if matched_order:
                    break

            if matched_order:
                values['order'] = matched_order
                # Tính toán trạng thái thanh toán & vận chuyển
                is_paid = False
                if hasattr(matched_order, 'transaction_ids') and matched_order.transaction_ids:
                    is_paid = any(tx.state == 'done' for tx in matched_order.transaction_ids)
                if not is_paid and matched_order.state in ('sale', 'done'):
                    # Đơn hàng đã được xác nhận bán
                    is_paid = True

                values['is_paid'] = is_paid
            else:
                values['error'] = _(
                    "Không tìm thấy đơn hàng khớp với Mã đơn và Số điện thoại đã nhập. "
                    "Quý khách vui lòng kiểm tra lại thông tin hoặc nhắn tin cho shop để được hỗ trợ nhanh nhất."
                )

        return request.render('wbh_core.order_tracking_page', values)

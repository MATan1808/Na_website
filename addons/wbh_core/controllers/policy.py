# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request


class WbhPolicyController(http.Controller):

    @http.route(
        ['/chinh-sach-doi-tra'],
        type='http',
        auth='public',
        website=True,
        sitemap=True,
    )
    def policy_return(self, **kwargs):
        """Trang Chính sách đổi trả & hoàn tiền chuẩn TMĐT."""
        return request.render('wbh_core.policy_return_page', {
            'website': request.website,
        })

    @http.route(
        ['/chinh-sach-van-chuyen'],
        type='http',
        auth='public',
        website=True,
        sitemap=True,
    )
    def policy_shipping(self, **kwargs):
        """Trang Chính sách vận chuyển, giao nhận & gom đơn."""
        return request.render('wbh_core.policy_shipping_page', {
            'website': request.website,
        })

    @http.route(
        ['/chinh-sach-bao-mat'],
        type='http',
        auth='public',
        website=True,
        sitemap=True,
    )
    def policy_privacy(self, **kwargs):
        """Trang Chính sách bảo mật thông tin theo Nghị định 13/2023/NĐ-CP."""
        return request.render('wbh_core.policy_privacy_page', {
            'website': request.website,
        })

    @http.route(
        ['/dieu-khoan-dich-vu'],
        type='http',
        auth='public',
        website=True,
        sitemap=True,
    )
    def policy_terms(self, **kwargs):
        """Trang Điều khoản dịch vụ và quy chế hoạt động."""
        return request.render('wbh_core.policy_terms_page', {
            'website': request.website,
        })

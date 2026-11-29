# -*- coding: utf-8 -*-
from . import models
from . import controllers


def post_init_hook(env):
    """Cập nhật dữ liệu mặc định tiếng Việt cho website.checkout.step và res.company."""
    # 1. Cập nhật nhãn nút quay lại trên các bước checkout
    CheckoutStep = env['website.checkout.step']
    for step in CheckoutStep.search([]):
        if step.step_href == '/shop/checkout':
            step.with_context(lang='vi_VN').back_button_label = 'Quay lại địa chỉ'
            step.with_context(lang='en_US').back_button_label = 'Back to address'
        elif step.step_href == '/shop/cart':
            step.with_context(lang='vi_VN').back_button_label = 'Quay lại giỏ hàng'
            step.with_context(lang='en_US').back_button_label = 'Back to cart'
        elif step.step_href == '/shop/extra_info':
            step.with_context(lang='vi_VN').back_button_label = 'Quay lại thông tin bổ sung'
            step.with_context(lang='en_US').back_button_label = 'Back to extra info'

    # 2. Cập nhật thông tin công ty Manh Dao Dao
    company = env.ref('base.main_company', raise_if_not_found=False)
    if company:
        company.write({
            'name': 'Manh Dao Dao Anime Shop',
            'phone': '098.888.3600',
            'email': 'contact@manhdaodao.shop',
            'street': 'Quận 1, TP. Hồ Chí Minh',
            'city': 'Hồ Chí Minh',
            'website': 'https://manhdaodao.shop',
        })

    # 3. Đồng bộ tên Blog Web 1 & Web 2 chuẩn nhận diện thương hiệu
    w1 = env.ref('wbh_core.website_gift_store', raise_if_not_found=False)
    blog1 = env.ref('website_blog.blog_blog_1', raise_if_not_found=False)
    if blog1 and w1:
        blog1.write({
            'website_id': w1.id,
            'name': 'Góc Chia Sẻ Otaku · Cẩm Nang Anime Goods',
            'subtitle': 'Cẩm nang sưu tầm doll bông, bảo quản card bo góc và tin tức goods Boku no Hero Academia',
            'cover_properties': '{"background-color-class": "o_cc3", "background-image": "url(\'/wbh_core/static/src/img/anime_goods/bakugo_poster.jpg\')", "opacity": "0.35", "resize_class": "o_half_screen_height"}',
        })
        blog1.with_context(lang='vi_VN').write({
            'name': 'Góc Chia Sẻ Otaku · Cẩm Nang Anime Goods',
            'subtitle': 'Cẩm nang sưu tầm doll bông, bảo quản card bo góc và tin tức goods Boku no Hero Academia',
        })
        blog1.with_context(lang='en_US').write({
            'name': 'Otaku Community & Anime Goods Guides',
            'subtitle': 'Guides for cotton doll care, photocard preservation and Boku no Hero Academia news',
        })

    # 4. Việt hóa menu Blog trên thanh điều hướng website
    BlogMenu = env['website.menu']
    if w1:
        menu_w1 = BlogMenu.search([('website_id', '=', w1.id), ('url', '=', '/blog')], limit=1)
        if menu_w1:
            menu_w1.with_context(lang='vi_VN').name = 'Cẩm Nang Otaku'
            menu_w1.with_context(lang='en_US').name = 'Otaku Blog'
            menu_w1.name = 'Cẩm Nang Otaku'
    w2 = env.ref('wbh_core.website_fashion_store', raise_if_not_found=False)
    if w2:
        menu_w2 = BlogMenu.search([('website_id', '=', w2.id), ('url', '=', '/blog')], limit=1)
        if menu_w2:
            menu_w2.with_context(lang='vi_VN').name = 'Lookbook & Blog'
            menu_w2.with_context(lang='en_US').name = 'Lookbook & Blog'
            menu_w2.name = 'Lookbook & Blog'


def uninstall_hook(env):
    """Khôi phục record rule mặc định của website_sale khi gỡ cài đặt wbh_core."""
    default_public_rule = env.ref(
        'website_sale.product_template_public',
        raise_if_not_found=False,
    )
    if default_public_rule:
        default_public_rule.write({'active': True})

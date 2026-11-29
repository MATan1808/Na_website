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

    # 4. Việt hóa hệ thống Menu thanh điều hướng cho Web 1 & Web 2
    Menu = env['website.menu']
    w2 = env.ref('wbh_core.website_fashion_store', raise_if_not_found=False)
    if w1:
        top_w1 = Menu.search([('website_id', '=', w1.id), ('parent_id', '=', False)], limit=1)
        m_home1 = Menu.search([('website_id', '=', w1.id), ('url', '=', '/')], limit=1)
        if m_home1:
            m_home1.write({'name': 'Trang Chủ'})
        m_shop1 = Menu.search([('website_id', '=', w1.id), ('url', '=', '/shop')], limit=1)
        if m_shop1:
            m_shop1.write({'name': 'Cửa Hàng Goods'})
        m_blog1 = Menu.search([('website_id', '=', w1.id), ('url', '=', '/blog')], limit=1)
        if m_blog1:
            m_blog1.write({'name': 'Cẩm Nang Otaku'})
        m_contact1 = Menu.search([('website_id', '=', w1.id), ('url', '=', '/contactus')], limit=1)
        if m_contact1:
            m_contact1.write({'name': 'Liên Hệ'})

    if w2:
        top_w2 = Menu.search([('website_id', '=', w2.id), ('parent_id', '=', False)], limit=1)
        m_home2 = Menu.search([('website_id', '=', w2.id), ('url', '=', '/')], limit=1)
        if m_home2:
            m_home2.write({'name': 'Trang Chủ'})
        m_shop2 = Menu.search([('website_id', '=', w2.id), ('url', '=', '/shop')], limit=1)
        if m_shop2:
            m_shop2.write({'name': 'Cửa Hàng Thời Trang'})

        # Thêm / cập nhật Menu Lookbook
        m_lookbook = Menu.search([('website_id', '=', w2.id), ('url', '=', '/lookbook')], limit=1)
        if not m_lookbook and top_w2:
            Menu.create({
                'name': 'Lookbook Editorial',
                'url': '/lookbook',
                'parent_id': top_w2.id,
                'website_id': w2.id,
                'sequence': 30,
            })
        elif m_lookbook:
            m_lookbook.write({'name': 'Lookbook Editorial', 'sequence': 30})

        m_blog2 = Menu.search([('website_id', '=', w2.id), ('url', '=', '/blog')], limit=1)
        if m_blog2:
            m_blog2.write({'name': 'Xu Hướng & Cẩm Nang', 'sequence': 40})
        m_contact2 = Menu.search([('website_id', '=', w2.id), ('url', '=', '/contactus')], limit=1)
        if m_contact2:
            m_contact2.write({'name': 'Liên Hệ', 'sequence': 50})

    # 5. Việt hóa menu Backend cho Khuyến Mãi & Mã Giảm Giá
    menu_loyalty = env.ref('website_sale_loyalty.menu_loyalty', raise_if_not_found=False)
    if menu_loyalty:
        menu_loyalty.write({'name': 'Khuyến Mãi & Giảm Giá'})
    menu_discount = env.ref('website_sale_loyalty.menu_discount_loyalty_type_config', raise_if_not_found=False)
    if menu_discount:
        menu_discount.write({'name': 'Chương Trình Khuyến Mãi & Mã Giảm Giá'})
    menu_sale_loyalty = env.ref('sale_loyalty.menu_discount_loyalty_type_config', raise_if_not_found=False)
    if menu_sale_loyalty:
        menu_sale_loyalty.write({'name': 'Chương Trình Khuyến Mãi & Mã Giảm Giá'})

    # 6. Kích hoạt tính năng Đánh giá & Nhận xét sản phẩm 5 sao
    comment_view = env.ref('website_sale.product_comment', raise_if_not_found=False)
    if comment_view:
        comment_view.write({'active': True})


def uninstall_hook(env):
    """Khôi phục record rule mặc định của website_sale khi gỡ cài đặt wbh_core."""
    default_public_rule = env.ref(
        'website_sale.product_template_public',
        raise_if_not_found=False,
    )
    if default_public_rule:
        default_public_rule.write({'active': True})

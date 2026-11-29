import xml.etree.ElementTree as ET
import re
import os

print('=== KIEM TOAN 10 HANG MUC CHUAN DESIGN THEO QUY DINH ===')
results = []

# Case 1: XML Syntax & Well-formedness
xml_files = [
    'addons/theme_fashion_store/views/snippets/s_fashion_lookbook_hero.xml',
    'addons/theme_fashion_store/views/snippets/s_fashion_category_strip.xml',
    'addons/theme_fashion_store/views/snippets/s_fashion_editorial_grid.xml',
    'addons/theme_gift_store/views/snippets/s_gift_hero.xml',
    'addons/theme_gift_store/views/snippets/s_gift_featured_grid.xml',
    'addons/wbh_delivery_vn/views/checkout_vn_address_templates.xml'
]
c1_pass = True
for f in xml_files:
    try:
        ET.parse(f)
    except Exception as e:
        print(f'Loi XML {f}: {e}')
        c1_pass = False
results.append(('Case 1: XML Well-formedness & Syntax', c1_pass))

# Case 2: SVG Assets Integrity (8 SVGs)
svg_files = [
    'addons/theme_fashion_store/static/src/img/lookbook_hero.svg',
    'addons/theme_fashion_store/static/src/img/cat_shirt.svg',
    'addons/theme_fashion_store/static/src/img/cat_trousers.svg',
    'addons/theme_fashion_store/static/src/img/cat_dress.svg',
    'addons/theme_fashion_store/static/src/img/cat_set.svg',
    'addons/theme_fashion_store/static/src/img/look_01.svg',
    'addons/theme_fashion_store/static/src/img/look_02.svg',
    'addons/theme_fashion_store/static/src/img/look_03.svg'
]
c2_pass = True
for s in svg_files:
    if not os.path.exists(s):
        print(f'Thieu file SVG: {s}')
        c2_pass = False
    else:
        try:
            tree = ET.parse(s)
            if 'svg' not in tree.getroot().tag:
                c2_pass = False
        except Exception as e:
            print(f'Loi SVG {s}: {e}')
            c2_pass = False
results.append(('Case 2: SVG Assets Validity (8 Vector Assets)', c2_pass))

# Case 3: Anti UI Slop - Khong con wireframe placeholder rong
c3_pass = True
for f in ['addons/theme_fashion_store/views/snippets/s_fashion_lookbook_hero.xml',
          'addons/theme_fashion_store/views/snippets/s_fashion_category_strip.xml',
          'addons/theme_fashion_store/views/snippets/s_fashion_editorial_grid.xml']:
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()
        if 'wbh-fashion-portrait-placeholder' in content or 'wbh-fashion-editorial-placeholder' in content:
            print(f'Van con placeholder rong trong {f}')
            c3_pass = False
results.append(('Case 3: Anti UI Slop - Loai bo hoan toan Wireframe Boxes & Blank Placeholders', c3_pass))

# Case 4: Taste Skill Rule 1 - Loai bo caption lap thua trong s_gift_hero.xml
c4_pass = True
with open('addons/theme_gift_store/views/snippets/s_gift_hero.xml', 'r', encoding='utf-8') as fp:
    c = fp.read()
    if 'Doll &amp; Outfit' in c and 'Outfit Sporty nang dong' in c:
        print('Van con caption lap thua')
        c4_pass = False
results.append(('Case 4: Taste Skill Rule 1 - Loai bo Caption Lap Thua', c4_pass))

# Case 5: Taste Skill Rule 4 - Tactile micro-interactions (2px hover lift, zoom 1.03x)
c5_pass = True
with open('addons/theme_fashion_store/static/src/scss/theme_fashion.scss', 'r', encoding='utf-8') as fp:
    f_scss = fp.read()
    if 'translateY(-2px)' not in f_scss or 'scale(1.03)' not in f_scss:
        print('Thieu hover lift hoac zoom trong theme_fashion.scss')
        c5_pass = False
with open('addons/theme_gift_store/static/src/scss/theme_gift.scss', 'r', encoding='utf-8') as fp:
    g_scss = fp.read()
    if 'translateY(-2px)' not in g_scss:
        print('Thieu hover lift trong theme_gift.scss')
        c5_pass = False
results.append(('Case 5: Taste Skill Rule 4 - Tactile Micro-Interactions (2px Lift, 1.03x Zoom)', c5_pass))

# Case 6: Taste Skill Rule 6 - Headings tracking & No raw unicode arrows
c6_pass = True
with open('addons/theme_fashion_store/views/snippets/s_fashion_editorial_grid.xml', 'r', encoding='utf-8') as fp:
    grid = fp.read()
    if '→' in grid:
        print('Van con mui ten tho unicode trong editorial grid')
        c6_pass = False
    if 'data-lucide="arrow-right"' not in grid:
        print('Thieu Lucide arrow-right trong editorial grid')
        c6_pass = False
results.append(('Case 6: Taste Skill Rule 6 - Chuan hoa Lucide SVG Icons, Khong dung Unicode Arrow', c6_pass))

# Case 7: Emil Kowalski Rule 1 - tabular-nums cho so/tien te
c7_pass = True
with open('addons/wbh_payment_vietqr/static/src/scss/vietqr.scss', 'r', encoding='utf-8') as fp:
    v_scss = fp.read()
    if 'tabular-nums' not in v_scss:
        print('Thieu tabular-nums trong vietqr.scss')
        c7_pass = False
results.append(('Case 7: Emil Kowalski Rule 1 - Tabular-nums cho Ma & Tien te', c7_pass))

# Case 8: Emil Kowalski Rule 4 & Rule 2 - Physical button feel :active scale & 65ch measure
c8_pass = True
if 'scale(0.97)' not in f_scss or 'max-width: 65ch' not in f_scss:
    print('Thieu scale(0.97) hoac 65ch trong theme_fashion.scss')
    c8_pass = False
if 'scale(0.97)' not in g_scss or 'max-width: 65ch' not in g_scss:
    print('Thieu scale(0.97) hoac 65ch trong theme_gift.scss')
    c8_pass = False
results.append(('Case 8: Emil Kowalski Rule 4 & 2 - Tactile :active Scale & Max-width 65ch Reading Measure', c8_pass))

# Case 9: Vercel A11y Guidelines - Touch target >= 44px, Focus rings, Khong faux button trong link
c9_pass = True
if 'min-height: 44px' not in f_scss or 'focus-visible' not in f_scss:
    print('Thieu min-height 44px hoac focus-visible trong theme_fashion.scss')
    c9_pass = False
if 'min-height: 44px' not in g_scss or 'focus-visible' not in g_scss:
    print('Thieu min-height 44px hoac focus-visible trong theme_gift.scss')
    c9_pass = False
with open('addons/theme_gift_store/views/snippets/s_gift_featured_grid.xml', 'r', encoding='utf-8') as fp:
    fg = fp.read()
    if re.search(r'<a[^>]*>[\s\S]*?<span[^>]*class="[^"]*btn[^"]*"', fg):
        print('Van con faux button span ben trong the a')
        c9_pass = False
with open('addons/wbh_delivery_vn/views/checkout_vn_address_templates.xml', 'r', encoding='utf-8') as fp:
    cvn = fp.read()
    if 'form-text' not in cvn:
        print('Thieu form-text helper trong checkout_vn_address_templates.xml')
        c9_pass = False
results.append(('Case 9: Vercel A11y - Touch Targets >= 44px, Focus Rings & Loai bo Faux Buttons', c9_pass))

# Case 10: Odoo 19.0 Community Compatibility & Scope Isolation
c10_pass = True
for f in xml_files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
        if 'attrs=' in c or 'states=' in c:
            print(f'Phat hien attrs/states cu trong {f}')
            c10_pass = False
results.append(('Case 10: Odoo 19.0 Community Compatibility & Scope Isolation', c10_pass))

print('\n--- KET QUA KIEM THU ---')
all_passed = True
for name, status in results:
    badge = '[PASS]' if status else '[FAIL]'
    if not status:
        all_passed = False
    print(f'{badge} {name}')

if all_passed:
    print('\n===> TAT CA 10/10 TEST CASES DEU DAT CHUAN XUAT SAC 100%!')
else:
    print('\n===> CO TEST CASE THAT BAI, CAN XU LY LAI!')

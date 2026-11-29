(function () {
    'use strict';

    /**
     * Theme Web 1 — Manh Dao Dao Anime Goods Shop: Motion, Livechat & Price Formatting Helpers (Odoo 19.0 Community)
     * Nguyên tắc Unslop: KHÔNG bao giờ ẩn nội dung (opacity: 0) khi tải hoặc cuộn nhanh.
     */
    var HEX_COLOR_RE = /^#[0-9a-fA-F]{3,8}$/;
    var TRAILING_DECIMALS_RE = /([.,]00)(?=\s*₫|\s*đ|\s*$)/g;
    var toastTimer = null;

    function isWebsiteBuilderEditMode() {
        var body = document.body;
        var docEl = document.documentElement;
        return Boolean(
            (body && (body.classList.contains('editor_enable') || body.classList.contains('o_editable'))) ||
            (docEl && docEl.classList.contains('o_website_preview'))
        );
    }

    function isReducedMotion() {
        return Boolean(
            window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches
        );
    }

    function renderLucideIcons(root) {
        if (!window.lucide || typeof window.lucide.createIcons !== 'function') {
            return;
        }
        try {
            window.lucide.createIcons({
                root: root || document,
                attrs: {
                    'stroke-width': '1.65',
                    'aria-hidden': 'true',
                },
            });
        } catch (_err) {
            // Bỏ qua an toàn nếu một node không hợp lệ
        }
    }

    function applyTagDotColors(scopeEl) {
        var dots = scopeEl.querySelectorAll('[data-wbh-dot-color]');
        dots.forEach(function (dot) {
            var color = (dot.getAttribute('data-wbh-dot-color') || '').trim();
            if (HEX_COLOR_RE.test(color)) {
                dot.style.backgroundColor = color;
            }
        });
    }

    function stripPriceTrailingDecimals(el) {
        if (!el || !el.textContent) {
            return;
        }
        var current = el.textContent;
        var cleaned = current.replace(TRAILING_DECIMALS_RE, '');
        if (cleaned !== current) {
            el.textContent = cleaned;
        }
    }

    function bindPriceRangeFormatting(scopeEl) {
        var selector = '#o_wsale_price_range_option .multirange-min, #o_wsale_price_range_option .multirange-max, .wbh-price-label';
        function cleanAll() {
            scopeEl.querySelectorAll(selector).forEach(stripPriceTrailingDecimals);
        }
        cleanAll();

        if (typeof window.MutationObserver !== 'function') {
            return;
        }
        var priceContainers = scopeEl.querySelectorAll('#o_wsale_price_range_option');
        if (!priceContainers.length) {
            return;
        }
        priceContainers.forEach(function (container) {
            if (container.dataset.wbhPriceObserved === '1') {
                return;
            }
            container.dataset.wbhPriceObserved = '1';
            var observer = new window.MutationObserver(function () {
                container.querySelectorAll('.multirange-min, .multirange-max').forEach(stripPriceTrailingDecimals);
            });
            observer.observe(container, {
                childList: true,
                subtree: true,
                characterData: true,
            });
        });
    }

    function showToast(scopeEl, message) {
        var toastEl = scopeEl.querySelector('#wbhGiftToast');
        if (!toastEl || !message) {
            return;
        }
        toastEl.textContent = message;
        toastEl.hidden = false;
        toastEl.classList.add('is-visible');
        if (toastTimer) {
            window.clearTimeout(toastTimer);
        }
        toastTimer = window.setTimeout(function () {
            toastEl.classList.remove('is-visible');
            toastEl.hidden = true;
        }, 3200);
    }

    function copyTextToClipboard(text) {
        if (navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
            return navigator.clipboard.writeText(text).then(
                function () { return true; },
                function () { return fallbackCopy(text); }
            );
        }
        return Promise.resolve(fallbackCopy(text));
    }

    function fallbackCopy(text) {
        try {
            var area = document.createElement('textarea');
            area.value = text;
            area.setAttribute('readonly', 'readonly');
            area.style.position = 'fixed';
            area.style.opacity = '0';
            area.style.left = '-9999px';
            document.body.appendChild(area);
            area.select();
            var ok = document.execCommand('copy');
            document.body.removeChild(area);
            return Boolean(ok);
        } catch (_err) {
            return false;
        }
    }

    function findLivechatTriggerElement() {
        var roots = document.querySelectorAll('.o-livechat-root');
        for (var i = 0; i < roots.length; i += 1) {
            var root = roots[i];
            var searchRoot = root.shadowRoot || root;
            var btn = searchRoot.querySelector(
                'button.o-livechat-LivechatButton, [part="openChatButton"], .o-mail-ChatHub-bubbleBtn, .o-mail-ChatWindow-header'
            );
            if (btn) {
                return btn;
            }
        }
        return document.querySelector('button.o-livechat-LivechatButton, .o_livechat_button');
    }

    function triggerOdooLivechat(scopeEl, productTitle) {
        var shareText = productTitle
            ? (productTitle + ' — ' + window.location.href)
            : window.location.href;
        copyTextToClipboard(shareText).then(function () {
            var triggerEl = findLivechatTriggerElement();
            if (triggerEl) {
                triggerEl.click();
                showToast(scopeEl, 'Đã chép tên & link SP — Đang mở chat tư vấn');
                return;
            }
            window.setTimeout(function () {
                var retryEl = findLivechatTriggerElement();
                if (retryEl) {
                    retryEl.click();
                    showToast(scopeEl, 'Đã chép tên & link SP — Đang mở chat tư vấn');
                } else {
                    openFloatingContactMenu(scopeEl, true);
                    showToast(scopeEl, 'Đã chép tên & link SP — Chọn Facebook để nhắn ngay');
                }
            }, 350);
        });
    }

    function openFloatingContactMenu(scopeEl, openState) {
        var root = scopeEl.querySelector('[data-wbh-floating-root="true"]');
        if (!root) {
            return;
        }
        var toggleBtn = root.querySelector('[data-wbh-floating-toggle="true"]');
        var menuEl = root.querySelector('.wbh-gift-floating-menu');
        if (!toggleBtn || !menuEl) {
            return;
        }
        var shouldOpen = typeof openState === 'boolean' ? openState : menuEl.hidden;
        if (shouldOpen) {
            menuEl.hidden = false;
            root.classList.add('is-open');
            toggleBtn.setAttribute('aria-expanded', 'true');
            if (window.gsap && !isWebsiteBuilderEditMode() && !isReducedMotion()) {
                window.gsap.fromTo(
                    menuEl,
                    { y: 8, opacity: 0 },
                    {
                        y: 0,
                        opacity: 1,
                        duration: 0.22,
                        ease: 'power2.out',
                        clearProps: 'transform,opacity',
                    }
                );
            }
        } else {
            root.classList.remove('is-open');
            toggleBtn.setAttribute('aria-expanded', 'false');
            menuEl.hidden = true;
        }
    }

    function bindContactAndCopyActions(scopeEl) {
        scopeEl.querySelectorAll('[data-wbh-action="copy-product"], .wbh-btn-tactile-copy').forEach(function (btn) {
            if (btn.dataset.wbhBound === '1') {
                return;
            }
            btn.dataset.wbhBound = '1';
            btn.addEventListener('click', function () {
                var title = btn.getAttribute('data-wbh-product-name') || document.title;
                var text = title + '\n' + window.location.href;
                copyTextToClipboard(text).then(function (ok) {
                    if (ok) {
                        btn.classList.add('is-copied');
                        window.setTimeout(function () {
                            btn.classList.remove('is-copied');
                        }, 2200);
                    }
                    showToast(
                        scopeEl,
                        ok ? 'Đã sao chép: ' + title : 'Không thể truy cập clipboard'
                    );
                });
            });
        });

        scopeEl.querySelectorAll('[data-wbh-action="livechat"]').forEach(function (btn) {
            if (btn.dataset.wbhBound === '1') {
                return;
            }
            btn.dataset.wbhBound = '1';
            btn.addEventListener('click', function () {
                var title = btn.getAttribute('data-wbh-product-name') || '';
                triggerOdooLivechat(scopeEl, title);
            });
        });

        var floatRoot = scopeEl.querySelector('[data-wbh-floating-root="true"]');
        var toggleBtn = floatRoot && floatRoot.querySelector('[data-wbh-floating-toggle="true"]');
        if (toggleBtn && toggleBtn.dataset.wbhBound !== '1') {
            toggleBtn.dataset.wbhBound = '1';
            toggleBtn.addEventListener('click', function () {
                openFloatingContactMenu(scopeEl);
            });
            document.addEventListener('click', function (ev) {
                if (floatRoot.classList.contains('is-open') && !floatRoot.contains(ev.target)) {
                    openFloatingContactMenu(scopeEl, false);
                }
            });
            document.addEventListener('keydown', function (ev) {
                if (ev.key === 'Escape' && floatRoot.classList.contains('is-open')) {
                    openFloatingContactMenu(scopeEl, false);
                    toggleBtn.focus();
                }
            });
        }
    }

    function bindStickyCartBar(scopeEl) {
        var stickyBar = scopeEl.querySelector('.wbh-gift-sticky-bar');
        var triggerBtns = scopeEl.querySelectorAll('[data-wbh-trigger-cart="true"]');
        triggerBtns.forEach(function (btn) {
            if (btn.dataset.wbhBound === '1') {
                return;
            }
            btn.dataset.wbhBound = '1';
            btn.addEventListener('click', function () {
                var mainAddBtn = document.getElementById('add_to_cart');
                if (mainAddBtn) {
                    mainAddBtn.click();
                }
            });
        });

        if (!stickyBar) {
            return;
        }
        var mainCta = document.getElementById('add_to_cart');
        if (!mainCta || typeof window.IntersectionObserver !== 'function') {
            return;
        }
        stickyBar.classList.add('wbh-sticky-hidden');
        var observer = new window.IntersectionObserver(
            function (entries) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        stickyBar.classList.add('wbh-sticky-hidden');
                    } else {
                        stickyBar.classList.remove('wbh-sticky-hidden');
                    }
                });
            },
            { threshold: 0.1 }
        );
        observer.observe(mainCta);
    }

    /**
     * 3D Cylindrical Carousel Showcase (Emil Kowalski 3D Cylinder Motion)
     * Đặt các thẻ anime goods vào không gian hình trụ 3D khép kín với bán kính polygon toán học.
     */
    function init3DCylindricalCarousel(scopeEl) {
        var viewport = scopeEl.querySelector('[data-wbh-carousel-viewport="true"]');
        if (!viewport) {
            return;
        }
        var stage = viewport.querySelector('[data-wbh-carousel-stage="true"]');
        if (!stage) {
            return;
        }
        var cards = stage.querySelectorAll('.wbh-3d-card');
        if (!cards.length) {
            return;
        }
        var dotsContainer = scopeEl.querySelector('[data-wbh-carousel-dots="true"]');
        var prevBtn = scopeEl.querySelector('[data-wbh-carousel-prev="true"]');
        var nextBtn = scopeEl.querySelector('[data-wbh-carousel-next="true"]');

        var itemCount = cards.length;
        var stepAngle = 360 / itemCount;
        var dots = [];

        function getCardWidth() {
            return window.innerWidth < 768 ? 250 : 290;
        }

        function calculateRadius() {
            var w = getCardWidth();
            return Math.round(w / (2 * Math.tan(Math.PI / itemCount))) + 35;
        }

        var radius = calculateRadius();

        // 1. Định vị các thẻ card theo góc hình trụ 3D
        function layoutCards() {
            radius = calculateRadius();
            cards.forEach(function (card, i) {
                var cardAngle = i * stepAngle;
                card.style.transform = 'rotateY(' + cardAngle + 'deg) translateZ(' + radius + 'px)';
            });
        }
        layoutCards();

        // 2. Tạo Indicator Dots
        if (dotsContainer && !dotsContainer.hasChildNodes()) {
            for (var i = 0; i < itemCount; i += 1) {
                (function (idx) {
                    var dot = document.createElement('button');
                    dot.type = 'button';
                    dot.className = 'wbh-3d-dot' + (idx === 0 ? ' is-active' : '');
                    dot.setAttribute('aria-label', 'Xem mẫu #' + (idx + 1));
                    dot.addEventListener('click', function () {
                        rotateToIndex(idx);
                    });
                    dotsContainer.appendChild(dot);
                    dots.push(dot);
                })(i);
            }
        }

        var currentAngle = 0;
        var targetAngle = 0;
        var isDragging = false;
        var startX = 0;
        var lastX = 0;
        var startAngle = 0;
        var velocity = 0;
        var moved = false;

        function applyRotation(angle) {
            stage.style.transform = 'rotateY(' + angle + 'deg)';
        }

        function updateActiveDot() {
            var activeIdx = ((-Math.round(currentAngle / stepAngle) % itemCount) + itemCount) % itemCount;
            dots.forEach(function (dot, idx) {
                dot.classList.toggle('is-active', idx === activeIdx);
            });
        }

        function snapToNearest() {
            var nearestIndex = Math.round(targetAngle / stepAngle);
            targetAngle = nearestIndex * stepAngle;
            stage.style.transition = 'transform 560ms cubic-bezier(0.16, 1, 0.3, 1)';
            currentAngle = targetAngle;
            applyRotation(currentAngle);
            updateActiveDot();
        }

        function rotateStep(direction) {
            targetAngle += direction * stepAngle;
            snapToNearest();
        }

        function rotateToIndex(index) {
            targetAngle = -index * stepAngle;
            snapToNearest();
        }

        // Pointer Drag & Touch Handling
        viewport.addEventListener('pointerdown', function (e) {
            if (e.target.closest('button, a')) {
                return;
            }
            isDragging = true;
            moved = false;
            startX = e.clientX;
            lastX = e.clientX;
            startAngle = currentAngle;
            velocity = 0;
            stage.style.transition = 'none';
        });

        window.addEventListener('pointermove', function (e) {
            if (!isDragging) {
                return;
            }
            var deltaX = e.clientX - startX;
            if (Math.abs(deltaX) > 4) {
                moved = true;
            }
            velocity = e.clientX - lastX;
            lastX = e.clientX;
            currentAngle = startAngle + deltaX * 0.28;
            applyRotation(currentAngle);
        });

        function endDrag() {
            if (!isDragging) {
                return;
            }
            isDragging = false;
            var momentum = velocity * 4;
            targetAngle = currentAngle + momentum;
            snapToNearest();
        }

        window.addEventListener('pointerup', endDrag);
        window.addEventListener('pointercancel', endDrag);

        // Chặn click nhầm vào card link nếu người dùng vừa drag
        stage.addEventListener('click', function (e) {
            if (moved) {
                e.preventDefault();
                e.stopPropagation();
                moved = false;
            }
        }, true);

        // Điều hướng nút trước / sau
        if (prevBtn && prevBtn.dataset.wbhBound !== '1') {
            prevBtn.dataset.wbhBound = '1';
            prevBtn.addEventListener('click', function () {
                rotateStep(1);
            });
        }
        if (nextBtn && nextBtn.dataset.wbhBound !== '1') {
            nextBtn.dataset.wbhBound = '1';
            nextBtn.addEventListener('click', function () {
                rotateStep(-1);
            });
        }

        // Con lăn chuột ngang nhẹ nhàng (không block scroll dọc trang)
        viewport.addEventListener('wheel', function (e) {
            if (Math.abs(e.deltaX) > Math.abs(e.deltaY) && Math.abs(e.deltaX) > 10) {
                e.preventDefault();
                targetAngle -= e.deltaX * 0.12;
                snapToNearest();
            }
        }, { passive: false });

        // Căn lại bán kính khi resize màn hình
        window.addEventListener('resize', function () {
            layoutCards();
            applyRotation(currentAngle);
        });
    }

    function initSubtleHeroMotion(scopeEl) {
        if (!window.gsap) {
            return;
        }
        var galleryItems = scopeEl.querySelectorAll('.s_gift_hero .wbh-gift-hero__gallery-item');
        if (galleryItems.length) {
            window.gsap.fromTo(
                galleryItems,
                { y: 10 },
                {
                    y: 0,
                    duration: 0.42,
                    stagger: 0.06,
                    ease: 'power2.out',
                    clearProps: 'transform',
                }
            );
        }
    }

    function bootstrapGiftStore() {
        var scopeEl = document.querySelector('#wrapwrap.wbh-store-gift');
        if (!scopeEl) {
            return;
        }
        renderLucideIcons(scopeEl);
        applyTagDotColors(scopeEl);
        bindPriceRangeFormatting(scopeEl);
        bindContactAndCopyActions(scopeEl);
        bindStickyCartBar(scopeEl);

        if (isWebsiteBuilderEditMode() || isReducedMotion()) {
            return;
        }
        initSubtleHeroMotion(scopeEl);
        init3DCylindricalCarousel(scopeEl);
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', bootstrapGiftStore);
    } else {
        bootstrapGiftStore();
    }
})();

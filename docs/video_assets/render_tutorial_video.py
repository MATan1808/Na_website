# -*- coding: utf-8 -*-
"""Script sản xuất video hướng dẫn Quản trị Sản phẩm Odoo 19.0 theo chuẩn AIaC 360-video.
Tạo video MP4 1080p hoàn chỉnh kèm voiceover tiếng Việt và visual overlays.
Được tối ưu hoá pre-rendering: tốc độ render siêu nhanh, hoàn toàn không bị nghẽn pipe buffer.
"""
import asyncio
import os
import subprocess
import sys

# Đảm bảo UTF-8 cho stdout/stderr trên Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

import numpy as np
from PIL import Image, ImageDraw, ImageFont
import edge_tts
import imageio_ffmpeg

ASSETS_DIR = r"F:\BACKUP_LINUX\web_ban_hang\docs\video_assets"
OUTPUT_VIDEO = os.path.join(ASSETS_DIR, "huong_dan_quan_tri_san_pham.mp4")
TEMP_VIDEO_NO_AUDIO = os.path.join(ASSETS_DIR, "temp_video_no_audio.mp4")
COMBINED_AUDIO = os.path.join(ASSETS_DIR, "combined_voiceover.mp3")

FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()

# Font configurations
FONT_BOLD_PATH = "C:/Windows/Fonts/segoeuib.ttf"
FONT_REG_PATH = "C:/Windows/Fonts/segoeui.ttf"

WIDTH = 1920
HEIGHT = 1080
FPS = 24

SCENES_CONFIG = [
    {
        "id": "scene1_intro",
        "title_badge": "TỔNG QUAN HỆ THỐNG — ODOO 19.0 COMMUNITY",
        "title": "HƯỚNG DẪN QUẢN TRỊ SẢN PHẨM ĐA WEBSITE",
        "subtitle": "Hệ thống 2 Cửa hàng: Manh Dao Dao Anime Goods (Web 1) & Lookbook Thời trang (Web 2)",
        "image_path": os.path.join(ASSETS_DIR, "screen_shop.png"),
        "voice_text": "Chào mừng bạn đến với video hướng dẫn quản trị sản phẩm trên hệ thống Odoo 19 Community. Trong video này, chúng tôi sẽ hướng dẫn chi tiết cách thêm mới sản phẩm từ ảnh chụp thực tế, chỉnh sửa nhanh hàng loạt và cách lưu trữ hoặc xóa sản phẩm an toàn nhất.",
        "duration_min": 14.0,
    },
    {
        "id": "scene2_add_product",
        "title_badge": "BƯỚC 1: THÊM MỚI SẢN PHẨM TỪ ẢNH CHỤP THỰC TẾ",
        "title": "NHẬP SẢN PHẨM TỪ ẢNH DEAL TODOROKI SHOTO",
        "subtitle": "Điền tên, gắn ảnh thực tế, cài giá gốc gạch ngang và chọn Web 1 Quà tặng",
        "image_path": os.path.join(ASSETS_DIR, "screen_admin_product_form.png"),
        "insert_image": r"F:\BACKUP_LINUX\web_ban_hang\addons\wbh_core\static\src\img\fb_manhdaodao\deal_todoroki_goods_lot.png",
        "voice_text": "Bước một: Thêm mới sản phẩm. Từ menu 2 Cửa Hàng, bạn chọn Sản phẩm Web 1 Quà Tặng và bấm nút Mới. Điền tên sản phẩm, tải ảnh đại diện thật của lô hàng lên góc phải. Tại nhóm Thông tin Đăng bán, chọn Web 1, nhập giá bán 15 nghìn đồng và giá gốc 30 nghìn đồng để hệ thống tự động tính giảm giá 50 phần trăm. Gắn các nhãn lọc như Todoroki Shoto, Mới Về, Hàng Hot để ngoài website tự động hiển thị.",
        "duration_min": 24.0,
    },
    {
        "id": "scene3_variants",
        "title_badge": "CẤU HÌNH BIẾN THỂ & DEAL CHIA LẺ THEO ẢNH",
        "title": "THUỘC TÍNH & BIẾN THỂ (GIÁ TỰ ĐỘNG CẬP NHẬT)",
        "subtitle": "Tách riêng từng món: Card 15k, Badge 20k-40k, Standee 80k, Mochi 130k",
        "image_path": os.path.join(ASSETS_DIR, "screen_storefront_product_detail.png"),
        "voice_text": "Đối với lô hàng có nhiều phân loại hoặc giá lẻ từng món như ảnh thật, bạn chuyển sang tab Thuộc tính và Biến thể. Tạo thuộc tính Mẫu Goods Lựa Chọn và thêm các giá trị như Huy hiệu 20 nghìn, Standee 80 nghìn, Mochi bông 130 nghìn kèm giá cộng thêm tương ứng. Ngoài website, khi khách bấm chọn bất kỳ món nào, giá bán sẽ tự động nhảy chuẩn xác ngay lập tức.",
        "duration_min": 20.0,
    },
    {
        "id": "scene4_quick_edit",
        "title_badge": "BƯỚC 2: CHỈNH SỬA NHANH HÀNG LOẠT (BẢNG DẠNG EXCEL)",
        "title": "TÍNH NĂNG ĐỘC QUYỀN: SỬA NHANH GIÁ & NHÃN",
        "subtitle": "Sửa giá bán, giá gốc, nhãn tag và bật tắt đăng bán trực tiếp trên từng ô",
        "image_path": os.path.join(ASSETS_DIR, "screen_admin_quick_edit.png"),
        "voice_text": "Bước hai: Chỉnh sửa sản phẩm. Bên cạnh việc mở từng form để sửa, hệ thống trang bị tính năng độc quyền: Sửa nhanh Giá và Nhãn dạng bảng Excel. Bạn có thể bấm thẳng vào các ô để đổi giá bán, cập nhật giá khuyến mãi, thêm bớt nhãn tag hoặc gạt tắt bật trạng thái đăng bán cho hàng chục sản phẩm chỉ trong chưa đầy một phút.",
        "duration_min": 19.0,
    },
    {
        "id": "scene5_archive_delete",
        "title_badge": "BƯỚC 3: ẨN, LƯU TRỮ (ARCHIVE) HOẶC XÓA SẢN PHẨM AN TOÀN",
        "title": "PHÂN BIỆT: ẨN TẠM THỜI vs LƯU TRỮ vs XÓA",
        "subtitle": "Khuyên dùng tính năng Lưu trữ (Archive) để bảo toàn lịch sử đơn hàng",
        "image_path": os.path.join(ASSETS_DIR, "screen_admin_archive_delete.png"),
        "voice_text": "Bước ba: Xóa hoặc lưu trữ sản phẩm. Nếu hết hàng tạm thời, bạn chỉ cần gạt tắt công tắc Đã đăng bán. Khi sản phẩm ngừng kinh doanh hẳn, hãy bấm menu Tác vụ và chọn Lưu trữ. Thao tác này giúp ẩn sản phẩm khỏi website nhưng vẫn giữ nguyên vẹn lịch sử đơn hàng và chứng từ kế toán trong quá khứ. Tuyệt đối không xóa hẳn sản phẩm nếu đã từng có khách đặt mua.",
        "duration_min": 21.0,
    },
    {
        "id": "scene6_conclusion",
        "title_badge": "KẾT QUẢ THỰC TẾ & VẬN HÀNH BÁN HÀNG",
        "title": "SẢN PHẨM SẴN SÀNG CHỐT ĐƠN TRÊN WEB 1",
        "subtitle": "Bộ lọc động 100%, 4 quy định bán hàng, phí gói 5k & VietQR Napas 247",
        "image_path": os.path.join(ASSETS_DIR, "screen_shop.png"),
        "voice_text": "Như vậy, sản phẩm Deal Todoroki Shoto từ ảnh thật đã được đăng bán thành công, xuất hiện nổi bật tại trang cửa hàng với đầy đủ biến thể, bộ lọc và quy định bán hàng. Cảm ơn bạn đã theo dõi video hướng dẫn. Chúc shop kinh doanh phát tài và chốt đơn thuận lợi!",
        "duration_min": 16.0,
    },
]

def get_audio_duration(file_path):
    cmd = [FFMPEG_EXE, "-i", file_path]
    res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    for line in res.stderr.split("\n"):
        if "Duration" in line:
            parts = line.split("Duration:")[1].split(",")[0].strip().split(":")
            hours = float(parts[0])
            minutes = float(parts[1])
            seconds = float(parts[2])
            return hours * 3600 + minutes * 60 + seconds
    return 10.0

async def generate_voiceovers():
    print("=== ĐANG SINH VOICEOVER TIẾNG VIỆT QUA EDGE-TTS ===")
    for idx, scene in enumerate(SCENES_CONFIG):
        audio_file = os.path.join(ASSETS_DIR, f"audio_{scene['id']}.mp3")
        scene["audio_path"] = audio_file

        if not os.path.exists(audio_file) or os.path.getsize(audio_file) < 1000:
            print(f"[{idx+1}/{len(SCENES_CONFIG)}] Đang sinh audio: {scene['id']}...")
            voices_to_try = ["vi-VN-NamMinhNeural", "vi-VN-HoaiMyNeural"]
            saved = False
            for v in voices_to_try:
                try:
                    communicate = edge_tts.Communicate(scene["voice_text"], v, rate="+5%")
                    await communicate.save(audio_file)
                    saved = True
                    print(f"   -> Đã tạo audio thành công bằng giọng: {v}")
                    break
                except Exception as e:
                    print(f"   -> Giọng {v} lỗi: {e}. Thử giọng kế...")
                    await asyncio.sleep(1)
            if not saved:
                raise RuntimeError(f"Không thể tạo audio cho {scene['id']}")
        else:
            print(f"[{idx+1}/{len(SCENES_CONFIG)}] Đã có sẵn file audio: {scene['id']}")

        dur = get_audio_duration(audio_file)
        scene["duration"] = max(dur + 1.2, scene["duration_min"])
        print(f"  -> Audio: {dur:.2f}s, Tổng thời lượng Scene: {scene['duration']:.2f}s")

def build_scene_static_canvas(scene):
    """Xây dựng sẵn 100% canvas đồ họa tĩnh cho Scene, chỉ cần vẽ text phụ đề và progress bar theo từng frame."""
    img = Image.new("RGB", (WIDTH, HEIGHT), color=(9, 13, 22))
    draw = ImageDraw.Draw(img)

    # 1. Gradient nền
    for y in range(HEIGHT):
        ratio = y / HEIGHT
        r = int(9 * (1 - ratio) + 4 * ratio)
        g = int(13 * (1 - ratio) + 18 * ratio)
        b = int(22 * (1 - ratio) + 38 * ratio)
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b))

    # 2. Header bar
    draw.rectangle([(0, 0), (WIDTH, 90)], fill=(15, 23, 42))
    draw.line([(0, 90), (WIDTH, 90)], fill=(0, 119, 205), width=3)

    try:
        font_logo = ImageFont.truetype(FONT_BOLD_PATH, 28)
        font_sub = ImageFont.truetype(FONT_REG_PATH, 18)
        font_badge = ImageFont.truetype(FONT_BOLD_PATH, 20)
        font_title = ImageFont.truetype(FONT_BOLD_PATH, 32)
        font_desc = ImageFont.truetype(FONT_REG_PATH, 20)
    except:
        font_logo = font_sub = font_badge = font_title = font_desc = ImageFont.load_default()

    draw.text((40, 22), "MANH DAO DAO", font=font_logo, fill=(255, 255, 255))
    draw.text((40, 56), "BOKU NO HERO ACADEMIA ANIME GOODS", font=font_sub, fill=(148, 163, 184))

    # Right badge
    draw.rounded_rectangle([(WIDTH - 320, 24), (WIDTH - 40, 68)], radius=8, fill=(0, 119, 205))
    draw.text((WIDTH - 305, 33), "ODOO 19.0 COMMUNITY", font=font_logo, fill=(255, 255, 255))

    # 3. Badge & Tiêu đề Scene
    badge_w = len(scene["title_badge"]) * 13 + 30
    draw.rounded_rectangle([(40, 110), (40 + badge_w, 146)], radius=6, fill=(0, 206, 44))
    draw.text((55, 116), scene["title_badge"], font=font_badge, fill=(15, 23, 42))

    draw.text((40, 160), scene["title"], font=font_title, fill=(255, 255, 255))
    draw.text((40, 205), scene["subtitle"], font=font_desc, fill=(148, 163, 184))

    # 4. Main Screenshot Showcase
    content_x = 40
    content_y = 250
    content_w = WIDTH - 80   # 1840
    content_h = HEIGHT - 370  # 710

    # Khung viền
    draw.rounded_rectangle(
        [(content_x - 4, content_y - 4), (content_x + content_w + 4, content_y + content_h + 4)],
        radius=14,
        fill=(30, 41, 59),
        outline=(0, 119, 205),
        width=2
    )

    raw_img_path = scene.get("image_path")
    if raw_img_path and os.path.exists(raw_img_path):
        screen = Image.open(raw_img_path).convert("RGB")
        sw, sh = screen.size
        # Crop gọn gàng
        target_aspect = content_w / content_h
        current_aspect = sw / sh

        if current_aspect > target_aspect:
            new_w = int(sh * target_aspect)
            crop_x = (sw - new_w) // 2
            cropped = screen.crop((crop_x, 0, crop_x + new_w, sh))
        else:
            new_h = int(sw / target_aspect)
            crop_y = 0  # Ưu tiên đỉnh
            cropped = screen.crop((0, crop_y, sw, crop_y + new_h))

        resized = cropped.resize((content_w, content_h), Image.Resampling.LANCZOS)
        img.paste(resized, (content_x, content_y))

    # In-picture highlight (Ảnh khách gửi cho Scene 2)
    if scene.get("insert_image") and os.path.exists(scene["insert_image"]):
        insert_img = Image.open(scene["insert_image"]).convert("RGBA")
        iw, ih = insert_img.size
        target_h = 420
        target_w = int(iw * target_h / ih)
        insert_resized = insert_img.resize((target_w, target_h), Image.Resampling.LANCZOS)

        ins_x = content_x + content_w - target_w - 30
        ins_y = content_y + 40
        draw.rounded_rectangle([(ins_x - 8, ins_y - 8), (ins_x + target_w + 8, ins_y + target_h + 8)], radius=12, fill=(15, 23, 42), outline=(0, 206, 44), width=3)
        img.paste(insert_resized, (ins_x, ins_y), insert_resized if insert_resized.mode == 'RGBA' else None)

        draw.rounded_rectangle([(ins_x + 10, ins_y + 10), (ins_x + 220, ins_y + 46)], radius=6, fill=(239, 68, 68))
        draw.text((ins_x + 20, ins_y + 16), "ẢNH CHỤP THỰC TẾ", font=font_badge, fill=(255, 255, 255))

    # 5. Khung nền phụ đề tĩnh
    sub_box_y = HEIGHT - 105
    sub_box_h = 80
    draw.rounded_rectangle([(content_x, sub_box_y), (content_x + content_w, sub_box_y + sub_box_h)], radius=10, fill=(15, 23, 42))
    draw.rounded_rectangle([(content_x, sub_box_y), (content_x + content_w, sub_box_y + sub_box_h)], radius=10, outline=(51, 65, 85), width=1)

    return img

def render_video():
    total_frames = sum(int(s["duration"] * FPS) for s in SCENES_CONFIG)
    total_seconds = sum(s["duration"] for s in SCENES_CONFIG)
    print(f"\n=== BẮT ĐẦU RENDER VIDEO: {total_seconds:.1f}s ({total_frames} frames @ {FPS}fps) ===")

    log_path = os.path.join(ASSETS_DIR, "ffmpeg_video.log")
    log_file = open(log_path, "w", encoding="utf-8")

    ffmpeg_cmd = [
        FFMPEG_EXE,
        "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "20",
        "-pix_fmt", "yuv420p",
        TEMP_VIDEO_NO_AUDIO
    ]

    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=log_file)

    try:
        font_sub = ImageFont.truetype(FONT_BOLD_PATH, 24)
    except:
        font_sub = ImageFont.load_default()

    content_x = 40
    content_w = WIDTH - 80
    sub_box_y = HEIGHT - 105
    sub_box_h = 80

    frame_counter = 0

    for scene_idx, scene in enumerate(SCENES_CONFIG):
        scene_frames = int(scene["duration"] * FPS)
        print(f"-> Đang kết xuất Cảnh {scene_idx + 1}/{len(SCENES_CONFIG)}: {scene['title_badge']} ({scene_frames} frames)...")

        # Xây dựng canvas nền tĩnh 1 lần duy nhất cho cảnh
        static_canvas = build_scene_static_canvas(scene)

        text_words = scene["voice_text"].split(" ")
        total_words = len(text_words)

        for f in range(scene_frames):
            progress = min(max(f / scene_frames, 0.0), 1.0)
            frame = static_canvas.copy()
            draw = ImageDraw.Draw(frame)

            # Vẽ thanh tiến độ
            prog_w = int(content_w * progress)
            if prog_w > 4:
                draw.rounded_rectangle([(content_x, sub_box_y + sub_box_h - 4), (content_x + prog_w, sub_box_y + sub_box_h)], radius=2, fill=(0, 119, 205))

            # Tính toán phụ đề hiển thị
            current_idx = min(int(progress * total_words), total_words - 1)
            start_w = max(0, current_idx - 6)
            end_w = min(total_words, start_w + 14)
            active_text = " ".join(text_words[start_w:end_w])

            draw.text((content_x + 25, sub_box_y + 24), "🎙️", font=font_sub, fill=(255, 255, 255))
            draw.text((content_x + 75, sub_box_y + 24), active_text, font=font_sub, fill=(241, 245, 249))

            frame_bytes = frame.tobytes()
            proc.stdin.write(frame_bytes)
            frame_counter += 1

            if frame_counter % 240 == 0:
                print(f"   + Đã kết xuất {frame_counter}/{total_frames} frames ({(frame_counter/total_frames*100):.1f}%)...")

    proc.stdin.close()
    proc.wait()
    log_file.close()
    print("-> Đã kết xuất tệp video hình ảnh thành công!")

def concatenate_audio_and_mux():
    print("\n=== GHÉP AUDIO VÀ MUXING VIDEO HOÀN CHỈNH ===")
    concat_list_file = os.path.join(ASSETS_DIR, "audio_concat.txt")

    with open(concat_list_file, "w", encoding="utf-8") as f:
        for scene in SCENES_CONFIG:
            f.write(f"file '{os.path.basename(scene['audio_path'])}'\n")
            dur = get_audio_duration(scene["audio_path"])
            pad = scene["duration"] - dur
            if pad > 0.05:
                silence_file = os.path.join(ASSETS_DIR, f"silence_{scene['id']}.mp3")
                cmd_sil = [
                    FFMPEG_EXE, "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                    "-t", f"{pad:.3f}", "-c:a", "libmp3lame", "-b:a", "192k", silence_file
                ]
                subprocess.run(cmd_sil, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                f.write(f"file '{os.path.basename(silence_file)}'\n")

    # 1. Ghép nối danh sách file audio
    cmd_cat = [
        FFMPEG_EXE, "-y", "-f", "concat", "-safe", "0",
        "-i", concat_list_file,
        "-c:a", "libmp3lame", "-b:a", "192k",
        COMBINED_AUDIO
    ]
    subprocess.run(cmd_cat, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    print("-> Đã ghép toàn bộ voiceover thành công!")

    # 2. Mux video và audio
    cmd_mux = [
        FFMPEG_EXE, "-y",
        "-i", TEMP_VIDEO_NO_AUDIO,
        "-i", COMBINED_AUDIO,
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        OUTPUT_VIDEO
    ]
    subprocess.run(cmd_mux, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

    print(f"\n=======================================================")
    print(f"🎉 VIDEO ĐÃ XUẤT THÀNH CÔNG TẠI:")
    print(f"{OUTPUT_VIDEO}")
    file_size_mb = os.path.getsize(OUTPUT_VIDEO) / (1024 * 1024)
    print(f"Kích thước tệp: {file_size_mb:.2f} MB")
    print(f"=======================================================")

async def main():
    await generate_voiceovers()
    render_video()
    concatenate_audio_and_mux()

if __name__ == "__main__":
    asyncio.run(main())

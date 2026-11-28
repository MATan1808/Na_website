#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""1-Click Local Mock Bank Payment Simulator for Windows & Linux.

Script mô phỏng ngân hàng Vietcombank chuyển tiền thành công trên máy local.
Tự động tìm đơn hàng VietQR đang chờ thanh toán gần nhất (hoặc theo mã đơn Sếp truyền vào).

Cách dùng:
    python scripts/mock_bank_payment.py
    python scripts/mock_bank_payment.py S00002
"""
import os
import subprocess
import sys

CONTAINER_NAME = os.environ.get("ODOO_CONTAINER", "web-ban-hang-app")
DB_NAME = os.environ.get("ODOO_DB", "web_ban_hang_dev")

def main():
    target_ref = sys.argv[1] if len(sys.argv) > 1 else ""
    cmd = [
        "docker", "exec", "-i",
        "-e", f"ODOO_DB={DB_NAME}",
        CONTAINER_NAME,
        "python3", "/mnt/extra-addons/wbh_core/scripts/mock_bank_transfer.py",
    ]
    if target_ref:
        cmd.append(target_ref)

    try:
        result = subprocess.run(cmd, check=True)
        sys.exit(result.returncode)
    except subprocess.CalledProcessError as e:
        sys.exit(e.returncode)
    except FileNotFoundError:
        print("[LỖI] Không tìm thấy lệnh docker. Vui lòng đảm bảo Docker Desktop đang chạy.")
        sys.exit(1)

if __name__ == "__main__":
    main()

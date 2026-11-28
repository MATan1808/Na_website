# 1-Click Local Mock Bank Payment Simulator for PowerShell
param (
    [string]$OrderRef = ""
)

$ContainerName = if ($env:ODOO_CONTAINER) { $env:ODOO_CONTAINER } else { "web-ban-hang-app" }
$DbName = if ($env:ODOO_DB) { $env:ODOO_DB } else { "web_ban_hang_dev" }

Write-Host ">>> Đang kết nối tới Ngân hàng giả lập trong container $ContainerName ($DbName)..." -ForegroundColor Cyan

if ($OrderRef) {
    docker exec -i -e "ODOO_DB=$DbName" $ContainerName python3 /mnt/extra-addons/wbh_core/scripts/mock_bank_transfer.py $OrderRef
} else {
    docker exec -i -e "ODOO_DB=$DbName" $ContainerName python3 /mnt/extra-addons/wbh_core/scripts/mock_bank_transfer.py
}

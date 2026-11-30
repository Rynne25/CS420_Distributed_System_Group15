# ==============================================================================
# SCRIPT MÔ PHỎNG XUNG ĐỘT PHÂN TÁN (DISTRIBUTED MERGE CONFLICT SIMULATION)
# Môn học: Hệ phân tán (CS420G) - Nhóm 15
# Mục đích: Tự động tạo 2 nhánh phân kỳ từ 2 node worker (node-a & node-b)
#          cùng sửa đổi đồng thời logic 'add' trong app/calculator.py
#          nhằm minh họa Concurrency Control / Vector Clock / 3-Way Merge.
# ==============================================================================

# Xác định thư mục gốc của repository bất kể chạy từ thư mục nào
$repoRoot = if (Test-Path "$PSScriptRoot\..\.git") { 
    (Resolve-Path "$PSScriptRoot\..").Path 
} elseif (Test-Path "$PSScriptRoot\.git") { 
    $PSScriptRoot 
} else { 
    (Get-Location).Path 
}
Set-Location $repoRoot

Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "   KỊCH BẢN THỰC NGHIỆM: XUNG ĐỘT TRẠNG THÁI TRONG GIT   " -ForegroundColor Yellow
Write-Host "   (CONCURRENCY CONTROL & 3-WAY MERGE RESOLUTION DEMO)    " -ForegroundColor Yellow
Write-Host "==========================================================" -ForegroundColor Cyan

# Dọn dẹp trạng thái merge cũ nếu đang dở dang
if (Test-Path ".git/MERGE_HEAD") {
    Write-Host "[!] Phát hiện phiên merge chưa hoàn tất. Tiến hành hủy bỏ (abort)..." -ForegroundColor Yellow
    git merge --abort
}

# 1. Kiểm tra khởi tạo Git repository
if (-not (Test-Path ".git")) {
    Write-Host "`n[1/6] Khởi tạo Git repository cục bộ..." -ForegroundColor Green
    git init
    git config user.name "Team15-Coordinator"
    git config user.email "team15@dtu.edu.vn"
    git add .
    git commit -m "feat: Initial commit - CS420 Distributed Architecture"
}

# Đảm bảo nhánh hiện tại là main
git checkout main -q 2>$null
if ($LASTEXITCODE -ne 0) {
    git branch -M main
}

# Dọn dẹp nhánh node-a và node-b cũ nếu có
git branch -D node-a 2>$null | Out-Null
git branch -D node-b 2>$null | Out-Null

$fileCalc = "app/calculator.py"
if (-not (Test-Path $fileCalc)) {
    Write-Error "Không tìm thấy file: $fileCalc"
    exit 1
}

# 2. Đồng bộ trạng thái cơ sở trên nhánh main
Write-Host "`n[1/6] Đồng bộ trạng thái cơ sở trên nhánh 'main'..." -ForegroundColor Green
git checkout HEAD -- $fileCalc 2>$null

# 3. Mô phỏng Node A tạo nhánh node-a
Write-Host "`n[2/6] Distributed Node A tạo nhánh 'node-a'..." -ForegroundColor Green
git checkout -b node-a main

# Giả lập Node A cập nhật logic phép cộng
(Get-Content $fileCalc) -replace 'return .*a \+ b.*', 'return float(a + b)  # [Node A] Lamport Clock V1: return formatted float' | Set-Content $fileCalc
git add $fileCalc
git commit -m "feat(node-a): Worker A formats addition result as float"
Write-Host "-> Node A đã commit thay đổi thành công." -ForegroundColor Gray

# 4. Mô phỏng Node B tạo nhánh node-b từ main
Write-Host "`n[3/6] Distributed Node B tạo nhánh 'node-b' từ main..." -ForegroundColor Green
git checkout main
git checkout -b node-b main

# Giả lập Node B cập nhật cùng vị trí code với logic khác
(Get-Content $fileCalc) -replace 'return .*a \+ b.*', 'return round(a + b, 4)  # [Node B] Lamport Clock V2: return rounded float (4 decimals)' | Set-Content $fileCalc
git add $fileCalc
git commit -m "feat(node-b): Worker B updates addition to round 4 decimals"
Write-Host "-> Node B đã commit thay đổi thành công." -ForegroundColor Gray

# 5. Hợp nhất nhánh node-a vào main trước
Write-Host "`n[4/6] Tiến hành hợp nhất nhánh của Node A vào main..." -ForegroundColor Green
git checkout main
git merge node-a --no-edit
Write-Host "-> Hợp nhất node-a vào main: THÀNH CÔNG (Fast-forward / 3-Way Merge cơ sở)" -ForegroundColor Cyan

# 6. Hợp nhất nhánh node-b vào main -> Kích hoạt Merge Conflict
Write-Host "`n[5/6] Tiến hành hợp nhất nhánh của Node B vào main (Kỳ vọng Xung đột Phân tán)..." -ForegroundColor Yellow
git merge node-b

Write-Host "`n[6/6] KẾT QUẢ ĐIỀU PHỐI & GIẢI QUYẾT TRANH CHẤP (CONCURRENCY CONTROL):" -ForegroundColor Magenta
Write-Host ">>> Git phát hiện xung đột ghi đồng thời (Concurrent Write Conflict / Vector Clock Divergence)!" -ForegroundColor Red
Write-Host "File tranh chấp: $fileCalc" -ForegroundColor Yellow
Write-Host "`nHãy mở file '$fileCalc' để quan sát các ký hiệu hòa giải 3-Way Merge:" -ForegroundColor White
Write-Host "  <<<<<<< HEAD (Bản ghi đã hợp nhất từ Node A trên main)" -ForegroundColor Cyan
Write-Host "  =======" -ForegroundColor Gray
Write-Host "  >>>>>>> node-b (Bản ghi cập nhật đồng thời từ Node B)" -ForegroundColor Cyan

Write-Host "`n[HƯỚNG DẪN KIỂM CHỨNG & THAO TÁC]:" -ForegroundColor Green
Write-Host "1. Kiểm tra trạng thái tranh chấp: git status"
Write-Host "2. Quan sát diff phân tán:        git diff"
Write-Host "3. Khôi phục sau thử nghiệm:       git merge --abort"

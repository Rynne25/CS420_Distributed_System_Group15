# CS420G - Hệ Phân Tán (Nhóm 15)
> **Đề tài:** Nghiên cứu Kiến trúc Phân tán của GitHub/GitLab & Điều phối CI/CD với GitHub Actions

---

## 👥 Thành viên nhóm
| STT | Họ và tên | Mã sinh viên | Vai trò |
|---|---|---|---|
| 1 | Lê Văn Hoài Rin | | Trưởng nhóm |
| 2 | Nguyễn Trung Hiếu | | Thành viên |
| 3 | Trương Anh Tuấn | | Thành viên |

---

## 📂 Cấu trúc dự án
```text
.
├── .github/
│   └── workflows/
│       └── ci-cd.yml             # Pipeline CI/CD đa môi trường (Lint, Matrix Test, Build, Deploy)
├── app/
│   ├── calculator.py             # Bộ tính toán phân tán (chunk processing, số nguyên tố, số học)
│   └── server.py                 # REST API Node phục vụ tính toán phân tán
├── docs/                         # Tài liệu đồ án, báo cáo docx, slide pptx, kịch bản thuyết trình, IMG
├── scripts/
│   └── simulate_conflict.ps1     # Script mô phỏng xung đột đồng thời (Concurrency / 3-Way Merge)
├── tests/
│   ├── test_calculator.py       # Bộ kiểm thử đơn vị tự động (Unittest / Pytest)
│   └── test_server.py           # Bộ kiểm thử REST API Endpoint
├── Dockerfile                    # Containerization cho Node tính toán
├── requirements.txt              # Danh sách thư viện phụ thuộc
└── README.md
```

---

## 🚀 Hướng dẫn khởi chạy ứng dụng

### 1. Khởi chạy trực tiếp (Native Python)
Yêu cầu Python 3.10 trở lên.

```bash
# Cài đặt dependencies (tùy chọn cho lint & test)
pip install -r requirements.txt

# Khởi chạy Distributed Node Server
python app/server.py
```
Mặc định server lắng nghe tại cổng `8080`.

### 2. Khởi chạy bằng Docker
```bash
# Build Docker image
docker build -t cs420-distributed-node .

# Chạy container
docker run -d -p 8080:8080 --name node-1 cs420-distributed-node
```

### 3. Danh sách REST API Endpoints
- **Healthcheck:** `GET http://localhost:8080/health`
- **Node Metadata:** `GET http://localhost:8080/api/info`
- **Tính toán số học:** `GET http://localhost:8080/api/calculate?op=add&a=10&b=20` (hỗ trợ `add`, `sub`, `mul`, `div`, `pow`)
- **Tính toán phân tán theo khối (Chunk Processing):** `GET http://localhost:8080/api/chunk?start=1&end=100&task=prime_count`

---

## 🧪 Hướng dẫn thực thi kiểm thử (Automated Tests)

Chạy bộ kiểm thử đơn vị bằng thư viện chuẩn `unittest`:
```bash
python -m unittest discover tests
```

Hoặc sử dụng `pytest`:
```bash
pytest -v tests/
```

Kiểm tra định dạng và chuẩn mã nguồn:
```bash
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
```

---

## 🔄 Mô phỏng xung đột đồng thời (Concurrency Control Demo)
Chạy script mô phỏng xung đột ghi đồng thời trên 2 branch độc lập để kiểm tra cơ chế giải quyết xung đột 3-Way Merge của Git:
```powershell
.\scripts\simulate_conflict.ps1
```

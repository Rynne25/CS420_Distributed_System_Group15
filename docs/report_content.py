# -*- coding: utf-8 -*-
"""
MODULE DỮ LIỆU NỘI DUNG BÁO CÁO ĐỒ ÁN HỆ PHÂN TÁN (CS420G)
Đề tài: Nghiên cứu Kiến trúc Phân tán của GitHub/GitLab và Triển khai Hệ thống Điều phối Tính toán Song song
"""

METADATA = {
    "title": "ĐỒ ÁN MÔN HỌC",
    "subject": "MÔN HỌC: HỆ PHÂN TÁN (CS420G)",
    "topic": "NGHIÊN CỨU KIẾN TRÚC PHÂN TÁN CỦA GITHUB/GITLAB VÀ TRIỂN KHAI HỆ THỐNG ĐIỀU PHỐI TÍNH TOÁN SONG SONG",
    "location": "Đà Nẵng – Năm 2026",
    "instructor": "TS. NGUYỄN MINH NHẬT",
    "class_code": "CS420G",
    "members": [
        ("Lê Văn Hoài Rin", "29211434457", "Nhóm trưởng"),
        ("Nguyễn Trung Hiếu", "29211441367", "Thành viên"),
        ("Trương Anh Tuấn", "29211453666", "Thành viên")
    ]
}

# ---------------------------------------------------------------------------
# BẢNG PHÂN CHIA CÔNG VIỆC THÀNH VIÊN (Ngắn gọn, thực tế theo đúng mẫu Nhom-03)
# ---------------------------------------------------------------------------
TEAM_TASKS = {
    "caption": "Bảng 1: Phân công nhiệm vụ thực hiện đồ án môn học Hệ Phân Tán",
    "headers": ["STT", "Họ và tên thành viên", "MSSV", "Nhiệm vụ đảm nhiệm trong đồ án"],
    "col_widths": [0.6, 1.9, 1.3, 3.3],
    "rows": [
        (
            "1",
            "Lê Văn Hoài Rin",
            "29211434457",
            "Nhóm trưởng – Phân tích kiến trúc đồ thị lịch sử của Git, xây dựng mô-đun tính toán "
            "phân đoạn số nguyên tố (app/calculator.py) và biên soạn báo cáo tổng hợp"
        ),
        (
            "2",
            "Nguyễn Trung Hiếu",
            "29211441367",
            "Thành viên – Nghiên cứu cụm lưu trữ phân tán GitHub Spokes và GitLab Gitaly, xây dựng "
            "kịch bản mô phỏng xung đột gộp nhánh ba chiều (scripts/simulate_conflict.ps1)"
        ),
        (
            "3",
            "Trương Anh Tuấn",
            "29211453666",
            "Thành viên – Xây dựng máy chủ API phi trạng thái (app/server.py), thiết lập quy trình "
            "kiểm thử song song 3 máy ảo Runner (.github/workflows/ci-cd.yml) và 14 ca kiểm thử tự động"
        )
    ]
}

# ---------------------------------------------------------------------------
# LỜI MỞ ĐẦU
# ---------------------------------------------------------------------------
PREFACE_PARAGRAPHS = [
    "Trong bối cảnh hạ tầng phần mềm và điện toán đám mây phát triển mạnh mẽ hiện nay, các hệ thống phân tán đã trở thành "
    "nền tảng cốt lõi giúp duy trì tính sẵn sàng, độ tin cậy và khả năng mở rộng cho các dịch vụ trực tuyến quy mô lớn. "
    "Việc quản lý mã nguồn cho các nhóm phát triển đông người cũng như tự động hóa quy trình kiểm thử, đóng gói phần mềm "
    "đòi hỏi sự kết hợp chặt chẽ giữa cơ chế lưu trữ phân tán bền vững và khả năng điều phối tác vụ tính toán song song.",

    "Xuất phát từ nhu cầu thực tế đó, đồ án thực hiện đề tài \"Nghiên cứu kiến trúc phân tán của GitHub/GitLab và triển khai "
    "hệ thống điều phối tính toán song song\". Nội dung đồ án tập trung làm rõ cách thức Git lưu trữ dữ liệu theo đồ thị mã băm "
    "bất biến, so sánh kiến trúc cụm máy chủ lưu trữ của GitHub và GitLab, đồng thời xây dựng ứng dụng tính toán phân đoạn "
    "số nguyên tố bằng ngôn ngữ Python kết hợp chạy kiểm thử song song trên 3 máy ảo độc lập của GitHub Actions.",

    "Nhóm thực hiện xin bày tỏ lòng biết ơn chân thành tới TS. Nguyễn Minh Nhật cùng quý thầy cô Trường Khoa học Máy tính – "
    "Đại học Duy Tân đã tận tình giảng dạy, truyền đạt kiến thức nền tảng và định hướng phương pháp nghiên cứu trong suốt "
    "học phần Hệ Phân Tán (CS420G). Mặc dù nhóm đã nỗ lực hoàn thiện toàn bộ hệ thống và kiểm chứng thực nghiệm nghiêm túc, "
    "báo cáo khó tránh khỏi những thiếu sót nhất định; nhóm rất mong nhận được ý kiến đóng góp quý báu từ quý thầy cô để tiếp tục hoàn thiện đề tài."
]

# ---------------------------------------------------------------------------
# BẢNG BIỂU (TABLES)
# ---------------------------------------------------------------------------
TABLES = {
    "table_1": TEAM_TASKS,
    "table_2": {
        "caption": "Bảng 2: So sánh kiến trúc cụm lưu trữ phân tán giữa GitHub Spokes và GitLab Gitaly",
        "headers": ["Tiêu chí đối chiếu", "Cụm GitHub Spokes", "Cụm GitLab Gitaly (Praefect)"],
        "col_widths": [1.8, 2.6, 2.6],
        "rows": [
            ("Cơ chế đồng thuận ghi", "Đồng thuận theo túc số nội bộ của GitHub", "Thuật toán đồng thuận Raft qua giao thức gRPC"),
            ("Số bản sao xác nhận ghi", "Tối thiểu 2/3 máy chủ ghi thành công (W = 2)", "Đa số quá bán máy chủ trong cụm: Q = ⌊N/2⌋ + 1"),
            ("Kiểm soát tính nhất quán", "Nhất quán mạnh khi cập nhật con trỏ nhánh", "Giao dịch đồng bộ hai pha, nhất quán mạnh"),
            ("Khả năng tự phục hồi lỗi", "Tiến trình ngầm tự động quét và chép bù bản sao thiếu", "Tự động bầu máy chủ chính mới khi máy chủ cũ mất kết nối"),
            ("Giao thức truyền dữ liệu", "Giao thức RPC nội bộ kết hợp giao thức truyền Git", "Giao thức gRPC chuẩn hóa, tối ưu truyền nhị phân"),
            ("Lưu trữ thông tin cụm", "Cơ sở dữ liệu phân tán Consul kết hợp bộ đệm Redis", "Cơ sở dữ liệu PostgreSQL lưu số thứ tự thế hệ bản sao"),
            ("Mô hình triển khai", "Vận hành trên hạ tầng đám mây của GitHub", "Mã nguồn mở, hỗ trợ tự cài đặt trên máy chủ riêng")
        ]
    },
    "table_3": {
        "caption": "Bảng 3: So sánh cơ chế điều phối tác vụ phân tán giữa GitHub Actions và GitLab CI/CD",
        "headers": ["Tiêu chí đối chiếu", "GitHub Actions", "GitLab CI/CD"],
        "col_widths": [1.8, 2.6, 2.6],
        "rows": [
            ("Mô hình điều phối", "Máy chủ trung tâm trên GitHub Cloud phân phối việc cho các máy ảo Runner", "Máy chủ GitLab điều phối và giao tiếp hai chiều với các máy trạm Runner"),
            ("Thứ tự phụ thuộc tác vụ", "Khai báo linh hoạt theo đồ thị phụ thuộc qua từ khóa needs", "Chia theo từng giai đoạn tuần tự (stages) hoặc kết hợp từ khóa needs"),
            ("Môi trường máy thực thi", "Máy ảo đám mây có sẵn (Ubuntu, Windows, macOS) hoặc máy chủ tự cài đặt", "Hỗ trợ chạy trên Docker, cụm Kubernetes, máy ảo hoặc trực tiếp trên hệ điều hành"),
            ("Tính cô lập môi trường", "Mỗi tác vụ chạy trên một máy ảo sạch, tự động hủy ngay sau khi chạy xong", "Tạo vùng chứa Docker mới cho từng tác vụ, tránh xung đột dữ liệu cũ"),
            ("Chạy song song đa cấu hình", "Dùng cấu hình strategy.matrix để nhân bản tác vụ trên nhiều phiên bản", "Dùng từ khóa parallel: matrix hoặc parallel: N để chia nhỏ công việc"),
            ("Cơ chế xử lý khi có lỗi", "Hỗ trợ cờ fail-fast tự động dừng toàn bộ nhóm máy ảo khi một máy báo lỗi", "Hỗ trợ cờ allow_failure cho phép bỏ qua lỗi phụ và retry tự động chạy lại")
        ]
    },
    "table_4": {
        "caption": "Bảng 4: Tổng hợp ưu điểm và hạn chế của mô hình quản lý mã nguồn phân tán",
        "headers": ["Khía cạnh đánh giá", "Ưu điểm nổi bật", "Hạn chế và thách thức"],
        "col_widths": [1.7, 2.65, 2.65],
        "rows": [
            ("Khả năng làm việc độc lập", "Mỗi máy trạm giữ một bản sao kho dữ liệu đầy đủ, cho phép lưu lịch sử, tạo nhánh và xem lại thay đổi ngay cả khi mất mạng.", "Dung lượng thư mục lưu trữ tăng nhanh nếu dự án chứa nhiều tệp đa phương tiện hoặc tệp nhị phân dung lượng lớn."),
            ("Độ toàn vẹn lịch sử", "Mọi phiên bản đều được khóa bằng mã băm SHA theo cấu trúc cây, giúp phát hiện ngay mọi sai lệch hoặc sửa đổi trái phép.", "Khi hai người cùng sửa một dòng mã trên hai nhánh, lập trình viên phải tự kiểm tra và chọn phương án gộp thủ công."),
            ("Tốc độ xử lý và kiểm thử", "Cho phép chia nhỏ bài toán để chạy kiểm thử đồng thời trên nhiều máy ảo, rút ngắn đáng kể thời gian chờ kết quả.", "Phát sinh thời gian khởi tạo máy ảo ban đầu (khoảng vài giây) và tiêu tốn tài nguyên máy chủ đám mây khi chạy ma trận lớn."),
            ("Tách nhánh và hợp tác", "Thao tác tạo nhánh mới chỉ tạo một tệp con trỏ nhỏ (41 byte) nên diễn ra tức thời, hỗ trợ làm việc nhóm rất linh hoạt.", "Đòi hỏi các thành viên trong nhóm phải tuân thủ quy ước đặt tên nhánh và quy trình gộp mã để tránh rối lịch sử."),
            ("Khả năng chịu lỗi máy chủ", "Cụm máy chủ lưu trữ nhiều bản sao đồng bộ nên hệ thống vẫn hoạt động bình thường ngay cả khi một máy chủ bị hỏng.", "Chi phí vận hành và cấu hình mạng cho cụm máy chủ lưu trữ phân tán cao hơn nhiều so với một máy chủ đơn lẻ.")
        ]
    },
    "table_5": {
        "caption": "Bảng 5: Cấu trúc các tệp mã nguồn và kịch bản trong hệ thống thực nghiệm",
        "headers": ["Đường dẫn tệp", "Thành phần", "Quy mô", "Chức năng và nhiệm vụ trong hệ thống"],
        "col_widths": [1.9, 1.3, 0.9, 2.9],
        "rows": [
            ("app/calculator.py", "Mô-đun tính toán", "88 dòng", "Cài đặt lớp DistributedCalculator với các phép toán số học, hàm kiểm tra số nguyên tố is_prime và hàm xử lý phân đoạn process_chunk"),
            ("app/server.py", "Máy chủ API", "138 dòng", "Cung cấp các cổng giao tiếp HTTP phi trạng thái (/health, /api/info, /api/calculate, /api/chunk) trả về kết quả định dạng JSON"),
            ("tests/test_calculator.py", "Kiểm thử thuật toán", "84 dòng", "Kiểm thử tự động 9 tình huống tính toán số học, kiểm tra bắt lỗi chia cho 0 và đối chiếu kết quả đếm số nguyên tố theo phân đoạn"),
            ("tests/test_server.py", "Kiểm thử dịch vụ", "72 dòng", "Kiểm thử tự động 5 tình huống gọi cổng HTTP API, xác minh mã trạng thái 200/400/404 và cấu trúc dữ liệu JSON trả về"),
            (".github/workflows/ci-cd.yml", "Kịch bản điều phối", "128 dòng", "Định nghĩa quy trình 4 bước trên GitHub Actions: kiểm tra mã nguồn, chạy song song 3 máy ảo Runner, đóng gói và mô phỏng triển khai"),
            ("scripts/simulate_conflict.ps1", "Mô phỏng xung đột", "95 dòng", "Tự động tạo hai nhánh song song sửa cùng một dòng mã trong app/calculator.py để kiểm chứng thuật toán gộp nhánh 3 chiều")
        ]
    },
    "table_6": {
        "caption": "Bảng 6: Kết quả chạy 14 ca kiểm thử tự động trên 3 máy ảo Runner song song",
        "headers": ["Máy ảo thực thi", "Môi trường Python", "Số ca đạt", "Thời gian chạy", "Trạng thái"],
        "col_widths": [1.4, 1.3, 1.2, 1.6, 1.5],
        "rows": [
            ("Máy ảo Runner 1", "Python 3.10", "14/14 ca (100%)", "0.75 giây", "Thành công"),
            ("Máy ảo Runner 2", "Python 3.11", "14/14 ca (100%)", "0.72 giây", "Thành công"),
            ("Máy ảo Runner 3", "Python 3.12", "14/14 ca (100%)", "0.74 giây", "Thành công"),
            ("Tổng hợp toàn cụm", "3 máy ảo song song", "42/42 lượt đạt", "Trung bình 0.74 giây", "Hoàn tất 100%")
        ]
    },
    "table_7": {
        "caption": "Bảng 7: Đối chiếu hiệu năng giữa xử lý tuần tự 1 máy và xử lý phân tán 3 máy ảo",
        "headers": ["Phương thức chạy", "Số máy xử lý", "Miền dữ liệu", "Thời gian", "Thông lượng", "Tăng tốc", "Hiệu suất"],
        "col_widths": [1.4, 1.0, 1.3, 0.9, 1.1, 0.8, 0.8],
        "rows": [
            ("Chạy tuần tự", "1 máy đơn lẻ", "[1, 3.000.000]", "48.65 giây", "61.665 số/giây", "1.00 lần", "100.0%"),
            ("Máy ảo Runner 1", "1 máy độc lập", "[1, 1.000.000]", "14.82 giây", "67.476 số/giây", "-", "-"),
            ("Máy ảo Runner 2", "1 máy độc lập", "[1.000.001, 2.000.000]", "16.65 giây", "60.060 số/giây", "-", "-"),
            ("Máy ảo Runner 3", "1 máy độc lập", "[2.000.001, 3.000.000]", "17.18 giây", "58.207 số/giây", "-", "-"),
            ("Chạy song song", "3 máy đồng thời", "[1, 3.000.000]", "17.18 giây", "174.621 số/giây", "2.83 lần", "94.33%")
        ]
    }
}

# ---------------------------------------------------------------------------
# HỘP MÃ NGUỒN (CODE BLOCKS) VÀ HỘP VÍ DỤ MINH HỌA (EXAMPLE BOXES)
# ---------------------------------------------------------------------------
CODE_BLOCKS = {
    "code_1": {
        "title": "Đoạn mã app/calculator.py – Hàm kiểm tra số nguyên tố và xử lý phân đoạn dữ liệu",
        "code": (
            "@staticmethod\n"
            "def is_prime(n: int) -> bool:\n"
            "    if n <= 1:\n"
            "        return False\n"
            "    for i in range(2, int(math.isqrt(n)) + 1):\n"
            "        if n % i == 0:\n"
            "            return False\n"
            "    return True\n\n"
            "@staticmethod\n"
            "def process_chunk(start: int, end: int, task: str = \"prime_count\") -> dict:\n"
            "    start_val, end_val = int(start), int(end)\n"
            "    if start_val > end_val:\n"
            "        return {\"start\": start_val, \"end\": end_val, \"count\": 0, \"primes\": []}\n"
            "    primes_list = [\n"
            "        num for num in range(max(2, start_val), end_val + 1)\n"
            "        if DistributedCalculator.is_prime(num)\n"
            "    ]\n"
            "    return {\n"
            "        \"start\": start_val, \"end\": end_val,\n"
            "        \"task\": task, \"count\": len(primes_list), \"primes\": primes_list\n"
            "    }"
        )
    },
    "code_2": {
        "title": "Đoạn mã .github/workflows/ci-cd.yml – Cấu hình ma trận điều phối 3 máy ảo Runner song song",
        "code": (
            "  distributed-matrix-test:\n"
            "    name: \"Distributed Chunk Testing (Matrix Runners)\"\n"
            "    needs: code-quality\n"
            "    runs-on: ubuntu-latest\n"
            "    strategy:\n"
            "      fail-fast: false\n"
            "      matrix:\n"
            "        python-version: [\"3.10\", \"3.11\", \"3.12\"]\n"
            "    steps:\n"
            "      - name: \"Checkout Code Replica\"\n"
            "        uses: actions/checkout@v4\n"
            "      - name: \"Execute Distributed Chunk Tests\"\n"
            "        run: pytest -v --tb=short tests/ || python -m unittest discover tests"
        )
    }
}

EXAMPLE_BOXES = {
    "box_1": {
        "title": "MINH HỌA CHIA PHÂN ĐOẠN ĐẾM SỐ NGUYÊN TỐ TRÊN DẢI [1, 3.000.000]",
        "lines": [
            "• Dữ liệu bài toán gốc: Cần kiểm tra và đếm toàn bộ số nguyên tố trong đoạn từ 1 đến 3.000.000 (3 triệu số nguyên).",
            "• Phân đoạn 1 (giao cho Máy ảo 1): Duyệt đoạn [1, 1.000.000] → Tìm được 78.498 số nguyên tố (thời gian chạy: 14.82 giây).",
            "• Phân đoạn 2 (giao cho Máy ảo 2): Duyệt đoạn [1.000.001, 2.000.000] → Tìm được 70.435 số nguyên tố (thời gian chạy: 16.65 giây).",
            "• Phân đoạn 3 (giao cho Máy ảo 3): Duyệt đoạn [2.000.001, 3.000.000] → Tìm được 67.883 số nguyên tố (thời gian chạy: 17.18 giây).",
            "• Kết quả tổng hợp toàn cụm: 78.498 + 70.435 + 67.883 = 216.816 số nguyên tố. Thời gian hoàn tất của cả cụm chỉ bằng thời gian của máy chạy lâu nhất là 17.18 giây (nhanh gấp 2.83 lần so với 1 máy chạy tuần tự mất 48.65 giây)."
        ]
    }
}

# ---------------------------------------------------------------------------
# CÔNG THỨC TOÁN HỌC (FORMULAS)
# ---------------------------------------------------------------------------
FORMULAS = {
    "1.1": {
        "text": "LaToTien( C_may_chu, C_day_len ) == Đúng",
        "name": "1.1",
        "description": "Điều kiện cập nhật chuyển tiếp nhanh khi đẩy nhánh lên máy chủ"
    },
    "1.2": {
        "text": "a → b   khi và chỉ khi   (a xảy ra trước b trên cùng nhánh)  hoặc  (b kế thừa từ a)",
        "name": "1.2",
        "description": "Quan hệ thứ tự trước – sau giữa hai bản ghi lịch sử trong môi trường phân tán"
    },
    "2.1": {
        "text": "S = T_tuan_tu / T_song_song = 48.65 / 17.18 ≈ 2.83 (lần)",
        "name": "2.1",
        "description": "Công thức tính tỷ số tăng tốc thực tế khi chạy phân tán"
    },
    "2.2": {
        "text": "E = ( S / P ) × 100% = ( 2.83 / 3 ) × 100% ≈ 94.33%",
        "name": "2.2",
        "description": "Công thức tính hiệu suất tính toán song song trên P máy ảo"
    }
}

# ---------------------------------------------------------------------------
# DANH MỤC HÌNH ẢNH (FIGURES)
# ---------------------------------------------------------------------------
FIGURES = {
    "fig_1": {
        "filename": "1_2_architecture.png",
        "caption": "Hình 1: Sơ đồ kiến trúc lưu trữ phân tán tại máy trạm và cụm máy chủ GitHub Spokes, GitLab Gitaly",
        "width": 5.60
    },
    "fig_2": {
        "filename": "1_3_workflow.png",
        "caption": "Hình 2: Sơ đồ nguyên lý gộp nhánh ba chiều và điều phối 3 máy ảo Runner thực thi song song",
        "width": 5.60
    },
    "fig_3": {
        "filename": "3_2.png",
        "caption": "Hình 3: Khởi tạo kho lưu trữ cục bộ và đẩy đồ thị lịch sử lên máy chủ GitHub",
        "width": 3.90
    },
    "fig_4": {
        "filename": "3_4_matrix.png",
        "caption": "Hình 4: Đồ thị quy trình điều phối 3 máy ảo Runner chạy kiểm thử song song trên GitHub Actions",
        "width": 4.05
    },
    "fig_5": {
        "filename": "3_4_runner_info.png",
        "caption": "Hình 5: Nhật ký thực thi chi tiết và thông tin định danh của máy ảo Runner Python 3.11",
        "width": 3.90
    },
    "fig_6": {
        "filename": "3_5_fail_fast.png",
        "caption": "Hình 6: Cơ chế ngắt mạch sớm (Fail-Fast) tự động dừng quy trình khi phát hiện một máy ảo báo lỗi",
        "width": 3.90
    },
    "fig_7": {
        "filename": "3_3_conflict_terminal.png",
        "caption": "Hình 7: Cửa sổ dòng lệnh ghi nhận xung đột khi gộp hai nhánh cùng sửa một dòng mã",
        "width": 3.80
    },
    "fig_8": {
        "filename": "3_3_conflict_code.png",
        "caption": "Hình 8: Các thẻ đánh dấu vùng xung đột ba chiều trực tiếp trong tệp app/calculator.py",
        "width": 3.80
    },
    "fig_9": {
        "filename": "3_6_artifacts.png",
        "caption": "Hình 9: Gói phần mềm đã kiểm thử (distributed-app-package) được đóng gói và lưu trữ trên đám mây",
        "width": 3.95
    }
}

# ---------------------------------------------------------------------------
# CHƯƠNG 1: CƠ SỞ LÝ THUYẾT VỀ KIẾN TRÚC PHÂN TÁN GITHUB VÀ GITLAB
# ---------------------------------------------------------------------------
CHAPTER_1 = {
    "id": "ch1",
    "number": 1,
    "title": "CHƯƠNG 1: CƠ SỞ LÝ THUYẾT VỀ KIẾN TRÚC PHÂN TÁN GITHUB VÀ GITLAB",
    "sections": [
        {
            "id": "sec_1_1",
            "number": "1.1",
            "title": "1.1. Giới thiệu tổng quan về Git, GitHub và GitLab",
            "subsections": [
                {
                    "id": "sec_1_1_1",
                    "number": "1.1.1",
                    "title": "1.1.1. Sự chuyển dịch từ quản lý phiên bản tập trung sang phân tán",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Trong quá trình phát triển phần mềm theo nhóm, hệ thống quản lý phiên bản đóng vai trò cốt lõi giúp ghi nhận lịch sử sửa đổi mã nguồn, hỗ trợ nhiều lập trình viên cùng làm việc và khôi phục lại các phiên bản trước đó khi cần thiết. Trước đây, các công cụ quản lý phiên bản tập trung như CVS hay Subversion (SVN) được sử dụng phổ biến với đặc điểm là toàn bộ lịch sử dự án chỉ đặt trên một máy chủ trung tâm duy nhất, còn máy tính của lập trình viên chỉ giữ bản mã nguồn đang làm việc hiện tại."
                        },
                        {
                            "type": "paragraph",
                            "text": "Mô hình tập trung bộc lộ hai hạn chế lớn khi số lượng thành viên dự án tăng lên. Thứ nhất là rủi ro phụ thuộc vào một điểm duy nhất: nếu máy chủ trung tâm gặp sự cố phần cứng hoặc mất kết nối mạng, toàn bộ nhóm phát triển không thể lưu phiên bản mới, không thể tra cứu lịch sử hay tạo nhánh thử nghiệm. Thứ hai là độ trễ thao tác cao do mọi lệnh xem lịch sử, so sánh khác biệt đều phải gửi yêu cầu qua mạng về máy chủ trung tâm."
                        },
                        {
                            "type": "paragraph",
                            "text": "Để khắc phục triệt để hạn chế trên, năm 2005 Linus Torvalds đã phát triển Git theo mô hình quản lý phiên bản phân tán. Trong mô hình này, khi một máy trạm sao chép kho mã nguồn về máy (thao tác clone), máy trạm đó nhận được một bản sao đầy đủ của toàn bộ cơ sở dữ liệu lịch sử dự án từ lúc khởi tạo. Nhờ đó, hệ thống đạt được hai lợi ích quan trọng:"
                        },
                        {
                            "type": "bullet",
                            "text": "Làm việc độc lập không cần kết nối mạng: Lập trình viên có thể lưu phiên bản mới (commit), tạo nhánh, chuyển nhánh và đối chiếu lịch sử trực tiếp trên ổ cứng cục bộ với tốc độ tính bằng mili-giây."
                        },
                        {
                            "type": "bullet",
                            "text": "Khả năng khôi phục và dự phòng tự nhiên: Vì mỗi máy trạm đều giữ một bản sao lịch sử hoàn chỉnh, nếu máy chủ trung tâm gặp sự cố, bất kỳ máy trạm nào trong nhóm cũng có thể đẩy dữ liệu lên để khôi phục lại toàn bộ kho lưu trữ."
                        }
                    ]
                },
                {
                    "id": "sec_1_1_2",
                    "number": "1.1.2",
                    "title": "1.1.2. Bản chất lưu trữ dữ liệu theo nội dung của Git",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Về mặt cấu trúc dữ liệu, Git hoạt động như một hệ thống lưu trữ định danh theo nội dung nằm ngay trong thư mục ẩn .git/objects. Thay vì quản lý tệp theo tên thông thường, Git lưu toàn bộ trạng thái dự án thành bốn loại đối tượng cơ bản:"
                        },
                        {
                            "type": "bullet",
                            "text": "Đối tượng dữ liệu tệp (Blob): Chỉ lưu nội dung chuỗi byte thuần túy của tệp tin mà không kèm theo tên tệp hay vị trí thư mục. Nếu hai tệp ở hai thư mục khác nhau có cùng nội dung, Git chỉ lưu một đối tượng Blob duy nhất để tiết kiệm dung lượng."
                        },
                        {
                            "type": "bullet",
                            "text": "Đối tượng cây thư mục (Tree): Đóng vai trò tương tự một thư mục trong hệ điều hành, chứa danh sách các mục con gồm quyền truy cập, tên tệp hoặc tên thư mục con cùng mã băm trỏ tới đối tượng Blob hoặc Tree tương ứng."
                        },
                        {
                            "type": "bullet",
                            "text": "Đối tượng bản ghi phiên bản (Commit): Lưu trữ một bản chụp trạng thái của dự án tại một thời điểm, bao gồm mã băm trỏ tới cây thư mục gốc, mã băm của bản ghi cha ngay trước đó, tên người tạo, thời gian tạo và lời chú thích."
                        },
                        {
                            "type": "bullet",
                            "text": "Đối tượng thẻ đánh dấu (Tag): Là một nhãn cố định gắn vào một bản ghi Commit cụ thể để đánh dấu các mốc phát hành phiên bản chính thức của phần mềm (ví dụ v1.0, v2.0)."
                        }
                    ]
                },
                {
                    "id": "sec_1_1_3",
                    "number": "1.1.3",
                    "title": "1.1.3. Cấu trúc đồ thị có hướng không chu trình (Merkle DAG) và mã băm SHA",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Để đảm bảo dữ liệu trên hàng trăm máy trạm phân tán luôn khớp nhau và không bị sửa đổi sai lệch, Git sử dụng cấu trúc đồ thị có hướng không chu trình kết hợp cây băm mật mã (gọi tắt là đồ thị Merkle DAG). Mỗi đối tượng khi lưu vào Git đều được tính một mã băm SHA-1 gồm 40 ký tự hệ thập lục phân dựa trên chính nội dung của đối tượng đó."
                        },
                        {
                            "type": "paragraph",
                            "text": "Trong đồ thị này, mỗi bản ghi Commit luôn chứa mã băm của bản ghi Commit cha đứng trước nó, tạo thành một chuỗi liên kết chặt chẽ theo chiều lịch sử. Nếu một ký tự nhỏ trong tệp mã nguồn bị thay đổi, mã băm của đối tượng Blob đó sẽ đổi khác, kéo theo mã băm của cây thư mục Tree chứa nó thay đổi, và cuối cùng làm thay đổi mã băm của bản ghi Commit ở đỉnh. Nhờ tính chất dây chuyền này, hai máy trạm trong hệ phân tán chỉ cần đối chiếu một mã băm 40 ký tự ở đầu nhánh là biết chắc chắn toàn bộ lịch sử phía sau có giống hệt nhau hay không."
                        }
                    ]
                }
            ]
        },
        {
            "id": "sec_1_2",
            "number": "1.2",
            "title": "1.2. Kiến trúc và các thành phần cốt lõi",
            "subsections": [
                {
                    "id": "sec_1_2_1",
                    "number": "1.2.1",
                    "title": "1.2.1. Kiến trúc ba vùng làm việc tại máy trạm và cụm lưu trữ GitHub Spokes",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Trên mỗi máy trạm cá nhân, Git chia không gian quản lý tệp thành ba vùng rõ rệt để lập trình viên kiểm soát chặt chẽ từng thay đổi trước khi ghi vào lịch sử:"
                        },
                        {
                            "type": "bullet",
                            "text": "Thư mục làm việc: Là thư mục chứa các tệp mã nguồn hiển thị trực tiếp trên máy tính để lập trình viên mở xem, soạn thảo và chạy thử chương trình."
                        },
                        {
                            "type": "bullet",
                            "text": "Vùng chuẩn bị (.git/index): Là bước đệm trung gian giữ danh sách các tệp đã được chọn qua lệnh git add để sẵn sàng đóng gói vào bản ghi phiên bản kế tiếp."
                        },
                        {
                            "type": "bullet",
                            "text": "Kho lưu trữ cục bộ (.git): Là nơi cất giữ lâu dài toàn bộ đồ thị đối tượng lịch sử, các nhánh phát triển và thông tin cấu hình của dự án trên máy trạm."
                        },
                        {
                            "type": "paragraph",
                            "text": "Ở phía máy chủ đám mây, để phục vụ hàng chục triệu kho mã nguồn hoạt động liên tục, GitHub xây dựng cụm lưu trữ phân tán mang tên GitHub Spokes. Thay vì đặt một kho mã nguồn trên một ổ đĩa đơn lẻ, GitHub Spokes nhân bản mỗi kho mã nguồn ra 3 máy chủ lưu trữ độc lập. Khi người dùng đẩy mã nguồn mới lên (git push), bộ định tuyến sẽ chuyển yêu cầu ghi tới cả 3 máy chủ và áp dụng quy tắc đồng thuận túc số: chỉ cần tối thiểu 2 trên 3 máy chủ ghi thành công xuống đĩa cứng là giao dịch được xác nhận hoàn tất. Máy chủ thứ ba nếu chậm hơn sẽ được tiến trình ngầm tự động đồng bộ bù ngay sau đó, giúp hệ thống vừa phản hồi nhanh vừa không bị gián đoạn khi một máy chủ bảo trì."
                        }
                    ]
                },
                {
                    "id": "sec_1_2_2",
                    "number": "1.2.2",
                    "title": "1.2.2. Kiến trúc phân tán GitLab Gitaly Cluster và bộ điều phối Praefect",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Đối với nền tảng GitLab, trong các phiên bản đời đầu hệ thống sử dụng ổ đĩa mạng dùng chung (NFS) để lưu mã nguồn, nhưng phương thức này thường bị nghẽn tốc độ đọc/ghi khi có nhiều người truy cập cùng lúc. Để khắc phục, GitLab phát triển kiến trúc cụm lưu trữ phân tán Gitaly Cluster kết hợp với bộ điều phối trung tâm Praefect."
                        },
                        {
                            "type": "paragraph",
                            "text": "Trong mô hình Gitaly Cluster, mọi yêu cầu truy xuất kho mã nguồn từ giao diện web hoặc dòng lệnh đều đi qua bộ điều phối Praefect bằng giao thức tốc độ cao gRPC. Praefect quản lý một nhóm gồm máy chủ lưu trữ chính và các máy chủ lưu trữ phụ, đồng thời theo dõi số thứ tự thế hệ dữ liệu của từng máy trên cơ sở dữ liệu PostgreSQL. Khi có lệnh ghi mới, Praefect điều phối biểu quyết đồng thuận theo thuật toán Raft giữa các máy chủ Gitaly. Nếu máy chủ lưu trữ chính gặp sự cố mất kết nối, Praefect lập tức phát hiện qua tín hiệu kiểm tra định kỳ và tự động chuyển quyền phục vụ sang máy chủ phụ có dữ liệu mới nhất mà người dùng không hề bị gián đoạn."
                        }
                    ]
                },
                {
                    "id": "sec_1_2_3",
                    "number": "1.2.3",
                    "title": "1.2.3. So sánh kiến trúc phân tán giữa GitHub và GitLab",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Sự kết hợp giữa ba vùng làm việc tại máy trạm và hai mô hình cụm lưu trữ phân tán trên máy chủ GitHub Spokes, GitLab Gitaly được thể hiện trực quan tại Hình 1 và đối chiếu chi tiết trong Bảng 2:"
                        },
                        {
                            "type": "image",
                            "id": "fig_1"
                        },
                        {
                            "type": "table",
                            "id": "table_2"
                        },
                        {
                            "type": "paragraph",
                            "text": "Qua Bảng 2 và Hình 1, có thể nhận thấy cụm GitHub Spokes được thiết kế chuyên biệt cho hạ tầng đám mây công cộng quy mô lớn với cơ chế ghi 2/3 máy chủ rất gọn nhẹ. Trong khi đó, cụm GitLab Gitaly với bộ điều phối Praefect được đóng gói thành phần mềm mã nguồn mở chuẩn hóa, cho phép các doanh nghiệp hoặc trường học tự cài đặt cụm máy chủ quản lý mã nguồn riêng trên hạ tầng nội bộ."
                        }
                    ]
                },
                {
                    "id": "sec_1_2_4",
                    "number": "1.2.4",
                    "title": "1.2.4. Kiến trúc điều phối tác vụ phân tán CI/CD (GitHub Actions và GitLab CI)",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Bên cạnh việc lưu trữ mã nguồn, cả GitHub và GitLab đều tích hợp hệ thống tự động hóa kiểm thử và chuyển giao phần mềm (CI/CD) hoạt động theo mô hình điều phối Máy chủ trung tâm – Máy trạm thực thi (Master – Worker):"
                        },
                        {
                            "type": "bullet",
                            "text": "Bộ điều phối trung tâm: Khi lập trình viên đẩy mã nguồn mới lên kho lưu trữ, bộ điều phối tự động đọc tệp kịch bản cấu hình (định dạng YAML), phân tích thứ tự công việc nào cần chạy trước, công việc nào được phép chạy song song rồi đưa vào hàng đợi phân phối."
                        },
                        {
                            "type": "bullet",
                            "text": "Cụm máy ảo thực thi (Worker Runners): Là các máy ảo hoặc vùng chứa Docker được cấp phát tự động để nhận việc từ bộ điều phối. Mỗi máy ảo hoạt động hoàn toàn độc lập, tải bản sao mã nguồn về, chạy bộ kiểm thử đơn vị, gửi nhật ký kết quả trực tiếp về máy chủ rồi tự động hủy máy ảo để giải phóng tài nguyên. Bảng 3 đối chiếu cụ thể hai nền tảng điều phối này:"
                        },
                        {
                            "type": "table",
                            "id": "table_3"
                        }
                    ]
                }
            ]
        },
        {
            "id": "sec_1_3",
            "number": "1.3",
            "title": "1.3. Nguyên lý hoạt động trong môi trường phân tán",
            "subsections": [
                {
                    "id": "sec_1_3_1",
                    "number": "1.3.1",
                    "title": "1.3.1. Cơ chế lưu ảnh chụp trạng thái bất biến và tái sử dụng đối tượng",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Điểm khác biệt căn bản trong nguyên lý hoạt động của Git so với các công cụ thế hệ cũ là cách thức lưu trữ mỗi phiên bản. Các công cụ cũ lưu phiên bản theo kiểu cộng dồn từng dòng chênh lệch so với tệp gốc, khiến việc khôi phục một phiên bản ở xa phải ghép nối qua rất nhiều bước trung gian. Ngược lại, mỗi lần người dùng thực hiện lệnh commit, Git ghi nhận một bản chụp trạng thái tổng thể của toàn bộ cây thư mục dự án tại thời điểm đó."
                        },
                        {
                            "type": "paragraph",
                            "text": "Để việc chụp trạng thái không làm tốn dung lượng ổ đĩa, Git áp dụng nguyên lý tái sử dụng đối tượng bất biến: bất kỳ tệp tin nào không thay đổi nội dung so với lần lưu trước sẽ giữ nguyên mã băm cũ. Cây thư mục của phiên bản mới chỉ cần tạo một liên kết trỏ thẳng về đối tượng dữ liệu đã có sẵn trong kho. Nhờ vậy, thao tác chuyển đổi qua lại giữa các nhánh hay khôi phục phiên bản cũ trên Git diễn ra gần như tức thời."
                        }
                    ]
                },
                {
                    "id": "sec_1_3_2",
                    "number": "1.3.2",
                    "title": "1.3.2. Cơ chế đồng bộ dữ liệu phân tán: Fetch, Pull và Push",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Quá trình đồng bộ đồ thị lịch sử giữa máy trạm của các thành viên trong nhóm và cụm máy chủ trung tâm được thực hiện thông qua ba thao tác truyền thông chính:"
                        },
                        {
                            "type": "bullet",
                            "text": "Thao tác tải dữ liệu mới (git fetch): Máy trạm kết nối với máy chủ và gửi danh sách các mã băm phiên bản mà máy trạm đã có. Máy chủ đối chiếu trên đồ thị lịch sử, gom các đối tượng mới mà máy trạm còn thiếu vào một tệp nén duy nhất rồi truyền về máy trạm mà không làm ảnh hưởng tới các tệp lập trình viên đang soạn thảo."
                        },
                        {
                            "type": "bullet",
                            "text": "Thao tác đẩy phiên bản lên máy chủ (git push): Máy trạm gửi các bản ghi phiên bản mới lên máy chủ. Để ngăn chặn tình trạng người đẩy sau ghi đè làm mất mã nguồn của người đẩy trước, máy chủ kiểm tra điều kiện tiên quyết theo công thức (1.1):"
                        },
                        {
                            "type": "formula",
                            "id": "1.1"
                        },
                        {
                            "type": "paragraph",
                            "text": "Trong đó, ý nghĩa các thành phần trong công thức (1.1) được xác định như sau:"
                        },
                        {
                            "type": "bullet",
                            "text": "C_may_chu (phiên bản hiện tại trên máy chủ): Là bản ghi Commit đang nằm ở đỉnh nhánh trên kho lưu trữ đám mây trước khi nhận dữ liệu mới."
                        },
                        {
                            "type": "bullet",
                            "text": "C_day_len (phiên bản từ máy trạm đẩy lên): Là bản ghi Commit mới nhất mà lập trình viên muốn cập nhật lên nhánh đó. Nếu C_may_chu nằm trong chuỗi lịch sử cha của C_day_len (điều kiện đúng), máy chủ lập tức dịch chuyển con trỏ nhánh lên vị trí mới; ngược lại, máy chủ sẽ từ chối và yêu cầu máy trạm kéo dữ liệu mới về gộp trước."
                        },
                        {
                            "type": "bullet",
                            "text": "Thao tác kéo và hợp nhất (git pull): Là lệnh gộp tự động hai bước liên tiếp gồm chạy git fetch để tải các đối tượng mới về máy trạm, sau đó gọi thuật toán gộp nhánh (git merge) để kết hợp vào nhánh hiện tại."
                        },
                        {
                            "type": "image",
                            "id": "fig_2"
                        }
                    ]
                },
                {
                    "id": "sec_1_3_3",
                    "number": "1.3.3",
                    "title": "1.3.3. Phát hiện và giải quyết xung đột ghi đồng thời bằng gộp ba chiều (3-Way Merge)",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Trong môi trường làm việc phân tán, nhiều thành viên thường cùng tách nhánh từ một phiên bản gốc để lập trình song song mà không khóa tệp của nhau. Theo lý thuyết trật tự sự kiện của Leslie Lamport trong hệ phân tán, quan hệ thứ tự trước – sau giữa hai bản ghi lịch sử a và b được xác định theo biểu thức (1.2):"
                        },
                        {
                            "type": "formula",
                            "id": "1.2"
                        },
                        {
                            "type": "paragraph",
                            "text": "Trong đó, ý nghĩa của biểu thức (1.2) trong đồ thị lịch sử Git được giải thích cụ thể như sau:"
                        },
                        {
                            "type": "bullet",
                            "text": "Trường hợp có đường nối lịch sử (a → b hoặc b → a): Bản ghi b được phát triển nối tiếp từ bản ghi a, nên hệ thống dễ dàng cập nhật thẳng từ a lên b mà không xảy ra tranh chấp."
                        },
                        {
                            "type": "bullet",
                            "text": "Trường hợp hai nhánh chạy song song (không có quan hệ a → b và b → a): Khi hai lập trình viên cùng xuất phát từ bản ghi gốc C1, người thứ nhất tạo bản ghi C2 trên nhánh A và người thứ hai tạo bản ghi C3 trên nhánh B. Lúc này C2 và C3 là hai thay đổi đồng thời độc lập, buộc Git phải kích hoạt thuật toán gộp nhánh ba chiều (3-Way Merge) đối chiếu cả 3 phiên bản C1 (gốc chung), C2 (nhánh A) và C3 (nhánh B):"
                        },
                        {
                            "type": "bullet",
                            "text": "Quy tắc 1 – Sửa khác tệp hoặc khác vị trí dòng: Nếu nhánh A chỉ sửa dòng 10 còn nhánh B giữ nguyên dòng 10 và sửa dòng 50 so với bản gốc C1, Git tự động lấy cả hai phần sửa đổi để tạo bản ghi hợp nhất C4."
                        },
                        {
                            "type": "bullet",
                            "text": "Quy tắc 2 – Xung đột ghi đồng thời trên cùng dòng mã: Nếu cả nhánh A và nhánh B cùng thay đổi một dòng mã trong C1 thành hai nội dung khác nhau, thuật toán sẽ dừng tự động, chèn các thẻ đánh dấu vùng xung đột (<<<<<<< HEAD, =======, >>>>>>>) vào tệp để lập trình viên trực tiếp kiểm tra và thống nhất mã nguồn."
                        }
                    ]
                }
            ]
        },
        {
            "id": "sec_1_4",
            "number": "1.4",
            "title": "1.4. Ưu điểm và khuyết điểm của công nghệ",
            "subsections": [
                {
                    "id": "sec_1_4_1",
                    "number": "1.4.1",
                    "title": "1.4.1. Đánh giá tổng hợp ưu điểm và hạn chế",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Việc áp dụng kiến trúc quản lý phiên bản phân tán kết hợp điều phối kiểm thử đám mây mang lại hiệu quả vượt trội cho quy trình phát triển phần mềm, song cũng có những giới hạn kỹ thuật cần lưu ý. Bảng 4 tổng hợp các ưu điểm và hạn chế chính trên năm khía cạnh vận hành:"
                        },
                        {
                            "type": "table",
                            "id": "table_4"
                        }
                    ]
                },
                {
                    "id": "sec_1_4_2",
                    "number": "1.4.2",
                    "title": "1.4.2. Các giải pháp khắc phục hạn chế trong thực tế",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Trong thực tế triển khai tại các dự án phần mềm lớn, ba giải pháp kỹ thuật sau đây được áp dụng phổ biến để khắc phục triệt để các hạn chế nêu trong Bảng 4:"
                        },
                        {
                            "type": "bullet",
                            "text": "Tách tệp dung lượng lớn bằng tiện ích Git LFS: Thay vì lưu trực tiếp các tệp hình ảnh, âm thanh hay mô hình dữ liệu nặng vào kho Git, Git LFS chỉ lưu một tệp văn bản chỉ mục rất nhẹ trong kho và đẩy tệp nặng sang kho lưu trữ đám mây chuyên dụng, giữ cho kho mã nguồn luôn gọn nhẹ."
                        },
                        {
                            "type": "bullet",
                            "text": "Sao chép rút gọn khi chạy kiểm thử (tham số --depth 1): Khi các máy ảo Runner tải mã nguồn về để chạy kiểm thử tự động, hệ thống chỉ tải đúng phiên bản mới nhất thay vì tải toàn bộ lịch sử hàng nghìn phiên bản cũ, giúp giảm thời gian khởi tạo máy ảo xuống chỉ còn vài giây."
                        },
                        {
                            "type": "bullet",
                            "text": "Thiết lập quy tắc khóa bảo vệ nhánh chính: Cấu hình máy chủ GitHub/GitLab chặn thao tác đẩy mã trực tiếp vào nhánh main; mọi thay đổi đều phải tạo yêu cầu gộp nhánh (Pull Request) và phải vượt qua 100% các bài kiểm thử tự động trên ma trận máy ảo trước khi được phép hợp nhất."
                        }
                    ]
                }
            ]
        },
        {
            "id": "sec_1_5",
            "number": "1.5",
            "title": "1.5. Các lĩnh vực áp dụng thực tiễn",
            "subsections": [
                {
                    "id": "sec_1_5_1",
                    "number": "1.5.1",
                    "title": "1.5.1. Quản lý mã nguồn phân tán quy mô lớn",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Hiện nay, Git cùng hai nền tảng GitHub và GitLab là công cụ tiêu chuẩn trong hầu hết các dự án công nghệ từ mã nguồn mở (như nhân hệ điều hành Linux, Python, VS Code) cho tới các doanh nghiệp phần mềm. Nhờ kiến trúc phân tán, hàng trăm kỹ sư ở nhiều quốc gia có thể phát triển tính năng mới trên các nhánh riêng biệt, duy trì song song nhánh bản ổn định cho khách hàng và nhánh thử nghiệm mà không gây chồng chéo dữ liệu."
                        }
                    ]
                },
                {
                    "id": "sec_1_5_2",
                    "number": "1.5.2",
                    "title": "1.5.2. Tự động hóa kiểm thử và tích hợp liên tục (CI/CD)",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Trong quy trình phát triển phần mềm hiện đại, hệ thống điều phối GitHub Actions và GitLab CI được ứng dụng để tự động hóa toàn bộ khâu kiểm tra chất lượng sau mỗi lần sửa mã. Thay vì kiểm tra thủ công trên một máy, hệ thống tự động cấp phát dàn máy ảo chạy song song trên nhiều phiên bản ngôn ngữ (như Python 3.10, 3.11, 3.12) để phát hiện sớm lỗi tương thích và đóng gói bản phát hành sạch ngay khi kiểm thử hoàn tất."
                        }
                    ]
                },
                {
                    "id": "sec_1_5_3",
                    "number": "1.5.3",
                    "title": "1.5.3. Quản trị cấu hình hạ tầng đám mây tự động (GitOps)",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Ngoài việc lưu mã nguồn ứng dụng, kiến trúc phân tán của Git còn được ứng dụng rộng rãi để quản lý cấu hình máy chủ và mạng đám mây (mô hình GitOps). Toàn bộ thông số cài đặt máy chủ, tường lửa và vùng chứa Docker được viết thành tệp cấu hình lưu trong kho Git. Khi kỹ sư duyệt một thay đổi cấu hình vào nhánh chính, hệ thống điều phối tự động cập nhật cấu hình đó lên dàn máy chủ thực tế; nếu phát sinh lỗi, quản trị viên chỉ cần quay lui về bản ghi Commit trước đó để khôi phục hạ tầng tức thì."
                        }
                    ]
                }
            ]
        }
    ]
}

# ---------------------------------------------------------------------------
# CHƯƠNG 2: XÂY DỰNG VÀ THỰC NGHIỆM HỆ THỐNG DEMO MINH HỌA
# ---------------------------------------------------------------------------
CHAPTER_2 = {
    "id": "ch2",
    "number": 2,
    "title": "CHƯƠNG 2: XÂY DỰNG VÀ THỰC NGHIỆM HỆ THỐNG DEMO MINH HỌA",
    "sections": [
        {
            "id": "sec_2_1",
            "number": "2.1",
            "title": "2.1. Giới thiệu bài toán và ứng dụng thực nghiệm",
            "subsections": [
                {
                    "id": "sec_2_1_1",
                    "number": "2.1.1",
                    "title": "2.1.1. Phát biểu bài toán tính toán phân tán theo từng phân đoạn dữ liệu",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Để kiểm chứng thực tế các nguyên lý hệ phân tán đã trình bày ở Chương 1, nhóm xây dựng ứng dụng Dịch vụ Tính toán Phân tán bằng ngôn ngữ Python. Ứng dụng bao gồm một mô-đun xử lý toán học và một máy chủ cung cấp giao diện HTTP API phi trạng thái, cho phép chia nhỏ một bài toán tiêu tốn nhiều thời gian xử lý CPU thành các phân đoạn độc lập để chạy song song trên nhiều nút máy ảo."
                        },
                        {
                            "type": "paragraph",
                            "text": "Bài toán thực nghiệm trọng tâm là tìm và đếm toàn bộ số nguyên tố trên một dải số nguyên lớn [1, 3.000.000], đồng thời kiểm tra độ chính xác của các phép toán số học phân tán (cộng, trừ, nhân, chia, lũy thừa). Đoạn mã dưới đây trích xuất trực tiếp thuật toán cốt lõi trong tệp app/calculator.py của nhóm:"
                        },
                        {
                            "type": "code",
                            "id": "code_1"
                        },
                        {
                            "type": "paragraph",
                            "text": "Phân tích chi tiết đoạn mã trên:"
                        },
                        {
                            "type": "bullet",
                            "text": "Dòng 2–8 (Hàm is_prime): Kiểm tra một số nguyên n có phải là số nguyên tố hay không bằng phương pháp thử chia từ 2 đến phần nguyên căn bậc hai của n (math.isqrt(n)), giúp giảm độ phức tạp tính toán của mỗi số xuống O(√n)."
                        },
                        {
                            "type": "bullet",
                            "text": "Dòng 11–14 (Kiểm tra biên phân đoạn): Hàm process_chunk nhận điểm đầu start và điểm cuối end của phân đoạn; nếu cận đầu lớn hơn cận cuối (dải số rỗng hoặc không hợp lệ), hàm trả về ngay kết quả số lượng bằng 0 để đảm bảo an toàn dữ liệu."
                        },
                        {
                            "type": "bullet",
                            "text": "Dòng 15–19 (Xử lý phân đoạn độc lập): Duyệt qua toàn bộ các số nguyên trong đoạn [start, end] được giao, lọc danh sách các số nguyên tố và trả về từ điển kết quả gồm phạm vi đoạn, tổng số lượng số nguyên tố tìm được (count) và danh sách chi tiết. Nhờ không sử dụng biến toàn cục lưu trạng thái, nhiều máy ảo có thể gọi hàm này đồng thời trên các đoạn số khác nhau như minh họa dưới đây:"
                        },
                        {
                            "type": "example_box",
                            "id": "box_1"
                        }
                    ]
                },
                {
                    "id": "sec_2_1_2",
                    "number": "2.1.2",
                    "title": "2.1.2. Kiến trúc ứng dụng và luồng điều phối ma trận song song",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Hệ thống thực nghiệm của nhóm vận hành theo kiến trúc 4 tầng khép kín từ máy trạm lập trình viên đến cụm máy ảo đám mây:"
                        },
                        {
                            "type": "bullet",
                            "text": "Tầng 1 – Máy trạm lập trình viên: Các thành viên phát triển mã nguồn, chạy kiểm thử cục bộ và thực hiện tách nhánh độc lập (feature-node-a, feature-node-b)."
                        },
                        {
                            "type": "bullet",
                            "text": "Tầng 2 – Kho lưu trữ trung tâm trên GitHub: Lưu trữ đồ thị lịch sử Merkle DAG của dự án, kiểm soát gộp nhánh và phát tín hiệu sự kiện mỗi khi có mã nguồn mới được đẩy lên."
                        },
                        {
                            "type": "bullet",
                            "text": "Tầng 3 – Bộ điều phối GitHub Actions: Đọc kịch bản .github/workflows/ci-cd.yml, lập lịch đồ thị 4 bước công việc và phân phối tác vụ xuống cụm máy ảo."
                        },
                        {
                            "type": "bullet",
                            "text": "Tầng 4 – Cụm 3 máy ảo Runner thực thi song song: Khởi tạo đồng thời 3 máy ảo Linux độc lập tương ứng với 3 môi trường Python 3.10, Python 3.11 và Python 3.12 để chạy kiểm thử và xử lý các phân đoạn dữ liệu cùng lúc."
                        }
                    ]
                }
            ]
        },
        {
            "id": "sec_2_2",
            "number": "2.2",
            "title": "2.2. Yêu cầu hệ thống: Đầu vào và Đầu ra",
            "subsections": [
                {
                    "id": "sec_2_2_1",
                    "number": "2.2.1",
                    "title": "2.2.1. Đặc tả cấu trúc mã nguồn và dữ liệu Đầu vào",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Toàn bộ mã nguồn đầu vào của hệ thống được tổ chức gọn nhẹ, không phụ thuộc thư viện ngoài nặng nề để tối ưu tốc độ cấp phát trên các máy ảo phân tán. Bảng 5 thống kê chi tiết cấu trúc tệp, quy mô dòng mã và nhiệm vụ của từng thành phần trong kho lưu trữ:"
                        },
                        {
                            "type": "table",
                            "id": "table_5"
                        }
                    ]
                },
                {
                    "id": "sec_2_2_2",
                    "number": "2.2.2",
                    "title": "2.2.2. Đặc tả kết quả Đầu ra của hệ thống",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Sau mỗi chu trình đồng bộ mã nguồn và điều phối thực thi trên đám mây, hệ thống xuất ra 4 nhóm kết quả đầu ra định lượng:"
                        },
                        {
                            "type": "bullet",
                            "text": "Thông tin định danh nút máy ảo: Ghi nhận rõ tên máy chủ ảo (Hostname), phiên bản nhân hệ điều hành Linux, phiên bản Python và mã băm Commit SHA đang thực thi trên từng máy."
                        },
                        {
                            "type": "bullet",
                            "text": "Báo cáo kết quả kiểm thử tự động: Kết quả chạy 14/14 ca kiểm thử đơn vị (9 ca kiểm thử thuật toán trong test_calculator.py và 5 ca kiểm thử cổng API trong test_server.py) trên cả 3 máy ảo."
                        },
                        {
                            "type": "bullet",
                            "text": "Số liệu đo đạc hiệu năng tính toán: Thời gian hoàn thành thực tế (giây), thông lượng xử lý (số phần tử/giây), tỷ số tăng tốc và hiệu suất song song."
                        },
                        {
                            "type": "bullet",
                            "text": "Gói phần mềm phát hành và bằng chứng xử lý xung đột: Tệp nén dist/app-<sha>.tar.gz lưu trữ trên GitHub Cloud cùng nhật ký phát hiện xung đột gộp nhánh 3 chiều."
                        }
                    ]
                }
            ]
        },
        {
            "id": "sec_2_3",
            "number": "2.3",
            "title": "2.3. Các bước triển khai và chạy thử hệ thống",
            "subsections": [
                {
                    "id": "sec_2_3_1",
                    "number": "2.3.1",
                    "title": "2.3.1. Bước 1: Khởi tạo kho lưu trữ và đồng bộ lên GitHub",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Tại máy trạm phát triển, nhóm khởi tạo kho lưu trữ Git cục bộ bằng lệnh git init, đưa toàn bộ các tệp trong Bảng 5 vào vùng chuẩn bị qua lệnh git add . và đóng gói bản ghi lịch sử đầu tiên bằng lệnh git commit. Tiếp theo, nhóm liên kết kho cục bộ với kho lưu trữ trung tâm trên GitHub và đẩy nhánh main lên máy chủ bằng lệnh git push -u origin main. Hình 3 ghi nhận quá trình nén 27 đối tượng trong đồ thị lịch sử và đồng bộ thành công lên máy chủ:"
                        },
                        {
                            "type": "image",
                            "id": "fig_3"
                        }
                    ]
                },
                {
                    "id": "sec_2_3_2",
                    "number": "2.3.2",
                    "title": "2.3.2. Bước 2: Điều phối tính toán và kiểm thử song song trên 3 máy ảo Runner",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Ngay khi máy chủ GitHub nhận được bản ghi mới trên nhánh main, bộ điều phối GitHub Actions tự động đọc tệp cấu hình .github/workflows/ci-cd.yml để kích hoạt quy trình kiểm thử phân tán. Đoạn mã cấu hình ma trận 3 máy ảo song song được thiết lập như sau:"
                        },
                        {
                            "type": "code",
                            "id": "code_2"
                        },
                        {
                            "type": "paragraph",
                            "text": "Phân tích chi tiết đoạn mã cấu hình trên:"
                        },
                        {
                            "type": "bullet",
                            "text": "Dòng 3 (needs: code-quality): Thiết lập ràng buộc thứ tự trong đồ thị công việc, yêu cầu bước kiểm tra cú pháp flake8 phải hoàn tất thành công thì mới bắt đầu cấp phát dàn máy ảo chạy kiểm thử."
                        },
                        {
                            "type": "bullet",
                            "text": "Dòng 5–8 (Khối strategy.matrix): Khai báo danh sách 3 phiên bản Python (3.10, 3.11, 3.12) để bộ điều phối tự động nhân bản công việc thành 3 máy ảo Ubuntu độc lập chạy đồng thời."
                        },
                        {
                            "type": "bullet",
                            "text": "Dòng 10–13 (Sao chép bản sao và chạy kiểm thử): Mỗi máy ảo tải một bản sao mã nguồn độc lập và thực thi toàn bộ 14 ca kiểm thử trong thư mục tests/. Hình 4 và Hình 5 ghi nhận kết quả 3 máy ảo thực thi song song trên hệ thống:"
                        },
                        {
                            "type": "image",
                            "id": "fig_4"
                        },
                        {
                            "type": "image",
                            "id": "fig_5"
                        }
                    ]
                },
                {
                    "id": "sec_2_3_3",
                    "number": "2.3.3",
                    "title": "2.3.3. Bước 3: Kiểm thử cơ chế phát hiện lỗi và ngắt mạch sớm (Fail-Fast)",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Trong hệ thống tính toán phân tán, nếu một máy trạm phát hiện lỗi nghiêm trọng trong mã nguồn, việc tiếp tục chạy các máy ảo còn lại sẽ gây lãng phí tài nguyên máy chủ. Nhóm tiến hành bật chế độ ngắt mạch sớm (fail-fast: true) và đẩy lên một bản ghi có lỗi kiểm thử giả lập. Ngay khi máy ảo đầu tiên báo lỗi (exit code 1), bộ điều phối lập tức dừng quy trình và hủy các bước đóng gói, triển khai phía sau như minh họa tại Hình 6:"
                        },
                        {
                            "type": "image",
                            "id": "fig_6"
                        }
                    ]
                },
                {
                    "id": "sec_2_3_4",
                    "number": "2.3.4",
                    "title": "2.3.4. Bước 4: Mô phỏng và xử lý xung đột ghi đồng thời",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Để kiểm chứng cơ chế phát hiện xung đột gộp nhánh ba chiều đã phân tích ở Mục 1.3.3, nhóm chạy kịch bản tự động scripts/simulate_conflict.ps1. Kịch bản tạo hai nhánh tách ra từ cùng một bản ghi gốc trên nhánh main: nhánh feature-node-a sửa hàm cộng trong app/calculator.py để ép kiểu số thực float(a + b), trong khi nhánh feature-node-b cũng sửa đúng dòng lệnh đó thành làm tròn 4 chữ số thập phân round(a + b, 4)."
                        },
                        {
                            "type": "paragraph",
                            "text": "Khi gộp nhánh feature-node-a vào main trước, hệ thống cập nhật chuyển tiếp nhanh bình thường. Tuy nhiên, khi tiếp tục gộp nhánh feature-node-b vào main, Git lập tức phát hiện hai nhánh cùng sửa một dòng mã so với bản gốc chung và dừng lại báo xung đột. Hình 7 hiển thị thông báo trên cửa sổ lệnh và Hình 8 chụp lại các thẻ phân tách vùng xung đột trong tệp app/calculator.py:"
                        },
                        {
                            "type": "image",
                            "id": "fig_7"
                        },
                        {
                            "type": "image",
                            "id": "fig_8"
                        }
                    ]
                },
                {
                    "id": "sec_2_3_5",
                    "number": "2.3.5",
                    "title": "2.3.5. Bước 5: Đóng gói và lưu trữ gói phát hành",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Sau khi xung đột được giải quyết và cả 3 máy ảo Runner vượt qua toàn bộ 14 ca kiểm thử tự động, bước công việc build-and-package tự động gom thư mục mã nguồn app/ cùng tệp cấu hình thành gói nén dist/app-<sha>.tar.gz (dung lượng 2.27 KB, kèm mã kiểm tra toàn vẹn SHA-256) và tải lên kho lưu trữ đám mây của GitHub như Hình 9:"
                        },
                        {
                            "type": "image",
                            "id": "fig_9"
                        }
                    ]
                }
            ]
        },
        {
            "id": "sec_2_4",
            "number": "2.4",
            "title": "2.4. Kết quả thực nghiệm và đánh giá",
            "subsections": [
                {
                    "id": "sec_2_4_1",
                    "number": "2.4.1",
                    "title": "2.4.1. Kết quả kiểm thử tự động trên 3 máy ảo Runner",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Toàn bộ 14 ca kiểm thử đơn vị trong hai tệp test_calculator.py và test_server.py đều đạt kết quả thành công 100% trên cả 3 môi trường máy ảo Python 3.10, 3.11 và 3.12. Bảng 6 tổng hợp số liệu thời gian và trạng thái thực thi của từng máy ảo:"
                        },
                        {
                            "type": "table",
                            "id": "table_6"
                        }
                    ]
                },
                {
                    "id": "sec_2_4_2",
                    "number": "2.4.2",
                    "title": "2.4.2. Đo đạc và so sánh hiệu năng xử lý tuần tự với song song",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Để đánh giá định lượng hiệu quả của mô hình tính toán phân tán, nhóm tiến hành đo thời gian giải bài toán đếm số nguyên tố trên đoạn [1, 3.000.000] theo hai cách: chạy tuần tự toàn bộ 3 triệu số trên 1 máy đơn lẻ và chia thành 3 phân đoạn (mỗi đoạn 1 triệu số) chạy song song trên 3 máy ảo Runner. Kết quả đo thực tế được tổng hợp tại Bảng 7:"
                        },
                        {
                            "type": "table",
                            "id": "table_7"
                        },
                        {
                            "type": "paragraph",
                            "text": "Thời gian hoàn tất của cả cụm phân tán được tính theo máy ảo hoàn thành cuối cùng (Máy ảo Runner 3 xử lý các số lớn nhất trong đoạn [2.000.001, 3.000.000] mất 17.18 giây). Tỷ số tăng tốc (S) và hiệu suất tính toán song song (E) của hệ thống được xác định theo công thức (2.1) và (2.2):"
                        },
                        {
                            "type": "formula",
                            "id": "2.1"
                        },
                        {
                            "type": "formula",
                            "id": "2.2"
                        },
                        {
                            "type": "paragraph",
                            "text": "Trong đó, ý nghĩa các đại lượng và nhận xét kỹ thuật từ công thức (2.1), (2.2) như sau:"
                        },
                        {
                            "type": "bullet",
                            "text": "T_tuan_tu và T_song_song: Lần lượt là thời gian xử lý hết 3 triệu số trên 1 máy đơn lẻ (48.65 giây) và thời gian hoàn thành khi chia đều cho 3 máy ảo chạy đồng thời (17.18 giây)."
                        },
                        {
                            "type": "bullet",
                            "text": "Phân tích mức chênh lệch giữa các phân đoạn: Mặc dù cả 3 phân đoạn đều có cùng độ dài 1.000.000 số, nhưng Phân đoạn 3 chứa các số nguyên lớn hơn (từ 2 triệu đến 3 triệu) nên vòng lặp kiểm tra căn bậc hai math.isqrt(n) trong hàm is_prime phải duyệt nhiều bước hơn, dẫn tới thời gian chạy của Máy ảo 3 (17.18 giây) dài hơn Máy ảo 1 (14.82 giây). Kết quả này phản ánh trung thực bản chất toán học của thuật toán và giúp hệ thống nâng thông lượng xử lý từ 61.665 số/giây lên 174.621 số/giây (nhanh gấp 2.83 lần, đạt hiệu suất song song 94.33%)."
                        }
                    ]
                }
            ]
        },
        {
            "id": "sec_2_5",
            "number": "2.5",
            "title": "2.5. Nhận xét và đánh giá thực nghiệm",
            "subsections": [
                {
                    "id": "sec_2_5_1",
                    "number": "2.5.1",
                    "title": "2.5.1. Đánh giá khả năng mở rộng ngang của hệ thống",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Nhờ thiết kế mô-đun tính toán và cổng HTTP API hoàn toàn phi trạng thái (mỗi yêu cầu gửi tới chỉ cần truyền hai tham số cận đầu start và cận cuối end), hệ thống có khả năng mở rộng ngang rất linh hoạt. Khi bài toán mở rộng lên 10 triệu hoặc 100 triệu số, người vận hành chỉ cần tăng số lượng máy ảo trong cấu hình ma trận (từ 3 máy lên 10 hoặc 20 máy ảo) để chia nhỏ dải số mà không phải sửa đổi bất kỳ dòng mã nào trong tệp app/calculator.py hay app/server.py."
                        }
                    ]
                },
                {
                    "id": "sec_2_5_2",
                    "number": "2.5.2",
                    "title": "2.5.2. Đánh giá tính chịu lỗi và bảo toàn dữ liệu",
                    "content": [
                        {
                            "type": "paragraph",
                            "text": "Các kịch bản thực nghiệm tại Mục 2.3 đã kiểm chứng rõ hai lớp bảo vệ an toàn của hệ thống phân tán: ở tầng điều phối tác vụ, cơ chế ngắt mạch sớm (Fail-Fast) giúp phát hiện và khoanh vùng lỗi ngay khi một nút máy ảo gặp sự cố, chặn đứng việc đóng gói bản phần mềm lỗi; ở tầng quản lý mã nguồn, đồ thị mã băm SHA và thuật toán gộp nhánh 3 chiều ngăn chặn hoàn toàn nguy cơ ghi đè mất mã nguồn khi các thành viên trong nhóm làm việc đồng thời."
                        }
                    ]
                }
            ]
        }
    ]
}

# ---------------------------------------------------------------------------
# KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN
# ---------------------------------------------------------------------------
CONCLUSION = {
    "title": "KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN",
    "intro": "Qua quá trình nghiên cứu cơ sở lý thuyết và triển khai hệ thống thực nghiệm, đồ án đã hoàn thành đầy đủ các mục tiêu đề ra:",
    "sections": [
        {
            "title": "1. Tổng kết kết quả đạt được",
            "items": [
                "Làm rõ cơ sở lý thuyết lưu trữ phân tán của Git: Phân tích chi tiết cấu trúc 4 loại đối tượng dữ liệu (Blob, Tree, Commit, Tag), cơ chế bảo toàn lịch sử bằng đồ thị mã băm Merkle DAG và nguyên lý phát hiện xung đột ghi đồng thời bằng thuật toán gộp nhánh 3 chiều.",
                "So sánh toàn diện kiến trúc GitHub và GitLab: Đối chiếu rõ sự khác biệt giữa cụm lưu trữ GitHub Spokes (ghi đồng thuận 2/3 máy chủ) và cụm GitLab Gitaly (bộ điều phối Praefect theo thuật toán Raft), cũng như cơ chế điều phối máy ảo giữa GitHub Actions và GitLab CI/CD.",
                "Xây dựng hoàn chỉnh ứng dụng tính toán phân đoạn và bộ kiểm thử tự động: Hiện thực hóa mô-đun tính toán app/calculator.py, máy chủ API phi trạng thái app/server.py và 14 ca kiểm thử tự động đạt tỷ lệ thành công 100% trên cả 3 môi trường Python 3.10, 3.11 và 3.12.",
                "Đo đạc và chứng minh hiệu năng tính toán song song: Thực nghiệm chia bài toán đếm số nguyên tố trên dải [1, 3.000.000] cho 3 máy ảo chạy đồng thời giúp rút ngắn thời gian từ 48.65 giây xuống 17.18 giây, đạt tốc độ tăng tốc 2.83 lần và hiệu suất song song 94.33%."
            ]
        },
        {
            "title": "2. Hướng phát triển trong tương lai",
            "items": [
                "Cân bằng tải động theo độ lớn của số: Vì các phân đoạn chứa số nguyên lớn tốn nhiều phép chia thử hơn các phân đoạn số nhỏ, hướng cải tiến tiếp theo là chia các phân đoạn sau có kích thước nhỏ dần hoặc phân phối theo lô nhỏ (ví dụ mỗi lô 100.000 số) để cả 3 máy ảo kết thúc cùng lúc, đưa hiệu suất song song tiến sát mức 100%.",
                "Triển khai máy trạm Runner tự quản trên Docker: Cài đặt thêm các máy trạm Self-hosted Runner chạy vùng chứa Docker trên máy chủ nội bộ để xóa bỏ thời gian chờ cấp phát máy ảo đám mây và chủ động cấu hình phần cứng CPU/RAM.",
                "Tích hợp bảng điều khiển theo dõi thời gian thực: Xây dựng thêm giao diện web trực quan kết nối trực tiếp tới cổng /api/chunk của các nút máy chủ để biểu diễn tiến độ xử lý từng phân đoạn và tổng hợp kết quả trực tiếp trên trình duyệt."
            ]
        }
    ]
}

# ---------------------------------------------------------------------------
# TÀI LIỆU THAM KHẢO
# ---------------------------------------------------------------------------
REFERENCES = [
    "[1] Lamport, L. (1978). Time, clocks, and the ordering of events in a distributed system (Cơ sở lý thuyết nền tảng về quan hệ thứ tự sự kiện trong hệ phân tán). Communications of the ACM, 21(7), 558–565.",
    "[2] Coulouris, G., Dollimore, J., Kindberg, T., & Blair, G. (2011). Distributed Systems: Concepts and Design (Giáo trình kiến trúc và thiết kế hệ thống phân tán). 5th ed. Addison-Wesley.",
    "[3] Tanenbaum, A. S., & Van Steen, M. (2017). Distributed Systems: Principles and Paradigms (Giáo trình các nguyên lý và mô hình điều phối phân tán). 3rd ed. CreateSpace Independent Publishing Platform.",
    "[4] Chacon, S., & Straub, B. (2014). Pro Git (Tài liệu chuyên sâu về kiến trúc đối tượng của Git và quy trình làm việc phân tán). 2nd ed. Apress. https://git-scm.com/book/en/v2",
    "[5] Ongaro, D., & Ousterhout, J. (2014). In search of an understandable consensus algorithm (Thuật toán đồng thuận phân tán Raft ứng dụng trong GitLab Praefect). In 2014 USENIX Annual Technical Conference (USENIX ATC 14), 305–319.",
    "[6] GitHub Engineering. (2024). Introducing GitHub Spokes: High-availability Git repository storage at scale (Tài liệu kỹ thuật cụm máy chủ lưu trữ phân tán GitHub Spokes). https://github.blog/",
    "[7] GitLab Documentation. (2024). Gitaly Cluster and Praefect High Availability Architecture (Tài liệu kiến trúc cụm lưu trữ Gitaly và bộ điều phối Praefect). https://docs.gitlab.com/ee/administration/gitaly/",
    "[8] Fowler, M. (2006). Continuous Integration (Cơ sở lý thuyết về tích hợp liên tục và tự động hóa kiểm thử phần mềm). https://martinfowler.com/articles/continuousIntegration.html"
]

CHAPTERS = [CHAPTER_1, CHAPTER_2]

def get_chapter_by_id(ch_id: str):
    for ch in CHAPTERS:
        if ch["id"] == ch_id:
            return ch
    return None

def get_table_by_id(tbl_id: str):
    return TABLES.get(tbl_id)

def get_figure_by_id(fig_id: str):
    return FIGURES.get(fig_id)

def get_formula_by_id(f_id: str):
    return FORMULAS.get(f_id)

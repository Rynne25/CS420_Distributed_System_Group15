import os
import sys
import math
from PIL import Image, ImageDraw, ImageFont

# Thư mục đích
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(SCRIPT_DIR, "IMG")
os.makedirs(IMG_DIR, exist_ok=True)

# Đường dẫn font hệ thống chuẩn tiếng Việt
FONT_REG_PATH = "C:/Windows/Fonts/times.ttf"
FONT_BOLD_PATH = "C:/Windows/Fonts/timesbd.ttf"
FONT_ITALIC_PATH = "C:/Windows/Fonts/timesi.ttf"

def get_font(size: int, bold: bool = False, italic: bool = False):
    try:
        if bold:
            return ImageFont.truetype(FONT_BOLD_PATH, size)
        elif italic:
            return ImageFont.truetype(FONT_ITALIC_PATH, size)
        else:
            return ImageFont.truetype(FONT_REG_PATH, size)
    except Exception:
        return ImageFont.load_default()

# Bảng màu đơn sắc chuẩn Monochrome 100% (R == G == B tuyệt đối)
C_WHITE = (255, 255, 255)
C_BG_PAGE = (255, 255, 255)
C_PANEL_BG = (246, 246, 246)
C_BOX_BG = (255, 255, 255)
C_HEADER_BG = (40, 40, 40)
C_HEADER_LIGHT = (226, 226, 226)
C_BORDER_DARK = (30, 30, 30)
C_BORDER_MID = (110, 110, 110)
C_BORDER_LIGHT = (195, 195, 195)
C_TEXT_BLACK = (10, 10, 10)
C_TEXT_WHITE = (255, 255, 255)
C_TEXT_GRAY = (80, 80, 80)
C_ARROW = (35, 35, 35)
C_HIGHLIGHT = (215, 215, 215)

def draw_rounded_rect(draw: ImageDraw.ImageDraw, xy, radius=12, fill=None, outline=None, width=2):
    x0, y0, x1, y1 = xy
    draw.rounded_rectangle([x0, y0, x1, y1], radius=radius, fill=fill, outline=outline, width=width)

def draw_arrow(draw: ImageDraw.ImageDraw, p1, p2, fill=C_ARROW, width=3, arrow_size=12, double_ended=False):
    x1, y1 = p1
    x2, y2 = p2
    draw.line([p1, p2], fill=fill, width=width)
    angle = math.atan2(y2 - y1, x2 - x1)
    
    # Mũi tên tại p2
    ax1 = x2 - arrow_size * math.cos(angle - math.pi / 6)
    ay1 = y2 - arrow_size * math.sin(angle - math.pi / 6)
    ax2 = x2 - arrow_size * math.cos(angle + math.pi / 6)
    ay2 = y2 - arrow_size * math.sin(angle + math.pi / 6)
    draw.polygon([(x2, y2), (ax1, ay1), (ax2, ay2)], fill=fill)
    
    if double_ended:
        rev_angle = angle + math.pi
        rax1 = x1 - arrow_size * math.cos(rev_angle - math.pi / 6)
        ray1 = y1 - arrow_size * math.sin(rev_angle - math.pi / 6)
        rax2 = x1 - arrow_size * math.cos(rev_angle + math.pi / 6)
        ray2 = y1 - arrow_size * math.sin(rev_angle + math.pi / 6)
        draw.polygon([(x1, y1), (rax1, ray1), (rax2, ray2)], fill=fill)

def draw_text_center(draw: ImageDraw.ImageDraw, text: str, x: int, y: int, font, fill=C_TEXT_BLACK):
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    draw.text((x - w / 2, y - h / 2), text, font=font, fill=fill)

def generate_diagram_1():
    """
    Sơ đồ 1_2_architecture.png:
    Kiến trúc phân tán của Git (Đồ thị DAG tại máy trạm) kết nối đồng bộ lên cụm máy chủ
    lưu trữ phân tán GitHub Spokes (3 bản sao Quorum) & GitLab Gitaly Cluster (Praefect + 3 Gitaly Nodes).
    Kích thước: 2200 x 820 (gọn gàng, thoáng, không nhồi chữ nhỏ), Grayscale (R==G==B).
    """
    width, height = 2200, 820
    img = Image.new("RGB", (width, height), C_BG_PAGE)
    draw = ImageDraw.Draw(img)

    # Tiêu đề chính của sơ đồ
    f_title = get_font(32, bold=True)
    draw_text_center(draw, "SƠ ĐỒ KIẾN TRÚC LƯU TRỮ PHÂN TÁN GIT: MÁY TRẠM VÀ HẠ TẦNG CỤM MÁY CHỦ",
                     width // 2, 45, f_title, C_TEXT_BLACK)
    draw.line([(150, 75), (width - 150, 75)], fill=C_BORDER_MID, width=2)

    # ==================== PHẦN 1: MÁY TRẠM PHÁT TRIỂN (BÊN TRÁI) ====================
    lx0, ly0, lx1, ly1 = 60, 95, 750, 785
    draw_rounded_rect(draw, (lx0, ly0, lx1, ly1), radius=15, fill=C_PANEL_BG, outline=C_BORDER_DARK, width=2)
    
    # Header panel Máy trạm
    draw_rounded_rect(draw, (lx0, ly0, lx1, ly0 + 55), radius=15, fill=C_HEADER_BG, outline=C_BORDER_DARK, width=2)
    draw.rectangle([lx0, ly0 + 40, lx1, ly0 + 55], fill=C_HEADER_BG)
    draw_text_center(draw, "MÁY TRẠM PHÁT TRIỂN", (lx0 + lx1) // 2, ly0 + 28, get_font(23, bold=True), C_TEXT_WHITE)

    # 1. Working Directory
    w_x0, w_y0, w_x1, w_y1 = 95, 175, 715, 275
    draw_rounded_rect(draw, (w_x0, w_y0, w_x1, w_y1), radius=10, fill=C_BOX_BG, outline=C_BORDER_MID, width=2)
    draw_text_center(draw, "1. Thư mục làm việc", (w_x0 + w_x1) // 2, w_y0 + 32, get_font(21, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Chỉnh sửa mã nguồn trực tiếp", (w_x0 + w_x1) // 2, w_y0 + 68, get_font(17, italic=True), C_TEXT_GRAY)

    # Mũi tên git add kèm badge nổi
    draw_arrow(draw, ((w_x0 + w_x1) // 2, w_y1), ((w_x0 + w_x1) // 2, w_y1 + 55), fill=C_ARROW, width=3)
    draw_rounded_rect(draw, ((w_x0 + w_x1) // 2 - 80, w_y1 + 13, (w_x0 + w_x1) // 2 + 80, w_y1 + 43), radius=6, fill=C_BOX_BG, outline=C_BORDER_LIGHT, width=1)
    draw_text_center(draw, "git add", (w_x0 + w_x1) // 2, w_y1 + 28, get_font(16, bold=True), C_TEXT_BLACK)

    # 2. Staging Area (Index)
    s_x0, s_y0, s_x1, s_y1 = 95, 330, 715, 430
    draw_rounded_rect(draw, (s_x0, s_y0, s_x1, s_y1), radius=10, fill=C_BOX_BG, outline=C_BORDER_MID, width=2)
    draw_text_center(draw, "2. Vùng chuẩn bị (.git/index)", (s_x0 + s_x1) // 2, s_y0 + 32, get_font(21, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Chọn tệp đưa vào bản chụp", (s_x0 + s_x1) // 2, s_y0 + 68, get_font(17, italic=True), C_TEXT_GRAY)

    # Mũi tên git commit kèm badge nổi
    draw_arrow(draw, ((s_x0 + s_x1) // 2, s_y1), ((s_x0 + s_x1) // 2, s_y1 + 55), fill=C_ARROW, width=3)
    draw_rounded_rect(draw, ((s_x0 + s_x1) // 2 - 90, s_y1 + 13, (s_x0 + s_x1) // 2 + 90, s_y1 + 43), radius=6, fill=C_BOX_BG, outline=C_BORDER_LIGHT, width=1)
    draw_text_center(draw, "git commit", (s_x0 + s_x1) // 2, s_y1 + 28, get_font(16, bold=True), C_TEXT_BLACK)

    # 3. Local Repository (Merkle DAG)
    r_x0, r_y0, r_x1, r_y1 = 95, 485, 715, 755
    draw_rounded_rect(draw, (r_x0, r_y0, r_x1, r_y1), radius=10, fill=C_BOX_BG, outline=C_BORDER_DARK, width=2)
    draw_text_center(draw, "3. Kho lưu trữ cục bộ (.git)", (r_x0 + r_x1) // 2, r_y0 + 35, get_font(21, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Đồ thị lịch sử bất biến - Mã băm SHA", (r_x0 + r_x1) // 2, r_y0 + 72, get_font(17, italic=True), C_TEXT_GRAY)

    # Chuỗi Commit Nodes (thoáng đãng, kích thước lớn)
    c_w, c_h = 160, 95
    c_y = r_y0 + 115
    c1_x0, c1_x1 = 120, 120 + c_w
    c2_x0, c2_x1 = 325, 325 + c_w
    c3_x0, c3_x1 = 530, 530 + c_w

    # Node C1
    draw_rounded_rect(draw, (c1_x0, c_y, c1_x1, c_y + c_h), radius=8, fill=C_HIGHLIGHT, outline=C_BORDER_MID, width=2)
    draw_text_center(draw, "Commit A", (c1_x0 + c1_x1) // 2, c_y + 30, get_font(18, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Mã băm SHA-1", (c1_x0 + c1_x1) // 2, c_y + 65, get_font(15, italic=True), C_TEXT_GRAY)

    # Mũi tên C2 -> C1
    draw_arrow(draw, (c2_x0, c_y + c_h // 2), (c1_x1, c_y + c_h // 2), fill=C_ARROW, width=2)
    draw_text_center(draw, "Cha", (c1_x1 + c2_x0) // 2, c_y + c_h // 2 - 16, get_font(13), C_TEXT_GRAY)

    # Node C2
    draw_rounded_rect(draw, (c2_x0, c_y, c2_x1, c_y + c_h), radius=8, fill=C_HIGHLIGHT, outline=C_BORDER_MID, width=2)
    draw_text_center(draw, "Commit B", (c2_x0 + c2_x1) // 2, c_y + 30, get_font(18, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Mã băm SHA-1", (c2_x0 + c2_x1) // 2, c_y + 65, get_font(15, italic=True), C_TEXT_GRAY)

    # Mũi tên C3 -> C2
    draw_arrow(draw, (c3_x0, c_y + c_h // 2), (c2_x1, c_y + c_h // 2), fill=C_ARROW, width=2)
    draw_text_center(draw, "Cha", (c2_x1 + c3_x0) // 2, c_y + c_h // 2 - 16, get_font(13), C_TEXT_GRAY)

    # Node C3
    draw_rounded_rect(draw, (c3_x0, c_y, c3_x1, c_y + c_h), radius=8, fill=C_BORDER_DARK, outline=C_BORDER_DARK, width=2)
    draw_text_center(draw, "Commit C", (c3_x0 + c3_x1) // 2, c_y + 30, get_font(18, bold=True), C_TEXT_WHITE)
    draw_text_center(draw, "[HEAD / main]", (c3_x0 + c3_x1) // 2, c_y + 65, get_font(15, bold=True), C_TEXT_WHITE)

    # ==================== PHẦN 2: KÊNH ĐỒNG BỘ PHÂN TÁN (Ở GIỮA) ====================
    mx0, my0, mx1, my1 = 780, 160, 1060, 740
    draw_rounded_rect(draw, (mx0, my0, mx1, my1), radius=12, fill=C_PANEL_BG, outline=C_BORDER_MID, width=2)
    draw_text_center(draw, "ĐỒNG BỘ DỮ LIỆU", (mx0 + mx1) // 2, my0 + 35, get_font(19, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "(Giao thức SSH / HTTPS)", (mx0 + mx1) // 2, my0 + 68, get_font(16, italic=True), C_TEXT_GRAY)
    
    # Kết nối giữa Local Workstation và Kênh truyền
    draw_arrow(draw, (lx1, 410), (mx0, 410), fill=C_BORDER_DARK, width=3, arrow_size=12)
    draw_arrow(draw, (mx0, 500), (lx1, 500), fill=C_BORDER_DARK, width=3, arrow_size=12)

    draw_rounded_rect(draw, (mx0 + 15, 385, mx1 - 15, 435), radius=6, fill=C_BOX_BG, outline=C_BORDER_LIGHT, width=1)
    draw_text_center(draw, "git push (Đẩy nhánh)", (mx0 + mx1) // 2, 410, get_font(16, bold=True), C_TEXT_BLACK)

    draw_rounded_rect(draw, (mx0 + 15, 475, mx1 - 15, 525), radius=6, fill=C_BOX_BG, outline=C_BORDER_LIGHT, width=1)
    draw_text_center(draw, "git fetch (Tải đối tượng)", (mx0 + mx1) // 2, 500, get_font(16, bold=True), C_TEXT_BLACK)

    draw_text_center(draw, "Đóng gói dữ liệu nén", (mx0 + mx1) // 2, 590, get_font(16, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Chỉ truyền phần thay đổi mới", (mx0 + mx1) // 2, 625, get_font(15, italic=True), C_TEXT_GRAY)

    # 2 Mũi tên ngang hoàn toàn từ Kênh truyền sang Cụm Server
    draw_arrow(draw, (mx1, 300), (1095, 300), fill=C_BORDER_DARK, width=3, arrow_size=12)
    draw_arrow(draw, (mx1, 620), (1095, 620), fill=C_BORDER_DARK, width=3, arrow_size=12)

    # ==================== PHẦN 3: HẠ TẦNG CỤM LƯU TRỮ PHÂN TÁN (BÊN PHẢI) ====================
    rx0, ry0, rx1, ry1 = 1095, 95, 2140, 785
    draw_rounded_rect(draw, (rx0, ry0, rx1, ry1), radius=15, fill=C_PANEL_BG, outline=C_BORDER_DARK, width=2)
    
    # Header panel Cụm máy chủ
    draw_rounded_rect(draw, (rx0, ry0, rx1, ry0 + 55), radius=15, fill=C_HEADER_BG, outline=C_BORDER_DARK, width=2)
    draw.rectangle([rx0, ry0 + 40, rx1, ry0 + 55], fill=C_HEADER_BG)
    draw_text_center(draw, "HẠ TẦNG CỤM LƯU TRỮ PHÂN TÁN", (rx0 + rx1) // 2, ry0 + 28, get_font(23, bold=True), C_TEXT_WHITE)

    # ------------------ KHỐI TRÊN: GITHUB SPOKES CLUSTER ------------------
    gh_y0, gh_y1 = 165, 455
    draw_rounded_rect(draw, (rx0 + 25, gh_y0, rx1 - 25, gh_y1), radius=12, fill=C_BOX_BG, outline=C_BORDER_MID, width=2)
    
    # Header Spokes
    draw_rounded_rect(draw, (rx0 + 25, gh_y0, rx1 - 25, gh_y0 + 40), radius=12, fill=C_HEADER_LIGHT, outline=C_BORDER_MID, width=2)
    draw.rectangle([rx0 + 25, gh_y0 + 25, rx1 - 25, gh_y0 + 40], fill=C_HEADER_LIGHT)
    draw_text_center(draw, "CỤM GITHUB SPOKES (GHI ĐỒNG THUẬN 2/3 MÁY CHỦ)", (rx0 + rx1) // 2, gh_y0 + 20, get_font(18, bold=True), C_TEXT_BLACK)

    # Spokes Routing Proxy
    sp_proxy_x0, sp_proxy_y0, sp_proxy_x1, sp_proxy_y1 = rx0 + 45, gh_y0 + 55, rx0 + 225, gh_y0 + 220
    draw_rounded_rect(draw, (sp_proxy_x0, sp_proxy_y0, sp_proxy_x1, sp_proxy_y1), radius=8, fill=C_PANEL_BG, outline=C_BORDER_MID, width=2)
    draw_text_center(draw, "Bộ định tuyến", (sp_proxy_x0 + sp_proxy_x1) // 2, sp_proxy_y0 + 40, get_font(18, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Điều phối đọc/ghi", (sp_proxy_x0 + sp_proxy_x1) // 2, sp_proxy_y0 + 85, get_font(16), C_TEXT_BLACK)
    draw_text_center(draw, "Túc số 2/3 node", (sp_proxy_x0 + sp_proxy_x1) // 2, sp_proxy_y0 + 120, get_font(16, bold=True), C_TEXT_BLACK)

    # 3 Spokes Replica Nodes
    node_w = 210
    n_gap = 55
    base_nx = rx0 + 300
    node_labels_gh = [
        ("Máy chủ Spokes 1", "Bản sao chính", "Xử lý ghi dữ liệu"),
        ("Máy chủ Spokes 2", "Bản sao đồng thuận", "Xác nhận ghi 2/3"),
        ("Máy chủ Spokes 3", "Bản sao dự phòng", "Đồng bộ ngầm tự động")
    ]
    for i, (n_title, n_sub, n_st) in enumerate(node_labels_gh):
        nx0 = base_nx + i * (node_w + n_gap)
        nx1 = nx0 + node_w
        fill_col = C_HIGHLIGHT if i == 0 else C_PANEL_BG
        draw_rounded_rect(draw, (nx0, sp_proxy_y0, nx1, sp_proxy_y1), radius=8, fill=fill_col, outline=C_BORDER_DARK, width=2)
        draw_text_center(draw, n_title, (nx0 + nx1) // 2, sp_proxy_y0 + 38, get_font(18, bold=True), C_TEXT_BLACK)
        draw_text_center(draw, n_sub, (nx0 + nx1) // 2, sp_proxy_y0 + 82, get_font(16, bold=True), C_TEXT_GRAY)
        draw_text_center(draw, n_st, (nx0 + nx1) // 2, sp_proxy_y0 + 120, get_font(14, italic=True), C_TEXT_BLACK)

    # Mũi tên từ Router sang Leader
    draw_arrow(draw, (sp_proxy_x1, sp_proxy_y0 + 82), (base_nx, sp_proxy_y0 + 82), fill=C_BORDER_DARK, width=3)
    draw_rounded_rect(draw, (sp_proxy_x1 + 6, sp_proxy_y0 + 52, base_nx - 6, sp_proxy_y0 + 74), radius=4, fill=C_BOX_BG, outline=C_BORDER_LIGHT, width=1)
    draw_text_center(draw, "Ghi", (sp_proxy_x1 + base_nx) // 2, sp_proxy_y0 + 63, get_font(13, bold=True), C_TEXT_BLACK)

    # Mũi tên từ Node 1 sang Node 2 (Quorum sync)
    n1_x1 = base_nx + node_w
    n2_x0 = base_nx + (node_w + n_gap)
    draw_arrow(draw, (n1_x1, sp_proxy_y0 + 82), (n2_x0, sp_proxy_y0 + 82), fill=C_BORDER_DARK, width=3, double_ended=True)
    draw_rounded_rect(draw, (n1_x1 + 4, sp_proxy_y0 + 52, n2_x0 - 4, sp_proxy_y0 + 74), radius=4, fill=C_BOX_BG, outline=C_BORDER_LIGHT, width=1)
    draw_text_center(draw, "2/3", (n1_x1 + n2_x0) // 2, sp_proxy_y0 + 63, get_font(13, bold=True), C_TEXT_BLACK)

    # Mũi tên từ Node 2 sang Node 3 (Async replication)
    n2_x1 = n2_x0 + node_w
    n3_x0 = n2_x0 + (node_w + n_gap)
    draw_arrow(draw, (n2_x1, sp_proxy_y0 + 82), (n3_x0, sp_proxy_y0 + 82), fill=C_BORDER_DARK, width=3)
    draw_rounded_rect(draw, (n2_x1 + 4, sp_proxy_y0 + 52, n3_x0 - 4, sp_proxy_y0 + 74), radius=4, fill=C_BOX_BG, outline=C_BORDER_LIGHT, width=1)
    draw_text_center(draw, "Sao lưu", (n2_x1 + n3_x0) // 2, sp_proxy_y0 + 63, get_font(13, bold=True), C_TEXT_BLACK)

    # ------------------ KHỐI DƯỚI: GITLAB GITALY CLUSTER ------------------
    gl_y0, gl_y1 = 485, 775
    draw_rounded_rect(draw, (rx0 + 25, gl_y0, rx1 - 25, gl_y1), radius=12, fill=C_BOX_BG, outline=C_BORDER_MID, width=2)

    # Header Gitaly
    draw_rounded_rect(draw, (rx0 + 25, gl_y0, rx1 - 25, gl_y0 + 40), radius=12, fill=C_HEADER_LIGHT, outline=C_BORDER_MID, width=2)
    draw.rectangle([rx0 + 25, gl_y0 + 25, rx1 - 25, gl_y0 + 40], fill=C_HEADER_LIGHT)
    draw_text_center(draw, "CỤM GITLAB GITALY (BỘ ĐIỀU PHỐI PRAEFECT & RAFT)", (rx0 + rx1) // 2, gl_y0 + 20, get_font(18, bold=True), C_TEXT_BLACK)

    # Praefect Coordinator
    pf_x0, pf_y0, pf_x1, pf_y1 = rx0 + 45, gl_y0 + 55, rx0 + 225, gl_y0 + 220
    draw_rounded_rect(draw, (pf_x0, pf_y0, pf_x1, pf_y1), radius=8, fill=C_PANEL_BG, outline=C_BORDER_MID, width=2)
    draw_text_center(draw, "Praefect", (pf_x0 + pf_x1) // 2, pf_y0 + 40, get_font(18, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Đồng thuận Raft", (pf_x0 + pf_x1) // 2, pf_y0 + 85, get_font(16), C_TEXT_BLACK)
    draw_text_center(draw, "Tự chuyển dự phòng", (pf_x0 + pf_x1) // 2, pf_y0 + 120, get_font(16, bold=True), C_TEXT_BLACK)

    # 3 Gitaly Storage Nodes
    node_labels_gl = [
        ("Máy chủ Gitaly 1", "Bản sao chính", "Xử lý đọc / ghi"),
        ("Máy chủ Gitaly 2", "Bản sao phụ 1", "Bản sao dự phòng nóng"),
        ("Máy chủ Gitaly 3", "Bản sao phụ 2", "Bản sao dự phòng nóng")
    ]
    for i, (n_title, n_sub, n_st) in enumerate(node_labels_gl):
        nx0 = base_nx + i * (node_w + n_gap)
        nx1 = nx0 + node_w
        fill_col = C_HIGHLIGHT if i == 0 else C_PANEL_BG
        draw_rounded_rect(draw, (nx0, pf_y0, nx1, pf_y1), radius=8, fill=fill_col, outline=C_BORDER_DARK, width=2)
        draw_text_center(draw, n_title, (nx0 + nx1) // 2, pf_y0 + 38, get_font(18, bold=True), C_TEXT_BLACK)
        draw_text_center(draw, n_sub, (nx0 + nx1) // 2, pf_y0 + 82, get_font(16, bold=True), C_TEXT_GRAY)
        draw_text_center(draw, n_st, (nx0 + nx1) // 2, pf_y0 + 120, get_font(14, italic=True), C_TEXT_BLACK)

    # Mũi tên từ Praefect sang Primary
    draw_arrow(draw, (pf_x1, pf_y0 + 82), (base_nx, pf_y0 + 82), fill=C_BORDER_DARK, width=3)
    draw_rounded_rect(draw, (pf_x1 + 6, pf_y0 + 52, base_nx - 6, pf_y0 + 74), radius=4, fill=C_BOX_BG, outline=C_BORDER_LIGHT, width=1)
    draw_text_center(draw, "Điều phối", (pf_x1 + base_nx) // 2, pf_y0 + 63, get_font(13, bold=True), C_TEXT_BLACK)

    # Mũi tên từ Gitaly 1 sang Gitaly 2 (Replication)
    draw_arrow(draw, (n1_x1, pf_y0 + 82), (n2_x0, pf_y0 + 82), fill=C_BORDER_DARK, width=3)
    draw_rounded_rect(draw, (n1_x1 + 4, pf_y0 + 52, n2_x0 - 4, pf_y0 + 74), radius=4, fill=C_BOX_BG, outline=C_BORDER_LIGHT, width=1)
    draw_text_center(draw, "Sao lưu", (n1_x1 + n2_x0) // 2, pf_y0 + 63, get_font(13, bold=True), C_TEXT_BLACK)

    # Mũi tên từ Gitaly 2 sang Gitaly 3 (Replication)
    draw_arrow(draw, (n2_x1, pf_y0 + 82), (n3_x0, pf_y0 + 82), fill=C_BORDER_DARK, width=3)
    draw_rounded_rect(draw, (n2_x1 + 4, pf_y0 + 52, n3_x0 - 4, pf_y0 + 74), radius=4, fill=C_BOX_BG, outline=C_BORDER_LIGHT, width=1)
    draw_text_center(draw, "Sao lưu", (n2_x1 + n3_x0) // 2, pf_y0 + 63, get_font(13, bold=True), C_TEXT_BLACK)

    # Lưu ảnh chuẩn 300 DPI
    target_path = os.path.join(IMG_DIR, "1_2_architecture.png")
    img.save(target_path, dpi=(300, 300))
    print(f"[OK] Generated: {target_path} (Size: {width}x{height})")


def generate_diagram_2():
    """
    Sơ đồ 1_3_workflow.png:
    Nguyên lý đồng bộ phân tán (Push/Fetch), gộp nhánh 3 chiều (3-Way Merge từ Commit gốc chung Base +
    Nhánh A + Nhánh B -> Merge Commit), cùng luồng kích hoạt Matrix Runners song song.
    Kích thước: 2200 x 820 (gọn gàng, thoáng, không nhồi số cụ thể), Grayscale (R==G==B).
    """
    width, height = 2200, 820
    img = Image.new("RGB", (width, height), C_BG_PAGE)
    draw = ImageDraw.Draw(img)

    # Tiêu đề chính của sơ đồ
    f_title = get_font(32, bold=True)
    draw_text_center(draw, "SƠ ĐỒ NGUYÊN LÝ GỘP NHÁNH BA CHIỀU VÀ ĐIỀU PHỐI KIỂM THỬ SONG SONG",
                     width // 2, 45, f_title, C_TEXT_BLACK)
    draw.line([(150, 75), (width - 150, 75)], fill=C_BORDER_MID, width=2)

    # ==================== PHẦN 1: GỘP BA CHIỀU (3-WAY MERGE) (BÊN TRÁI) ====================
    lx0, ly0, lx1, ly1 = 60, 95, 1100, 785
    draw_rounded_rect(draw, (lx0, ly0, lx1, ly1), radius=15, fill=C_PANEL_BG, outline=C_BORDER_DARK, width=2)

    # Header panel 3-Way Merge
    draw_rounded_rect(draw, (lx0, ly0, lx1, ly0 + 55), radius=15, fill=C_HEADER_BG, outline=C_BORDER_DARK, width=2)
    draw.rectangle([lx0, ly0 + 40, lx1, ly0 + 55], fill=C_HEADER_BG)
    draw_text_center(draw, "NGUYÊN LÝ GỘP NHÁNH BA CHIỀU (3-WAY MERGE)", (lx0 + lx1) // 2, ly0 + 28, get_font(23, bold=True), C_TEXT_WHITE)

    # Cấu trúc đồ thị nhánh đối xứng hoàn hảo
    base_x0, base_y0, base_w, base_h = 90, 345, 190, 150
    draw_rounded_rect(draw, (base_x0, base_y0, base_x0 + base_w, base_y0 + base_h), radius=10, fill=C_BOX_BG, outline=C_BORDER_DARK, width=2)
    draw_text_center(draw, "Commit Gốc", base_x0 + base_w // 2, base_y0 + 40, get_font(20, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Gốc chung (C1)", base_x0 + base_w // 2, base_y0 + 78, get_font(22, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Tổ tiên chung 2 nhánh", base_x0 + base_w // 2, base_y0 + 115, get_font(16, italic=True), C_TEXT_GRAY)

    # Cột trung tâm gồm 3 khối căn hàng thẳng tắp tại x = 380
    mid_x0 = 380
    mid_w = 260
    mid_h = 135

    # 1. Nhánh A (ở trên)
    a1_y0 = 180
    draw_rounded_rect(draw, (mid_x0, a1_y0, mid_x0 + mid_w, a1_y0 + mid_h), radius=10, fill=C_BOX_BG, outline=C_BORDER_MID, width=2)
    draw_text_center(draw, "Nhánh máy trạm A", mid_x0 + mid_w // 2, a1_y0 + 35, get_font(20, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Commit A (C2)", mid_x0 + mid_w // 2, a1_y0 + 72, get_font(22, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Sửa đổi chức năng A", mid_x0 + mid_w // 2, a1_y0 + 105, get_font(15, italic=True), C_TEXT_GRAY)

    # 2. Hộp thuật toán đối chiếu (ở giữa)
    diff_y0 = 352
    draw_rounded_rect(draw, (mid_x0, diff_y0, mid_x0 + mid_w, diff_y0 + mid_h), radius=8, fill=C_PANEL_BG, outline=C_BORDER_MID, width=2)
    draw_text_center(draw, "Đối chiếu 3 chiều", mid_x0 + mid_w // 2, diff_y0 + 35, get_font(19, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "So sánh (C1, C2, C3)", mid_x0 + mid_w // 2, diff_y0 + 72, get_font(20, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Tự động gộp / Báo xung đột", mid_x0 + mid_w // 2, diff_y0 + 105, get_font(15, italic=True), C_TEXT_GRAY)

    # 3. Nhánh B (ở dưới)
    b1_y0 = 525
    draw_rounded_rect(draw, (mid_x0, b1_y0, mid_x0 + mid_w, b1_y0 + mid_h), radius=10, fill=C_BOX_BG, outline=C_BORDER_MID, width=2)
    draw_text_center(draw, "Nhánh máy trạm B", mid_x0 + mid_w // 2, b1_y0 + 35, get_font(20, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Commit B (C3)", mid_x0 + mid_w // 2, b1_y0 + 72, get_font(22, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Sửa đổi chức năng B", mid_x0 + mid_w // 2, b1_y0 + 105, get_font(15, italic=True), C_TEXT_GRAY)

    # Merge Commit (Hội tụ bên phải tại x = 740)
    m_x0, m_y0 = 740, 345
    m_w = 230
    draw_rounded_rect(draw, (m_x0, m_y0, m_x0 + m_w, m_y0 + base_h), radius=10, fill=C_HIGHLIGHT, outline=C_BORDER_DARK, width=2)
    draw_text_center(draw, "Bản ghi hợp nhất", m_x0 + m_w // 2, m_y0 + 40, get_font(20, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Commit Gộp (C4)", m_x0 + m_w // 2, m_y0 + 78, get_font(22, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Hợp nhất nhánh hoàn tất", m_x0 + m_w // 2, m_y0 + 115, get_font(16, italic=True), C_TEXT_GRAY)

    # Mũi tên từ Base tỏa ra 3 hướng (A, Diff, B)
    draw_arrow(draw, (base_x0 + base_w, base_y0 + 30), (mid_x0, a1_y0 + mid_h // 2), fill=C_ARROW, width=3)
    draw_arrow(draw, (base_x0 + base_w, base_y0 + base_h // 2), (mid_x0, diff_y0 + mid_h // 2), fill=C_BORDER_MID, width=2)
    draw_arrow(draw, (base_x0 + base_w, base_y0 + base_h - 30), (mid_x0, b1_y0 + mid_h // 2), fill=C_ARROW, width=3)

    # Nhãn phân nhánh gọn gàng
    draw_text_center(draw, "Tách nhánh A", 245, 230, get_font(15, italic=True), C_TEXT_GRAY)
    draw_text_center(draw, "Tách nhánh B", 245, 605, get_font(15, italic=True), C_TEXT_GRAY)

    # Mũi tên từ 3 khối (A, Diff, B) hội tụ về Merge Commit
    draw_arrow(draw, (mid_x0 + mid_w, a1_y0 + mid_h // 2), (m_x0, m_y0 + 30), fill=C_ARROW, width=3)
    draw_arrow(draw, (mid_x0 + mid_w, diff_y0 + mid_h // 2), (m_x0, m_y0 + base_h // 2), fill=C_BORDER_MID, width=2)
    draw_arrow(draw, (mid_x0 + mid_w, b1_y0 + mid_h // 2), (m_x0, m_y0 + base_h - 30), fill=C_ARROW, width=3)

    # Mũi tên chuyển giao từ Git Merge -> CI/CD Event kèm badge nổi
    merge_end_x = m_x0 + m_w
    draw_arrow(draw, (merge_end_x, m_y0 + base_h // 2), (1140, m_y0 + base_h // 2), fill=C_BORDER_DARK, width=4, arrow_size=15)
    
    # Hộp nhãn nổi cho git push
    draw_rounded_rect(draw, (990, m_y0 + 35, 1120, m_y0 + base_h - 35), radius=6, fill=C_BOX_BG, outline=C_BORDER_MID, width=1)
    draw_text_center(draw, "git push", 1055, m_y0 + 55, get_font(16, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Kích hoạt CI", 1055, m_y0 + 90, get_font(15, bold=True), C_TEXT_BLACK)

    # ==================== PHẦN 2: ĐIỀU PHỐI MATRIX RUNNERS CI/CD (BÊN PHẢI) ====================
    rx0, ry0, rx1, ry1 = 1140, 95, 2140, 785
    draw_rounded_rect(draw, (rx0, ry0, rx1, ry1), radius=15, fill=C_PANEL_BG, outline=C_BORDER_DARK, width=2)

    # Header panel CI/CD
    draw_rounded_rect(draw, (rx0, ry0, rx1, ry0 + 55), radius=15, fill=C_HEADER_BG, outline=C_BORDER_DARK, width=2)
    draw.rectangle([rx0, ry0 + 40, rx1, ry0 + 55], fill=C_HEADER_BG)
    draw_text_center(draw, "ĐIỀU PHỐI 3 MÁY ẢO RUNNER THỰC THI SONG SONG", (rx0 + rx1) // 2, ry0 + 28, get_font(23, bold=True), C_TEXT_WHITE)

    # Bộ điều phối trung tâm (Workflow Dispatcher / GitHub Actions Orchestrator)
    orch_x0, orch_y0, orch_w, orch_h = rx0 + 35, 240, 235, 360
    draw_rounded_rect(draw, (orch_x0, orch_y0, orch_x0 + orch_w, orch_y0 + orch_h), radius=10, fill=C_BOX_BG, outline=C_BORDER_DARK, width=2)
    draw_text_center(draw, "BỘ ĐIỀU PHỐI CI/CD", orch_x0 + orch_w // 2, orch_y0 + 50, get_font(20, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "(GitHub Actions)", orch_x0 + orch_w // 2, orch_y0 + 90, get_font(17, italic=True), C_TEXT_GRAY)
    draw_text_center(draw, "Chia nhỏ bài toán", orch_x0 + orch_w // 2, orch_y0 + 160, get_font(18, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Tách 3 phân đoạn số", orch_x0 + orch_w // 2, orch_y0 + 205, get_font(17), C_TEXT_BLACK)
    draw_text_center(draw, "Cấp phát đồng thời", orch_x0 + orch_w // 2, orch_y0 + 270, get_font(18, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "3 Máy ảo Linux độc lập", orch_x0 + orch_w // 2, orch_y0 + 310, get_font(16, italic=True), C_TEXT_GRAY)

    # 3 Matrix Runners phân tán
    runner_x0 = orch_x0 + orch_w + 55
    runner_w = 345
    runner_h = 125
    runner_data = [
        ("Máy ảo Runner 1 (Python 3.10)", "Xử lý Phân đoạn 1", "Kiểm thử: 14/14 ca ĐẠT", 190),
        ("Máy ảo Runner 2 (Python 3.11)", "Xử lý Phân đoạn 2", "Kiểm thử: 14/14 ca ĐẠT", 355),
        ("Máy ảo Runner 3 (Python 3.12)", "Xử lý Phân đoạn 3", "Kiểm thử: 14/14 ca ĐẠT", 520)
    ]

    for title, chunk_info, res_info, ry_pos in runner_data:
        draw_rounded_rect(draw, (runner_x0, ry_pos, runner_x0 + runner_w, ry_pos + runner_h), radius=10, fill=C_BOX_BG, outline=C_BORDER_MID, width=2)
        draw_text_center(draw, title, runner_x0 + runner_w // 2, ry_pos + 32, get_font(18, bold=True), C_TEXT_BLACK)
        draw_text_center(draw, chunk_info, runner_x0 + runner_w // 2, ry_pos + 68, get_font(18, bold=True), C_TEXT_BLACK)
        draw_text_center(draw, res_info, runner_x0 + runner_w // 2, ry_pos + 102, get_font(15, italic=True), C_TEXT_GRAY)

        # Mũi tên từ Orchestrator -> Runner
        draw_arrow(draw, (orch_x0 + orch_w, orch_y0 + orch_h // 2), (runner_x0, ry_pos + runner_h // 2), fill=C_ARROW, width=3)

    # Hộp Đóng gói & Phát hành: MỞ RỘNG CHIỀU NGANG THOÁNG ĐÃNG
    agg_x0 = runner_x0 + runner_w + 55
    agg_y0, agg_w, agg_h = 240, 245, 360
    draw_rounded_rect(draw, (agg_x0, agg_y0, agg_x0 + agg_w, agg_y0 + agg_h), radius=10, fill=C_HIGHLIGHT, outline=C_BORDER_DARK, width=2)
    draw_text_center(draw, "ĐÓNG GÓI", agg_x0 + agg_w // 2, agg_y0 + 45, get_font(21, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "& PHÁT HÀNH", agg_x0 + agg_w // 2, agg_y0 + 80, get_font(21, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Lưu gói phát hành", agg_x0 + agg_w // 2, agg_y0 + 160, get_font(18, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "dist/app.tar.gz", agg_x0 + agg_w // 2, agg_y0 + 205, get_font(17, italic=True), C_TEXT_BLACK)
    draw_text_center(draw, "Triển khai hệ thống", agg_x0 + agg_w // 2, agg_y0 + 270, get_font(18, bold=True), C_TEXT_BLACK)
    draw_text_center(draw, "Hoàn tất quy trình CI/CD", agg_x0 + agg_w // 2, agg_y0 + 310, get_font(16, italic=True), C_TEXT_GRAY)

    # Mũi tên từ 3 Runners -> Aggregator
    for _, _, _, ry_pos in runner_data:
        draw_arrow(draw, (runner_x0 + runner_w, ry_pos + runner_h // 2), (agg_x0, agg_y0 + agg_h // 2), fill=C_ARROW, width=3)

    # Lưu ảnh chuẩn 300 DPI
    target_path = os.path.join(IMG_DIR, "1_3_workflow.png")
    img.save(target_path, dpi=(300, 300))
    print(f"[OK] Generated: {target_path} (Size: {width}x{height})")


def verify_grayscale(image_path: str):
    """Kiểm tra độ chênh lệch màu để đảm bảo tuyệt đối R == G == B (grayscale monochrome)"""
    img = Image.open(image_path).convert("RGB")
    raw = img.tobytes()
    max_diff = 0
    for i in range(0, len(raw), 3):
        r, g, b = raw[i], raw[i+1], raw[i+2]
        d = max(abs(r - g), abs(r - b), abs(g - b))
        if d > max_diff:
            max_diff = d
            if max_diff > 0:
                break
    print(f"[Check Grayscale] {os.path.basename(image_path)}: max_rgb_diff = {max_diff} (Required: 0)")
    assert max_diff == 0, f"Ảnh {image_path} không thuần Grayscale! max_rgb_diff = {max_diff}"

if __name__ == "__main__":
    generate_diagram_1()
    generate_diagram_2()
    verify_grayscale(os.path.join(IMG_DIR, "1_2_architecture.png"))
    verify_grayscale(os.path.join(IMG_DIR, "1_3_workflow.png"))
    print("\n[SUCCESS] Cả 2 ảnh sơ đồ đã được cập nhật thành công, 100% Monochrome Grayscale!")

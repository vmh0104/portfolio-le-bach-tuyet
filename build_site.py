import os

OUT_DIR = r"d:\Portfolio_1\website"

PROJECTS_META = [
    ("01", "du-an-01.html", "Thao tác cơ bản với tệp tin và thư mục",
     "Chuẩn hóa cây thư mục, quy tắc đặt tên không dấu và thực hành quản lý tệp tin an toàn trên File Explorer."),
    ("02", "du-an-02.html", "Tìm kiếm và đánh giá thông tin học thuật",
     "Kết hợp 6 toán tử tìm kiếm nâng cao và thẩm định 10 nguồn tư liệu ngành Hán Nôm theo chuẩn trích dẫn Harvard."),
    ("03", "du-an-03.html", "Viết Prompt hiệu quả cho các tác vụ học tập",
     "Thử nghiệm 3 tác vụ học tập qua 3 cấp độ Prompt theo khung R-C-T-F trên ChatGPT kèm phân tích cơ chế phản hồi."),
    ("04", "du-an-04.html", "Sử dụng công cụ hợp tác trực tuyến cho dự án nhóm",
     "Phối hợp 4 nền tảng (Trello, Google Docs, Google Drive, Zalo) với quy trình xử lý xung đột và đồng bộ tiến độ."),
    ("05", "du-an-05.html", "Sử dụng AI tạo sinh hỗ trợ sáng tạo nội dung",
     "Dự án đa phương tiện “Chạm vào Di sản Hán Nôm cho Gen Z” kết hợp 3 công cụ AI tạo sinh và biên tập của con người."),
    ("06", "du-an-06.html", "Sử dụng AI có trách nhiệm trong học tập và nghiên cứu",
     "Nghiên cứu chính sách ĐHQGHN, nhật ký sử dụng AI minh bạch chuẩn APA 7th, 6 nguyên tắc cá nhân và Infographic C-K-B-T."),
]


def render_layout(page_title, active_nav, body_html, active_sub=""):
    def nav_cls(key):
        return "nav-link is-active" if active_nav == key else "nav-link"

    dropdown_items = "\n".join(
        f'<li><a href="{href}" class="{"is-active" if active_sub == num else ""}">Dự án {num}: {title}</a></li>'
        for num, href, title, _ in PROJECTS_META
    )

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{page_title} — Digital Portfolio | Lê Bạch Tuyết</title>
  <link rel="icon" type="image/svg+xml" href="assets/site/logo_lbt.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@300;400;500;600&family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="css/style.css" />
</head>
<body>
  <div class="scroll-progress" aria-hidden="true"></div>
  <header class="site-header">
    <div class="container nav-inner">
      <a class="brand" href="index.html">
        <img class="brand-logo" src="assets/site/logo_lbt.svg" alt="" width="34" height="34" />
        <span class="brand-name">Lê Bạch Tuyết</span>
      </a>
      <button type="button" class="nav-toggle" aria-expanded="false" aria-label="Mở menu điều hướng">Menu</button>
      <nav aria-label="Điều hướng chính">
        <ul class="nav-links">
          <li><a class="{nav_cls('home')}" href="index.html">Trang chủ</a></li>
          <li class="nav-dropdown">
            <a class="{nav_cls('projects')} nav-dropdown-toggle" href="du-an.html">
              Dự án <span class="dropdown-caret" aria-hidden="true">▾</span>
            </a>
            <ul class="dropdown-menu">
              {dropdown_items}
            </ul>
          </li>
          <li><a class="{nav_cls('summary')}" href="tong-ket.html">Tổng kết</a></li>
        </ul>
      </nav>
    </div>
  </header>

  <main>
    {body_html}
  </main>

  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-contact">
          <p><strong>Liên hệ:</strong> Lê Bạch Tuyết — Digital Portfolio (VNU1001)</p>
          <p>Email: <a href="mailto:25030599@sv.ussh.edu.vn">25030599@sv.ussh.edu.vn</a></p>
        </div>
        <div class="footer-links">
          <ul class="footer-nav">
            <li><a href="index.html">Trang chủ</a></li>
            <li><a href="du-an.html">Tất cả dự án</a></li>
            <li><a href="tong-ket.html">Tổng kết học phần</a></li>
          </ul>
        </div>
      </div>
    </div>
  </footer>

  <script src="js/main.js"></script>
</body>
</html>
"""


def write_page(filename, html_text):
    path = os.path.join(OUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html_text)


# ==============================================================================
# 1. TRANG CHỦ (index.html)
# ==============================================================================
home_index_items = "\n".join(
    f"""      <a class="home-index-item" href="{href}">
        <span class="home-index-num">{num}</span>
        <div class="home-index-body">
          <h3>{title}</h3>
          <p>{desc}</p>
        </div>
        <span class="home-index-cta">Xem hồ sơ</span>
      </a>"""
    for num, href, title, desc in PROJECTS_META
)

index_body = f"""
<section class="hero">
  <img class="hero-bg" src="assets/site/hero_banner.jpg" alt="Minh họa Di sản số và Trí tuệ nhân tạo" />
  <div class="hero-scrim" aria-hidden="true"></div>
  <div class="container hero-content">
    <div class="hero-kicker"><span class="seal-dot" aria-hidden="true"></span><span>Học phần VNU1001</span><span class="kicker-rule" aria-hidden="true"></span><span>Kì 1 năm 2026–2027</span></div>
    <h1>Digital Portfolio</h1>
    <p class="hero-subtitle">Nhập môn Công nghệ số và Ứng dụng Trí tuệ nhân tạo — Hệ thống hóa 06 kỹ năng số cốt lõi, từ quản trị dữ liệu học thuật đến sáng tạo nội dung và đạo đức AI.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="du-an.html">Khám phá 06 dự án</a>
      <a class="btn btn-ghost" href="tong-ket.html">Đọc bài tổng kết</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2 class="section-heading">Giới thiệu bản thân</h2>
    <div class="profile-grid">
      <div class="portrait-frame">
        <img src="assets/site/avatar.jpg" alt="Ảnh chân dung Lê Bạch Tuyết" />
      </div>
      <dl class="info-list">
        <div class="info-item">
          <dt class="info-label">Họ và tên</dt>
          <dd class="info-value">Lê Bạch Tuyết</dd>
        </div>
        <div class="info-item">
          <dt class="info-label">Mã sinh viên</dt>
          <dd class="info-value">25030599</dd>
        </div>
        <div class="info-item">
          <dt class="info-label">Trường</dt>
          <dd class="info-value">Đại học Khoa Học Xã Hội và Nhân Văn</dd>
        </div>
        <div class="info-item">
          <dt class="info-label">Ngành học</dt>
          <dd class="info-value">Hán Nôm</dd>
        </div>
        <div class="info-item">
          <dt class="info-label">Mã lớp học phần</dt>
          <dd class="info-value">VNU1001 QHX8</dd>
        </div>
        <div class="info-item">
          <dt class="info-label">Email liên hệ</dt>
          <dd class="info-value"><a href="mailto:25030599@sv.ussh.edu.vn">25030599@sv.ussh.edu.vn</a></dd>
        </div>
      </dl>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="editorial-split">
      <div class="editorial-split-head">
        <h2 class="section-heading">Định hướng học tập &amp; phát triển</h2>
        <span class="editorial-rule" aria-hidden="true"></span>
      </div>
      <div class="prose">
        <p>Trong bối cảnh chuyển đổi số và sự phát triển mạnh mẽ của Trí tuệ nhân tạo tạo sinh, tôi hướng tới việc kết hợp nền tảng kiến thức chuyên ngành với tư duy số hiện đại: làm chủ kỹ năng quản trị dữ liệu, tìm kiếm – thẩm định thông tin học thuật, khai thác AI có trách nhiệm và phối hợp hiệu quả trên các nền tảng cộng tác trực tuyến.</p>
        <p>Sử dụng công cụ AI một cách thành thạo, luôn biết kiểm chứng, đối chiếu nguồn để tránh tin giả. Sẵn sàng học hỏi công nghệ mới, không ngại thay đổi.</p>
      </div>
    </div>

    <div class="editorial-split">
      <div class="editorial-split-head">
        <h2 class="section-heading">Mục tiêu của Portfolio</h2>
        <span class="editorial-rule" aria-hidden="true"></span>
      </div>
      <div class="prose">
        <p>Digital Portfolio này được xây dựng nhằm hệ thống hóa toàn bộ 06 kỹ năng số cốt lõi đã thực hành trong học phần <em>Nhập môn Công nghệ số và Ứng dụng Trí tuệ nhân tạo</em>, lưu trữ minh chứng quá trình rèn luyện từ tư duy nền tảng đến sáng tạo nội dung đa phương tiện và giữ gìn liêm chính học thuật.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header-row">
      <h2 class="section-heading">Danh mục 06 dự án thực hành</h2>
      <a class="section-link" href="du-an.html">Xem tổng quan dự án</a>
    </div>
    <div class="home-index-list">
{home_index_items}
    </div>
  </div>
</section>
"""
write_page("index.html", render_layout("Trang chủ", "home", index_body))


# ==============================================================================
# 2. TRANG DỰ ÁN TỔNG QUAN (du-an.html)
# ==============================================================================
jump_links = "\n".join(
    f'      <a class="jump-pill" href="#du-an-{num}">Dự án {num}</a>'
    for num, _, _, _ in PROJECTS_META
)

rows_html = []
for idx, (num, href, title, desc) in enumerate(PROJECTS_META):
    rev_cls = " is-reversed" if idx % 2 == 1 else ""
    rows_html.append(f"""
    <article id="du-an-{num}" class="project-row{rev_cls}">
      <a class="project-thumb-wrap" href="{href}">
        <img src="assets/site/du_an_{num}.jpg" alt="Minh họa Dự án {num}: {title}" />
      </a>
      <div class="project-copy">
        <div class="project-seq">Dự án {num}</div>
        <h2>{title}</h2>
        <p>{desc}</p>
        <a class="btn btn-primary" href="{href}">Xem chi tiết</a>
      </div>
    </article>
    """)

du_an_body = f"""
<section class="page-banner">
  <div class="container">
    <div class="breadcrumb"><a href="index.html">Trang chủ</a> / Dự án</div>
    <h1>Dự án Thực hành — 06 Kỹ năng Số Cốt lõi</h1>
    <p class="page-lead">Tổng hợp 06 nhiệm vụ trọng tâm xuyên suốt học phần VNU1001, kèm đầy đủ minh chứng và tài liệu thực hành.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <nav class="project-jumpbar" aria-label="Điều hướng nhanh 06 dự án">
{jump_links}
    </nav>
    <div class="project-list">
      {"".join(rows_html)}
    </div>
  </div>
</section>
"""
write_page("du-an.html", render_layout("Dự án", "projects", du_an_body))


# ==============================================================================
# Helper for Project Detail Pages (01..06)
# ==============================================================================
def render_project_page(num, title, lead, objective_html, process_html, pdf_file, lesson_html, prev_link, prev_label, next_link, next_label):
    body = f"""
    <section class="page-banner">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Trang chủ</a> / <a href="du-an.html">Dự án</a> / Dự án {num}</div>
        <h1>Dự án {num}: {title}</h1>
        <p class="page-lead">{lead}</p>
      </div>
    </section>

    <section class="section">
      <div class="container detail-layout">
        <aside class="detail-toc" aria-label="Mục lục dự án">
          <div class="toc-title">Mục lục</div>
          <nav class="toc-nav">
            <a href="#muc-tieu" class="is-current">1. Mục tiêu nhiệm vụ</a>
            <a href="#quy-trinh">2. Quy trình &amp; Minh chứng</a>
            <a href="#tai-lieu">3. Tài liệu đối chiếu</a>
            <a href="#bai-hoc">4. Bài học rút ra</a>
          </nav>
          <a class="toc-download" href="pdfs/{pdf_file}?v=2" download>Tải báo cáo PDF</a>
        </aside>

        <div class="detail-main">
          <div id="muc-tieu" class="detail-block prose">
            <h2>1. Mục tiêu nhiệm vụ</h2>
            {objective_html}
          </div>

          <div id="quy-trinh" class="detail-block">
            <h2>2. Quy trình thực hiện &amp; Minh chứng</h2>
            {process_html}
          </div>

          <div id="tai-lieu" class="detail-block">
            <h2>3. Tài liệu đối chiếu</h2>
            <div class="pdf-box">
              <div class="pdf-toolbar">
                <span>Tài liệu: <strong>{pdf_file}</strong></span>
                <div style="display:flex; gap:10px;">
                  <a class="btn btn-ghost" href="pdfs/{pdf_file}?v=2" target="_blank" rel="noopener">Mở tab mới</a>
                  <a class="btn btn-primary" href="pdfs/{pdf_file}?v=2" download>Tải PDF</a>
                </div>
              </div>
              <iframe class="pdf-frame" src="pdfs/{pdf_file}?v=2" title="Báo cáo {title}"></iframe>
            </div>
          </div>

          <div id="bai-hoc" class="detail-block prose">
            <h2>4. Bài học rút ra</h2>
            {lesson_html}
          </div>

          <nav class="page-nav" aria-label="Điều hướng giữa các dự án">
            <a class="btn btn-ghost" href="{prev_link}">{prev_label}</a>
            <a class="btn btn-primary" href="{next_link}">{next_label}</a>
          </nav>
        </div>
      </div>
    </section>
    """
    write_page(f"du-an-{num}.html", render_layout(f"Dự án {num}: {title}", "projects", body, active_sub=num))


# ==============================================================================
# Dự án 01
# ==============================================================================
render_project_page(
    "01",
    "Thao tác cơ bản với tệp tin và thư mục",
    "Nhiệm vụ 1 (Bài 1 — Mục 1.4): Chuẩn hóa cấu trúc thư mục, quy tắc đặt tên tệp và thực hành quản trị tệp an toàn trên File Explorer.",
    "<p>Xây dựng thói quen tổ chức dữ liệu học tập khoa học trên máy tính cá nhân: tách biệt ổ đĩa dữ liệu khỏi ổ hệ thống, thiết lập cây thư mục phân cấp rõ ràng, đặt tên tệp không dấu nhất quán và làm chủ các thao tác tạo, đổi tên, sao chép, di chuyển, xóa và khôi phục tệp.</p>",
    """
    <div class="callout-panel">
      <strong>Quy tắc đặt tên chuẩn hóa:</strong> Không dùng dấu tiếng Việt hay khoảng trắng; sử dụng <code>CamelCase</code> hoặc gạch dưới <code>_</code> theo mẫu <code>[MaMon]_[LoaiTaiLieu]_[TenNoiDung]_[Ngay].[ext]</code> và phân tách phiên bản bằng <code>_v1</code>, <code>_v2</code>, <code>_Final</code>.
    </div>
    <pre class="code-tree">Local Disk (D:)
└── ThucHanh_LeBachTuyet/
    ├── GhiChuQuanTrong.txt        (tạo GhiChu.txt → đổi tên thành GhiChuQuanTrong.txt)
    └── TaiLieu/                   (thư mục con lưu trữ tài liệu chính)
        ├── GhiChuQuanTrong.txt    (bản sao từ Ctrl+C / Ctrl+V → Delete → Restore)
        └── DiChuyen.txt           (di chuyển bằng Ctrl+X / Ctrl+V → xóa vĩnh viễn Shift+Delete)</pre>
    <div class="evidence-grid">
      <figure class="evidence-figure">
        <img src="assets/bai1/p3_img2.jpeg" alt="Tạo thư mục và tệp GhiChu.txt" />
        <figcaption>Hình 1.1: Tạo thư mục thực hành và tệp tin GhiChu.txt trong File Explorer</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai1/p7_img3.png" alt="Sao chép tệp vào thư mục TaiLieu" />
        <figcaption>Hình 1.2: Tạo thư mục con TaiLieu và sao chép tệp GhiChuQuanTrong.txt</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai1/p8_img2.png" alt="Di chuyển tệp DiChuyen.txt" />
        <figcaption>Hình 1.3: Thao tác di chuyển (Cut &amp; Paste) tệp DiChuyen.txt</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai1/p10_img1.jpeg" alt="Khôi phục tệp từ Recycle Bin" />
        <figcaption>Hình 1.4: Kiểm tra và khôi phục tệp từ Recycle Bin (Restore)</figcaption>
      </figure>
    </div>
    """,
    "bao_cao_bai_01.pdf",
    "<p>Tổ chức dữ liệu chuẩn ngay từ đầu giúp tiết kiệm thời gian tìm kiếm tài liệu ôn thi, tránh lỗi mã hóa tên file khi tải lên LMS/Google Drive, và hạn chế rủi ro mất dữ liệu nhờ phân biệt rõ giữa xóa tạm (<code>Delete</code>) và xóa vĩnh viễn (<code>Shift + Delete</code>).</p>",
    "du-an.html", "Quay lại Dự án",
    "du-an-02.html", "Tiếp theo: Dự án 02"
)

# ==============================================================================
# Dự án 02
# ==============================================================================
render_project_page(
    "02",
    "Tìm kiếm và đánh giá thông tin học thuật",
    "Nhiệm vụ 2 (Bài 2 — Mục 2.4): Khảo sát và thẩm định 10 nguồn tài liệu nghiên cứu văn học – lịch sử Việt Nam qua di sản Hán Nôm.",
    "<p>Vận dụng linh hoạt hơn 4 toán tử tìm kiếm nâng cao trên Google Scholar và các cơ sở dữ liệu chuyên ngành để thu thập 10 tài liệu học thuật uy tín (5 bài báo khoa học, 3 sách chuyên khảo, 1 CSDL Viện Hán Nôm, 1 nguồn mở), đánh giá độ tin cậy theo 5 tiêu chí và trích dẫn chuẩn Harvard.</p>",
    """
    <h3>Chiến lược sử dụng 6 toán tử tìm kiếm nâng cao</h3>
    <div class="data-table-wrap">
      <table class="data-table">
        <thead><tr><th>Toán tử</th><th>Câu truy vấn thực tế</th><th>Mục đích lọc kết quả</th></tr></thead>
        <tbody>
          <tr><td><code>""</code></td><td><code>"phê bình văn bản" "Hán Nôm"</code></td><td>Khớp chính xác cụm thuật ngữ chuyên ngành văn bản học.</td></tr>
          <tr><td><code>site:</code></td><td><code>"di sản Hán Nôm" site:vass.gov.vn</code></td><td>Giới hạn trong cổng thông tin Viện Hàn lâm KHXH Việt Nam.</td></tr>
          <tr><td><code>filetype:</code></td><td><code>"chữ Nôm" "phương pháp nghiên cứu" filetype:pdf</code></td><td>Tìm trực tiếp bài báo, luận án bản đầy đủ định dạng PDF.</td></tr>
          <tr><td><code>intitle:</code></td><td><code>intitle:"văn khắc Hán Nôm" Lê Trung hưng</code></td><td>Buộc từ khóa cốt lõi xuất hiện ngay ở tiêu đề công trình.</td></tr>
          <tr><td><code>AND / OR</code></td><td><code>("số hóa" OR "công nghệ số") AND "di sản Hán Nôm"</code></td><td>Mở rộng đồng thời hai hướng tiếp cận số hóa di sản.</td></tr>
          <tr><td><code>-</code></td><td><code>"từ điển chữ Nôm" -site:blogspot.com</code></td><td>Loại trừ blog cá nhân thiếu kiểm duyệt học thuật.</td></tr>
        </tbody>
      </table>
    </div>
    <h3>Tổng hợp xếp hạng độ tin cậy 10 nguồn (Tiêu biểu)</h3>
    <div class="data-table-wrap">
      <table class="data-table">
        <thead><tr><th>STT</th><th>Tài liệu &amp; Tác giả</th><th>Loại nguồn</th><th>Đánh giá</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>Vấn đề phê bình văn bản trong nghiên cứu văn học Hán Nôm (Trịnh Khắc Thẩm, 2018)</td><td>Tạp chí Hán Nôm</td><td>Rất cao (5/5)</td></tr>
          <tr><td>2</td><td>Chữ Nôm và các phương pháp nghiên cứu chữ Nôm (Nguyễn Tuấn Cường, 2020)</td><td>Tạp chí Ngôn ngữ học</td><td>Rất cao (5/5)</td></tr>
          <tr><td>3</td><td>Khảo sát văn khắc Hán Nôm thời Lê Trung hưng (Nguyễn Sử, 2021)</td><td>Tạp chí KHXH VN</td><td>Rất cao (5/5)</td></tr>
          <tr><td>4–5</td><td>Ứng dụng công nghệ số bảo tồn di sản (Lâm Thị Mỹ Sửu, 2019) &amp; Ngữ nghĩa từ Hán Việt (Lê Văn Tấn, 2022)</td><td>Bài báo khoa học</td><td>Cao (4.5/5)</td></tr>
          <tr><td>6–8</td><td>Địa chí văn hóa Hán Nôm (Phan Huy Lê, 2012); Thư mục đề yếu (Trần Nghĩa, 2002); Chữ Nôm (Đào Duy Anh, 2005)</td><td>Sách chuyên khảo</td><td>Rất cao (5/5)</td></tr>
          <tr><td>9–10</td><td>Thư viện số Viện Hán Nôm (2023) &amp; Từ điển Nom Foundation (2020)</td><td>CSDL &amp; Nguồn mở</td><td>4/5 – 5/5</td></tr>
        </tbody>
      </table>
    </div>
    """,
    "bai_02.pdf",
    "<p>Trong nghiên cứu ngành Hán Nôm, nguồn mở trực tuyến chỉ đóng vai trò tra cứu nhanh ban đầu; mọi kết luận học thuật cần được đối chiếu chéo với nguồn sơ cấp từ Viện Nghiên cứu Hán Nôm và các bài báo phản biện ngang hàng.</p>",
    "du-an-01.html", "Trước: Dự án 01",
    "du-an-03.html", "Tiếp theo: Dự án 03"
)

# ==============================================================================
# Dự án 03
# ==============================================================================
render_project_page(
    "03",
    "Viết Prompt hiệu quả cho các tác vụ học tập",
    "Nhiệm vụ 3 (Bài 3 — Mục 3.4): Khảo sát sự thay đổi chất lượng câu trả lời của ChatGPT qua 3 cấp độ Prompt theo khung R-C-T-F.",
    "<p>Thiết kế, thử nghiệm và so sánh hiệu quả của 3 cấp độ câu lệnh (Cơ bản → Cải tiến → Nâng cao) trên 3 tác vụ học tập phổ biến: tóm tắt bài báo khoa học, giải thích khái niệm Mạng thần kinh nhân tạo (ANN), và tạo bộ câu hỏi ôn tập theo thang tư duy Bloom.</p>",
    """
    <div class="callout-panel">
      <strong>Khung kỹ thuật R-C-T-F áp dụng:</strong> <strong>Role</strong> (đóng vai giảng viên/nhà nghiên cứu) + <strong>Context</strong> (đối tượng sinh viên không chuyên) + <strong>Task</strong> (chia bước theo cấu trúc) + <strong>Format</strong> (giới hạn số từ, phân tầng Bloom, kèm đáp án).
    </div>
    <div class="data-table-wrap">
      <table class="data-table">
        <thead><tr><th>Tác vụ</th><th>Prompt Cơ bản</th><th>Prompt Nâng cao (R-C-T-F)</th><th>Cải thiện đầu ra</th></tr></thead>
        <tbody>
          <tr><td>Tóm tắt tài liệu</td><td>“Hãy tóm tắt bài báo khoa học về AI sau đây.”</td><td>Đóng vai nhà nghiên cứu, tóm tắt theo 3 phần (Mục tiêu – Phương pháp – Kết quả), &lt;200 từ.</td><td>Mạch lạc, giữ nguyên trọng tâm nghiên cứu thay vì viết dàn trải.</td></tr>
          <tr><td>Giải thích ANN</td><td>“Hãy giải thích khái niệm mạng thần kinh nhân tạo ANN.”</td><td>Đóng vai giảng viên, giải thích cho sinh viên không chuyên: Định nghĩa – Ví dụ – Hiểu lầm thường gặp.</td><td>Dễ hiểu, có liên hệ thực tế và chủ động chỉ ra lỗi sai phổ biến.</td></tr>
          <tr><td>Câu hỏi ôn tập</td><td>“Hãy tạo câu hỏi ôn tập về chủ đề Marketing.”</td><td>Đóng vai giáo viên đại học, tạo 5 trắc nghiệm (có đáp án) + 5 tự luận theo mức Nhận biết – Thông hiểu – Vận dụng.</td><td>Phân hóa rõ độ khó, dùng được ngay để tự kiểm tra kiến thức.</td></tr>
        </tbody>
      </table>
    </div>
    <div class="evidence-grid">
      <figure class="evidence-figure">
        <img src="assets/bai3/p4_img1.png" alt="Thử nghiệm Prompt trên ChatGPT 1" />
        <figcaption>Hình 3.1: Minh chứng đối chiếu kết quả Prompt Cơ bản và Nâng cao trên ChatGPT</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai3/p5_img1.png" alt="Thử nghiệm Prompt trên ChatGPT 2" />
        <figcaption>Hình 3.2: Minh chứng đầu ra có cấu trúc của Prompt Nâng cao</figcaption>
      </figure>
    </div>
    """,
    "bai_03.pdf",
    "<p>Khi xác định rõ vai trò và bối cảnh, mô hình ngôn ngữ thu hẹp không gian xác suất về đúng văn phong hàn lâm hoặc sư phạm mong muốn, giảm hẳn tình trạng trả lời chung chung và giúp sinh viên kiểm soát được độ sâu kiến thức.</p>",
    "du-an-02.html", "Trước: Dự án 02",
    "du-an-04.html", "Tiếp theo: Dự án 04"
)

# ==============================================================================
# Dự án 04
# ==============================================================================
render_project_page(
    "04",
    "Sử dụng công cụ hợp tác trực tuyến cho dự án nhóm",
    "Nhiệm vụ 4 (Bài 4 — Mục 4.4): Phối hợp Trello, Google Docs, Google Drive và Zalo trong dự án Workshop cho sinh viên năm nhất.",
    "<p>Thiết lập hệ sinh thái 4 công cụ cộng tác trực tuyến đồng bộ tài khoản cá nhân để điều phối tiến độ, soạn thảo kịch bản theo thời gian thực, phân quyền lưu trữ và xử lý các xung đột phát sinh trong quá trình làm việc nhóm từ xa.</p>",
    """
    <div class="data-table-wrap">
      <table class="data-table">
        <thead><tr><th>Công cụ</th><th>Tính năng nâng cao đã dùng</th><th>Giải pháp xử lý thách thức thực tế</th></tr></thead>
        <tbody>
          <tr><td><strong>Trello</strong></td><td>Power-Up Google Drive, Labels, Checklist, Assignee, Due Date.</td><td>Gắn bình luận chi tiết vào từng thẻ việc để không bị trôi thông tin như trên chat.</td></tr>
          <tr><td><strong>Google Docs</strong></td><td><code>Suggesting mode</code>, <code>Comment</code> gắn thẻ, <code>Version History</code>.</td><td>Áp dụng quy tắc “Vùng làm việc” phân cách bằng đường kẻ ngang để tránh xóa nhầm đoạn văn của nhau.</td></tr>
          <tr><td><strong>Google Drive</strong></td><td>Cây thư mục 3 cấp, phân quyền <code>Editor</code> / <code>Viewer</code>.</td><td>Đặt tên chuẩn <code>[Ngày]_[Nội dung]_[Phiên bản]_[Tên]</code> để tránh thất lạc bản chốt.</td></tr>
          <tr><td><strong>Zalo</strong></td><td>Ghim thông báo chốt, phân luồng giao tiếp.</td><td>Chỉ dùng cho thông báo nhanh (&gt;10 lượt/tuần), mọi tài liệu chốt đều ghim đầu nhóm.</td></tr>
        </tbody>
      </table>
    </div>
    <div class="evidence-grid">
      <figure class="evidence-figure">
        <img src="assets/bai4/p1_img1.png" alt="Hồ sơ cá nhân Trello và Drive" />
        <figcaption>Hình 4.1: Đồng bộ tên thật và ảnh đại diện trên Trello và Google Drive</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai4/p2_img1.png" alt="Tích hợp Google Drive Power-Up trên Trello" />
        <figcaption>Hình 4.2: Gắn Label và tích hợp đính kèm tài liệu Google Drive trong thẻ Trello</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai4/p2_img2.png" alt="Bảng Kanban Trello" />
        <figcaption>Hình 4.3: Theo dõi tiến độ nhóm qua bảng Kanban (To-Do / Doing / Done)</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai4/p2_img3.png" alt="Chi tiết thẻ tác vụ cá nhân" />
        <figcaption>Hình 4.4: Quản lý checklist và hạn chót trên thẻ tác vụ được giao</figcaption>
      </figure>
    </div>
    """,
    "bai_04.pdf",
    "<p>Công cụ chỉ phát huy hiệu quả khi đi kèm kỷ luật quy trình: quy tắc Vùng làm việc + <code>Suggesting mode</code> loại bỏ xung đột soạn thảo, còn tích hợp Trello Power-Up giúp duy trì thói quen cập nhật tiến độ 5 phút đầu và cuối mỗi ngày.</p>",
    "du-an-03.html", "Trước: Dự án 03",
    "du-an-05.html", "Tiếp theo: Dự án 05"
)

# ==============================================================================
# Dự án 05
# ==============================================================================
render_project_page(
    "05",
    "Sử dụng AI tạo sinh hỗ trợ sáng tạo nội dung",
    "Nhiệm vụ 5 (Bài 5 — Mục 5.4): Sản phẩm đa phương tiện “Chạm vào Di sản Hán Nôm: Khi bia đá cổ bước lên màn hình số”.",
    "<p>Kết hợp ít nhất 3 công cụ AI tạo sinh (Google Gemini cho kịch bản văn bản, AI Image Generator cho bộ 3 tranh minh họa đồng bộ bảng màu, và Canva AI cho bố cục trình bày) nhằm lan tỏa giá trị di sản Hán Nôm Việt Nam tới thế hệ Gen Z.</p>",
    """
    <div class="callout-panel">
      <strong>Đóng góp biên tập của con người:</strong> Từ bản nháp AI còn chung chung và sáo rỗng, tôi chủ động loại bỏ tính từ dư thừa, bổ sung thuật ngữ chuyên ngành chính xác (<em>văn khắc bia đá, mộc bản, công nghệ OCR chữ Nôm, Thư viện số Viện Hán Nôm</em>) và tinh chỉnh mô tả văn hóa Việt (rùa đội bia, ấn triện, hoa sen) trong prompt hình ảnh.
    </div>
    <div class="evidence-grid">
      <figure class="evidence-figure is-full">
        <img src="assets/bai5/han_nom_hero.jpg" alt="Mộc bản cổ và dòng chảy dữ liệu số" />
        <figcaption>Sản phẩm 5.1: Tranh minh họa chủ đề “Mộc bản cổ &amp; Dòng chảy dữ liệu số”</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai5/han_nom_digitization.jpg" alt="Sinh viên số hóa bia đá bằng OCR" />
        <figcaption>Sản phẩm 5.2: Ứng dụng OCR và quét 3D phục dựng văn khắc bia đá cổ</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai5/han_nom_genz_showcase.jpg" alt="Giao diện bảo tàng số cho Gen Z" />
        <figcaption>Sản phẩm 5.3: Trải nghiệm bảo tàng số tương tác dành cho thế hệ Gen Z</figcaption>
      </figure>
    </div>
    """,
    "bai_05.pdf",
    "<p>AI tạo sinh giúp tăng tốc khâu phác thảo ý tưởng và sản xuất thị giác, nhưng chiều sâu học thuật và tính chuẩn xác văn hóa luôn phụ thuộc vào tri thức nền tảng và sự kiểm duyệt của con người.</p>",
    "du-an-04.html", "Trước: Dự án 04",
    "du-an-06.html", "Tiếp theo: Dự án 06"
)

# ==============================================================================
# Dự án 06
# ==============================================================================
render_project_page(
    "06",
    "Sử dụng AI có trách nhiệm trong học tập và nghiên cứu",
    "Nhiệm vụ 6 (Bài 6 — Mục 6.4): Nghiên cứu chính sách ĐHQGHN, thực hành minh bạch chuẩn APA 7th, 6 nguyên tắc cá nhân và Infographic C-K-B-T.",
    "<p>Tìm hiểu quy chế liêm chính học thuật về AI tại ĐHQGHN, thực hành một nhiệm vụ môn Chủ nghĩa xã hội khoa học có ghi nhật ký prompt – kiểm chứng – biên tập – trích dẫn APA 7th, phân tích 3 vấn đề đạo đức cốt lõi và thiết kế Infographic chuẩn mực.</p>",
    """
    <div class="callout-panel">
      <strong>Bộ 6 Nguyên tắc Cá nhân:</strong> (1) Chủ thể tư duy (Human-in-the-loop) · (2) Kiểm chứng đa chiều với giáo trình gốc · (3) Minh bạch và trích dẫn chuẩn APA 7th · (4) Không sao chép nguyên văn · (5) Bảo vệ dữ liệu mật &amp; bản quyền · (6) Học tập bền vững, dùng AI để phản biện ngược.
    </div>
    <div class="evidence-grid">
      <figure class="evidence-figure is-full is-infographic">
        <img src="assets/bai6/infographic_ai_co_trach_nhiem.jpg" alt="Infographic Sử dụng AI có trách nhiệm trong học thuật" />
        <figcaption>Hình 6.1: Infographic Quy trình 4 bước C – K – B – T &amp; Chuẩn mực Nên làm / Không nên làm (Nhấp vào ảnh để phóng to)</figcaption>
      </figure>
    </div>
    """,
    "bai_06.pdf",
    "<p>Ranh giới giữa hỗ trợ hợp lý và gian lận nằm ở việc ai là chủ thể tư duy. Tuân thủ mô hình 4 bước <strong>C – K – B – T</strong> (<em>Chủ động – Kiểm chứng – Biên tập – Trích dẫn</em>) giúp sinh viên tận dụng sức mạnh AI mà vẫn giữ trọn giá trị tri thức thực chất.</p>",
    "du-an-05.html", "Trước: Dự án 05",
    "tong-ket.html", "Tiếp theo: Tổng kết"
)


# ==============================================================================
# 3. TRANG TỔNG KẾT (tong-ket.html)
# ==============================================================================
tong_ket_body = """
<section class="page-banner">
  <div class="container">
    <div class="breadcrumb"><a href="index.html">Trang chủ</a> / Tổng kết</div>
    <h1>Tổng kết — Hành trình Số hóa &amp; Tư duy AI</h1>
    <p class="page-lead">Nhìn lại chặng đường rèn luyện 06 kỹ năng số cốt lõi, những thử thách đã vượt qua và định hướng ứng dụng trong tương lai.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="epilogue-list">
      <article class="epilogue-item">
        <div class="epilogue-num" aria-hidden="true">I</div>
        <div class="epilogue-body">
          <h2>1. Nhìn lại hành trình học phần</h2>
          <p>Từ những thao tác tổ chức tệp tin cơ bản ở tuần đầu tiên đến khi làm chủ kỹ thuật Prompting, hợp tác nhóm đa nền tảng, sáng tạo nội dung đa phương tiện và xác lập chuẩn mực đạo đức AI ở tuần cuối, học phần VNU1001 đã giúp tôi xây dựng nền tảng năng lực số toàn diện cho bậc đại học.</p>
        </div>
      </article>
      <article class="epilogue-item">
        <div class="epilogue-num" aria-hidden="true">II</div>
        <div class="epilogue-body">
          <h2>2. Kỹ năng cốt lõi &amp; Khó khăn đã vượt qua</h2>
          <p>Tôi đã khắc phục thói quen lưu file rời rạc bằng quy ước đặt tên chuẩn, thay thế việc tìm kiếm cảm tính bằng 6 toán tử nâng cao, vượt qua kết quả AI sáo rỗng nhờ khung R-C-T-F và xử lý triệt để xung đột Google Docs bằng quy tắc Vùng làm việc cùng Suggesting mode.</p>
        </div>
      </article>
      <article class="epilogue-item">
        <div class="epilogue-num" aria-hidden="true">III</div>
        <div class="epilogue-body">
          <h2>3. Góc nhìn về AI có trách nhiệm</h2>
          <p>AI là công cụ khuếch đại năng lực chứ không thể thay thế tư duy phản biện của con người. Quy trình 4 bước C – K – B – T (Chủ động – Kiểm chứng – Biên tập – Trích dẫn) là kim chỉ nam giúp tôi khai thác công nghệ hiệu quả mà vẫn giữ vững liêm chính học thuật.</p>
        </div>
      </article>
      <article class="epilogue-item">
        <div class="epilogue-num" aria-hidden="true">IV</div>
        <div class="epilogue-body">
          <h2>4. Định hướng ứng dụng tương lai</h2>
          <p>Tiếp tục ứng dụng hệ sinh thái công cụ số và AI vào việc đọc hiểu, nghiên cứu, số hóa và lan tỏa tri thức chuyên ngành trong các học phần chuyên sâu, khóa luận và các dự án cộng đồng sắp tới.</p>
        </div>
      </article>
    </div>

    <div class="seal-signoff">
      <img src="assets/site/logo_lbt.svg" alt="Ấn triện Lê Bạch Tuyết" width="60" height="60" />
      <div>
        <strong>Lê Bạch Tuyết (MSV: 25030599)</strong><br />
        <span class="seal-signoff-meta">Hoàn thành Digital Portfolio — Học phần VNU1001 (Kì 1 năm 2026–2027)</span>
      </div>
    </div>

    <nav class="page-nav" aria-label="Điều hướng cuối trang">
      <a class="btn btn-ghost" href="du-an-06.html">Trước: Dự án 06</a>
      <a class="btn btn-primary" href="index.html">Về Trang chủ</a>
    </nav>
  </div>
</section>
"""
write_page("tong-ket.html", render_layout("Tổng kết", "summary", tong_ket_body))

print("Successfully built all 9 HTML pages in d:\\Portfolio_1\\website\\")

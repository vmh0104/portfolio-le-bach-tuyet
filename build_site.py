import os

OUT_DIR = r"d:\Portfolio_1\website"

PROJECTS_META = [
    ("01", "du-an-01.html", "Thao tác cơ bản với tệp tin và thư mục",
     "Chuẩn hóa cây thư mục, quy tắc đặt tên không dấu và thực hành quản lý tệp tin an toàn trên File Explorer."),
    ("02", "du-an-02.html", "Tìm kiếm và đánh giá thông tin học thuật",
     "Khảo sát nguồn tài liệu Hán Nôm giai đoạn Lê Trung hưng – thế kỷ XVIII tại Bắc Bộ với nhật ký 4 nhóm nguồn, 6 toán tử và đánh giá hạn chế phương pháp."),
    ("03", "du-an-03.html", "Viết Prompt hiệu quả cho các tác vụ học tập",
     "Thử nghiệm 3 tác vụ học tập qua 3 cấp độ Prompt theo khung R-C-T-F trên ChatGPT, phân tích nâng độ khó câu hỏi Marketing và đối chiếu 7 ảnh minh chứng theo từng mức."),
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
  <link rel="stylesheet" href="css/style.css?v=11" />
</head>
<body>
  <div class="scroll-progress" aria-hidden="true"></div>
  <canvas class="gold-dust-canvas" aria-hidden="true"></canvas>
  <header class="site-header">
    <div class="container nav-inner">
      <a class="brand" href="index.html">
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

  <script src="js/main.js?v=8"></script>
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
index_body = """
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
"""
write_page("index.html", render_layout("Trang chủ", "home", index_body))


# ==============================================================================
# 2. TRANG DỰ ÁN TỔNG QUAN (du-an.html)
# ==============================================================================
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
          <a class="toc-download" href="pdfs/{pdf_file}?v=8" download>Tải báo cáo PDF</a>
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
                  <a class="btn btn-ghost" href="pdfs/{pdf_file}?v=8" target="_blank" rel="noopener">Mở tab mới</a>
                  <a class="btn btn-primary" href="pdfs/{pdf_file}?v=8" download>Tải PDF</a>
                </div>
              </div>
              <iframe class="pdf-frame" src="pdfs/{pdf_file}?v=8" title="Báo cáo {title}"></iframe>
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
        <img src="assets/bai1/p3_img3.jpeg" alt="Tạo tệp văn bản GhiChu.txt trước khi đổi tên" />
        <figcaption>Hình 1.1: Tạo tệp văn bản GhiChu.txt (Text Document) ngay sau khi tạo và trước khi đổi tên</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai1/p6_img2.jpeg" alt="Đổi tên GhiChuQuanTrong.txt và sao chép" />
        <figcaption>Hình 1.2: Đổi tên thành GhiChuQuanTrong.txt, tạo thư mục con TaiLieu và chọn Copy</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai1/p8_img1.jpeg" alt="Sao chép tệp vào thư mục TaiLieu" />
        <figcaption>Hình 1.3: Kết quả dán bản sao tệp văn bản GhiChuQuanTrong.txt vào thư mục TaiLieu</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai1/b1_dichuyen_pasted.png" alt="Di chuyển tệp văn bản DiChuyen.txt vào TaiLieu" />
        <figcaption>Hình 1.4: Tạo và di chuyển (Cut &amp; Paste) tệp văn bản DiChuyen.txt (Text Document) vào TaiLieu</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai1/b1_dichuyen_shift_delete.png" alt="Xóa vĩnh viễn tệp văn bản DiChuyen.txt" />
        <figcaption>Hình 1.5: Xóa vĩnh viễn (Shift + Delete) tệp văn bản DiChuyen.txt với hộp thoại xác nhận Delete File</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai1/p11_img1.jpeg" alt="Khôi phục tệp từ Recycle Bin" />
        <figcaption>Hình 1.6: Kiểm tra và khôi phục (Restore) tệp văn bản GhiChuQuanTrong.txt từ Recycle Bin</figcaption>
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
    "Nhiệm vụ 2 (Bài 2 — Mục 2.4): Khảo sát và đánh giá nguồn tài liệu nghiên cứu văn học – lịch sử Việt Nam qua di sản Hán Nôm giai đoạn Lê Trung hưng – thế kỷ XVIII tại Bắc Bộ trong bối cảnh chuyển đổi số.",
    """
    <p>Báo cáo khoanh vùng rõ đối tượng khảo sát là <strong>văn bản Hán Nôm chữ viết</strong> (thư tịch văn học – chính sử, văn khắc bia đá) và <strong>hệ thống chữ Nôm – từ vựng Hán Việt</strong> trong giai đoạn <strong>Lê Trung hưng – thế kỷ XVIII tại vùng châu thổ Bắc Bộ</strong>, đặt trong bối cảnh chuyển đổi số và bảo tồn di sản hiện nay (2002–2023).</p>
    <div class="callout-panel">
      <strong>Hai câu hỏi nghiên cứu định hướng (RQ1 &amp; RQ2):</strong><br/>
      • <strong>RQ1 (Phương pháp &amp; Hạn chế):</strong> Những phương pháp nào (phê bình văn bản, điền dã văn khắc, ngôn ngữ học so sánh, ứng dụng công nghệ số) đang được dùng và có hạn chế gì khi nghiên cứu văn học – lịch sử Việt Nam qua di sản Hán Nôm giai đoạn Lê Trung hưng – thế kỷ XVIII ở Bắc Bộ?<br/>
      • <strong>RQ2 (Độ tin cậy &amp; Mức độ phù hợp):</strong> 10 nguồn tài liệu thuộc 4 nhóm (5 bài báo khoa học, 3 sách chuyên khảo, 1 CSDL số, 1 nguồn mở) đạt độ tin cậy và mức độ còn phù hợp ra sao với câu hỏi nghiên cứu trong bối cảnh số hóa hiện nay?
    </div>
    """,
    """
    <h3>Nhật ký tìm kiếm theo 4 nhóm nguồn (Nơi tìm – Từ khóa – Tài liệu tìm được)</h3>
    <div class="data-table-wrap">
      <table class="data-table">
        <thead><tr><th>Nhóm nguồn &amp; Nơi tìm kiếm</th><th>Từ khóa &amp; Chuỗi truy vấn (6 toán tử)</th><th>Tài liệu tìm được (STT)</th></tr></thead>
        <tbody>
          <tr>
            <td><strong>Nhóm 1: Tạp chí khoa học</strong><br/>Google Scholar, VASS (<code>vass.gov.vn</code>), VJOL</td>
            <td><code>"phê bình văn bản" "Hán Nôm" filetype:pdf</code>; <code>"chữ Nôm" "phương pháp nghiên cứu" filetype:pdf</code>; <code>intitle:"văn khắc Hán Nôm" "Lê Trung hưng"</code>; <code>("số hóa" OR "công nghệ số") AND "di sản Hán Nôm"</code>; <code>"từ Hán Việt" "văn bản Hán Nôm" "thế kỷ XVIII"</code></td>
            <td><strong>5 bài báo khoa học:</strong> <code>[1]</code> Thẩm (2018), <code>[2]</code> Cường (2020), <code>[3]</code> Sử (2021), <code>[4]</code> Sửu (2019), <code>[5]</code> Tấn (2022)</td>
          </tr>
          <tr>
            <td><strong>Nhóm 2: Sách chuyên khảo</strong><br/>OPAC Thư viện Quốc gia (<code>nlv.gov.vn</code>), VNU-LIC</td>
            <td><code>"Địa chí văn hóa Hán Nôm Việt Nam" "Phan Huy Lê"</code>; <code>"Di sản Hán Nôm Việt Nam" "Thư mục đề yếu"</code>; <code>"Chữ Nôm" "Nguồn gốc" "Cấu tạo" "Đào Duy Anh"</code></td>
            <td><strong>3 sách chuyên khảo:</strong> <code>[6]</code> Phan Huy Lê (2012), <code>[7]</code> Trần Nghĩa &amp; Viện Hán Nôm (2002), <code>[8]</code> Đào Duy Anh (2005)</td>
          </tr>
          <tr>
            <td><strong>Nhóm 3: CSDL học thuật sơ cấp</strong><br/>Cổng Viện Nghiên cứu Hán Nôm (<code>vass.gov.vn</code>)</td>
            <td><code>"Thư viện số" "Văn bản Hán Nôm" site:vass.gov.vn</code>; <code>"di sản Hán Nôm" site:hannom.vass.gov.vn</code></td>
            <td><strong>1 CSDL học thuật:</strong> <code>[9]</code> Thư viện số Văn bản Hán Nôm Việt Nam (2023)</td>
          </tr>
          <tr>
            <td><strong>Nhóm 4: Nguồn mở Internet</strong><br/>Google Search (lọc loại trừ) &amp; <code>nomfoundation.org</code></td>
            <td><code>"từ điển chữ Nôm" -site:blogspot.com -quảng_cáo</code>; <code>"Nom Foundation" site:nomfoundation.org</code></td>
            <td><strong>1 nguồn mở uy tín:</strong> <code>[10]</code> Tra cứu Từ điển chữ Nôm trực tuyến (2020)</td>
          </tr>
        </tbody>
      </table>
    </div>
    <h3>Đánh giá 10 nguồn: Độ tin cậy, Hạn chế phương pháp &amp; Mức độ phù hợp RQ1/RQ2</h3>
    <div class="data-table-wrap">
      <table class="data-table">
        <thead><tr><th>STT</th><th>Tài liệu &amp; Loại nguồn</th><th>Hạn chế phương pháp &amp; phạm vi</th><th>Mức độ phù hợp RQ1/RQ2 &amp; Xếp hạng</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>Vấn đề phê bình văn bản trong nghiên cứu văn học Hán Nôm (Trịnh Khắc Thẩm, 2018) — <em>Bài báo: Tạp chí Hán Nôm</em></td><td>Phê bình văn bản định tính thủ công, phụ thuộc kinh nghiệm cá nhân; chưa tích hợp so sánh định lượng số.</td><td><strong>Rất phù hợp (Trực tiếp RQ1)</strong> — 5/5</td></tr>
          <tr><td>2</td><td>Chữ Nôm và các phương pháp nghiên cứu chữ Nôm (Nguyễn Tuấn Cường, 2020) — <em>Bài báo: Tạp chí Ngôn ngữ học</em></td><td>Tổng quan diện rộng nhiều thời kỳ; chưa đi sâu trường hợp thực nghiệm riêng giai đoạn Lê Trung hưng – TK XVIII.</td><td><strong>Phù hợp cao (RQ1 &amp; RQ2)</strong> — 5/5</td></tr>
          <tr><td>3</td><td>Khảo sát văn khắc Hán Nôm thời Lê Trung hưng tại Bắc Bộ (Nguyễn Sử, 2021) — <em>Bài báo: Tạp chí KHXH VN</em></td><td>Điền dã – dập thác bản phụ thuộc tình trạng bảo tồn vật lý của bia đá (mờ, vỡ) và giới hạn vùng Bắc Bộ.</td><td><strong>Rất phù hợp (Trực tiếp RQ1 &amp; RQ2)</strong> — 5/5</td></tr>
          <tr><td>4</td><td>Ứng dụng công nghệ số bảo tồn di sản Hán Nôm (Lâm Thị Mỹ Sửu, 2019) — <em>Bài báo: Tạp chí Di sản Văn hóa</em></td><td>Thiên về mô tả mô hình; thiếu thực nghiệm dài hạn về tỷ lệ nhận dạng OCR/AI và công nghệ 2019 đã chậm hơn AI hiện nay.</td><td><strong>Phù hợp khá (RQ2 — cần cập nhật)</strong> — 4.5/5</td></tr>
          <tr><td>5</td><td>So sánh ngữ nghĩa từ Hán Việt trong văn bản Hán Nôm TK XVIII (Lê Văn Tấn, 2022) — <em>Bài báo: Tạp chí Từ điển học &amp; BKT</em></td><td>Ngữ liệu thiên về chính sử và văn bản bác học thế kỷ XVIII, chưa bao quát văn khắc làng xã / văn bản dân gian.</td><td><strong>Rất phù hợp (Trực tiếp RQ1)</strong> — 4.5/5</td></tr>
          <tr><td>6</td><td>Địa chí văn hóa Hán Nôm Việt Nam (Phan Huy Lê chủ biên, 2012) — <em>Sách chuyên khảo: NXB Thế giới</em></td><td>Biên soạn tập thể nên độ sâu không đồng đều; dữ liệu dừng ở mốc 2012, chưa cập nhật phát hiện/số hóa mới.</td><td><strong>Phù hợp bối cảnh nền (RQ1)</strong> — 4.5/5</td></tr>
          <tr><td>7</td><td>Di sản Hán Nôm Việt Nam - Thư mục đề yếu (Trần Nghĩa &amp; Viện Hán Nôm, 2002) — <em>Sách chuyên khảo: NXB KHXH</em></td><td>Thư mục học truyền thống chỉ có đề yếu và ký hiệu kho (không có toàn văn), chốt danh mục năm 2002.</td><td><strong>Phù hợp công cụ định vị (RQ2)</strong> — 5/5</td></tr>
          <tr><td>8</td><td>Chữ Nôm: Nguồn gốc - Cấu tạo - Diễn biến (Đào Duy Anh, 2005) — <em>Sách chuyên khảo: NXB Giáo dục</em></td><td>Ngữ văn học lịch sử kinh điển; chưa cập nhật kết quả tái lập âm cổ mới và kho ngữ liệu điện tử.</td><td><strong>Phù hợp lý luận nền (RQ1)</strong> — 4.5/5</td></tr>
          <tr><td>9</td><td>Thư viện số Văn bản Hán Nôm Việt Nam (Viện Nghiên cứu Hán Nôm, 2023) — <em>CSDL Học thuật (VASS)</em></td><td>Chất lượng ảnh scan chưa đồng đều, hạn chế tìm kiếm toàn văn (full-text) và giới hạn quyền truy cập một số tư liệu.</td><td><strong>Rất phù hợp (Sơ cấp lõi RQ1 &amp; RQ2)</strong> — 5/5</td></tr>
          <tr><td>10</td><td>Tra cứu Từ điển chữ Nôm trực tuyến (Nom Foundation, 2020) — <em>Nguồn mở Internet</em></td><td>Dữ liệu thứ cấp/cộng đồng, thiếu văn cảnh lịch sử cho dị thể chữ Nôm hiếm gặp thế kỷ XVIII.</td><td><strong>Phù hợp tra cứu bổ trợ (RQ2)</strong> — 4/5</td></tr>
        </tbody>
      </table>
    </div>
    """,
    "bai_02.pdf",
    "<p>Việc khoanh vùng rõ nhóm tư liệu (thư tịch và văn khắc), giai đoạn (Lê Trung hưng – thế kỷ XVIII tại Bắc Bộ) và bối cảnh chuyển đổi số giúp lọc đúng trọng tâm từ khóa theo từng kho nguồn. Quan trọng hơn, đánh giá nguồn không dừng ở uy tín tác giả hay tạp chí mà phải chỉ ra hạn chế phương pháp của từng công trình và phân tầng kết hợp (tầng lõi sơ cấp – tầng phương pháp/số hóa – tầng nền tảng bổ trợ) để trả lời trọn vẹn câu hỏi nghiên cứu.</p>",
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
          <tr><td>Giải thích ANN</td><td>“Hãy giải thích khái niệm mạng thần kinh nhân tạo ANN.” <em>(Hình 3.1)</em></td><td>Đóng vai giảng viên, giải thích cho sinh viên không chuyên: Định nghĩa – Ví dụ – Hiểu lầm thường gặp. <em>(Hình 3.2–3.4)</em></td><td>Dễ hiểu, có liên hệ thực tế và chủ động chỉ ra lỗi sai phổ biến.</td></tr>
          <tr><td>Câu hỏi ôn tập</td><td>“Hãy tạo câu hỏi ôn tập về chủ đề Marketing.” <em>(Hình 3.5)</em></td><td>Đóng vai giáo viên đại học, tạo 5 trắc nghiệm (có đáp án) + 5 tự luận theo mức Nhận biết – Thông hiểu – Vận dụng. <em>(Hình 3.6–3.7)</em></td><td>Phân hóa rõ độ khó, dùng được ngay để tự kiểm tra kiến thức.</td></tr>
        </tbody>
      </table>
    </div>
    <h3>Phân tích cụ thể 01 câu hỏi ôn tập Marketing được cải thiện độ khó</h3>
    <div class="data-table-wrap">
      <table class="data-table">
        <thead><tr><th>Cấp độ Prompt</th><th>Mức độ Bloom</th><th>Câu hỏi thực tế ChatGPT tạo ra</th><th>Phân tích cải thiện độ khó &amp; Đáp án</th></tr></thead>
        <tbody>
          <tr><td><strong>Mức 1: Cơ bản</strong><br/><em>(Hình 3.5)</em></td><td>Nhận biết đơn thuần</td><td><em>Trắc nghiệm (1/10): “Marketing được hiểu chính xác nhất là gì? (A. Sản xuất / B. Tạo ra, truyền thông và cung cấp giá trị cho khách hàng / C. Nghiên cứu đối thủ / D. Quảng cáo và bán hàng)”</em></td><td>Chỉ kiểm tra trí nhớ định nghĩa ở dạng trắc nghiệm đơn lẻ; toàn bộ 10 câu đều là trắc nghiệm, chưa có câu hỏi mở.</td></tr>
          <tr><td><strong>Mức 2: Cải tiến</strong><br/><em>(Hình 3.6)</em></td><td>Thông hiểu cơ bản</td><td><em>Tự luận (Câu 7): “Trình bày khái niệm Marketing và phân tích vai trò của Marketing đối với doanh nghiệp trong môi trường kinh doanh hiện nay.”</em></td><td>Ngoài câu trắc nghiệm định nghĩa (Câu 1), prompt cải tiến bổ sung dạng tự luận phân tích vai trò nhưng chưa gắn nhãn mức độ tư duy và chưa có tiêu chí trả lời.</td></tr>
          <tr><td><strong>Mức 3: Nâng cao (R-C-T-F)</strong><br/><em>(Hình 3.7)</em></td><td>Chuẩn hóa Bloom &amp; Liên hệ thực tiễn</td><td><em>Tự luận (Câu 1 — Mức độ: Nhận biết): “Trình bày khái niệm Marketing và phân tích vai trò của Marketing đối với doanh nghiệp trong nền kinh tế thị trường hiện nay. Yêu cầu: (1) Nêu khái niệm; (2) Vai trò cơ bản; (3) Liên hệ hoạt động kinh doanh của doanh nghiệp.”</em></td><td>Chuẩn hóa cấu trúc đề thi đại học: gắn nhãn mức độ rõ ràng, bổ sung 3 yêu cầu đầu ra cụ thể (có liên hệ thực tiễn doanh nghiệp), kèm đáp án trắc nghiệm chuẩn và phân hóa tiếp sang các câu Thông hiểu – Vận dụng.</td></tr>
        </tbody>
      </table>
    </div>
    <h3>Minh chứng thử nghiệm trên ChatGPT theo từng mức Prompt (7 ảnh)</h3>
    <div class="evidence-grid">
      <figure class="evidence-figure">
        <img src="assets/bai3/p4_img1.png" alt="Tác vụ 2 Mức 1 Prompt Cơ bản ANN trên ChatGPT" />
        <figcaption>Hình 3.1: Tác vụ 2 — Mức 1 (Prompt Cơ bản ANN): Định nghĩa mang tính giáo trình kỹ thuật, chưa có ví dụ gần gũi.</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai3/p5_img1.png" alt="Tác vụ 2 Mức 2 Prompt Cải tiến ANN trên ChatGPT" />
        <figcaption>Hình 3.2: Tác vụ 2 — Mức 2 (Prompt Cải tiến ANN): Ngôn ngữ đơn giản hơn, bổ sung ví dụ nhận diện mèo trực quan.</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai3/p6_img1.png" alt="Tác vụ 2 Mức 3 Prompt Nâng cao ANN trên ChatGPT" />
        <figcaption>Hình 3.3: Tác vụ 2 — Mức 3 (Prompt Nâng cao R-C-T-F ANN): Phân mục rõ ràng (Định nghĩa, cấu trúc 3 lớp, trọng số) sát sinh viên không chuyên.</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai3/p5_img2.png" alt="Tác vụ 2 Mức 3 đối chứng Trí tuệ nhân tạo trên ChatGPT" />
        <figcaption>Hình 3.4: Tác vụ 2 — Mức 3 (Đối chứng chủ đề “Trí tuệ nhân tạo”): Xác nhận khung R-C-T-F tạo cấu trúc ổn định.</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai3/mkt_muc1.png?v=2" alt="Tác vụ 3 Mức 1 Prompt Cơ bản Marketing trên ChatGPT" />
        <figcaption>Hình 3.5: Tác vụ 3 — Mức 1 (Prompt Cơ bản Marketing): Tạo bộ 10 câu trắc nghiệm chung, chưa tách tự luận hay phân tầng độ khó.</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai3/mkt_muc2.png?v=2" alt="Tác vụ 3 Mức 2 Prompt Cải tiến Marketing trên ChatGPT" />
        <figcaption>Hình 3.6: Tác vụ 3 — Mức 2 (Prompt Cải tiến Marketing): Chia 6 câu trắc nghiệm và 4 câu tự luận nhưng chưa phân hóa theo thang Bloom.</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai3/mkt_muc3.png?v=2" alt="Tác vụ 3 Mức 3 Prompt Nâng cao Marketing trên ChatGPT" />
        <figcaption>Hình 3.7: Tác vụ 3 — Mức 3 (Prompt Nâng cao R-C-T-F Marketing): Xác định rõ đối tượng sinh viên đại học, phân tầng 3 mức Nhận biết – Thông hiểu – Vận dụng kèm đáp án.</figcaption>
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
    "Nhiệm vụ 4 (Bài 4 — Mục 4.4): Phối hợp Trello, Google Docs, Google Drive và Zalo trong dự án Workshop “Kỹ năng quản lý thời gian và chống trì hoãn” cho sinh viên năm nhất.",
    "<p>Thiết lập hệ sinh thái 4 công cụ cộng tác trực tuyến đồng bộ tài khoản cá nhân để điều phối tiến độ dự án Workshop chống trì hoãn, gắn tài liệu Google Drive trực tiếp vào thẻ Trello, phân quyền lưu trữ và xử lý xung đột soạn thảo theo thời gian thực.</p>",
    """
    <div class="callout-panel">
      <strong>Dẫn chứng cụ thể thẻ Trello đã cập nhật &amp; quyền đã đặt:</strong><br/>
      • <strong>Cách gắn Drive &amp; Thẻ đã cập nhật (Xem Hình 4.5):</strong> Trong bảng <em>Workshop - Kỹ năng quản lý thời gian và chống trì hoãn</em>, thẻ <code>Viết bài truyền thông giới thiệu diễn giả Workshop Chống trì hoãn</code> (cột <strong>Doing</strong>) đã được gắn Thành viên <code>Lê Bạch Tuyết (LT)</code>, Nhãn <code>Nội dung</code>, hạn chót <code>23:46 15/12</code>, Checklist đạt <strong>67% (2/3 mục)</strong>, đính kèm trực tiếp tệp Drive <code>15112026_KichbanWorkshop_v2_LeBachTuyet.docx</code> qua nút <em>Đính kèm (Attachment)</em> và cập nhật bình luận tiến độ.<br/>
      • <strong>Quyền đã đặt cụ thể (Xem Hình 4.6):</strong> Bảng Trello đặt quyền mời mặc định là <strong>Thành viên</strong>, không mở liên kết công khai, chủ nhiệm <code>Lê Bạch Tuyết</code> giữ vai trò <strong>Quản trị viên</strong>; song song trên Google Drive phân tách rõ thư mục tham khảo (<strong>Viewer</strong>) và thư mục làm việc cá nhân (<strong>Editor</strong>).
    </div>
    <div class="data-table-wrap">
      <table class="data-table">
        <thead><tr><th>Công cụ</th><th>Tính năng nâng cao đã dùng</th><th>Giải pháp xử lý thách thức thực tế</th></tr></thead>
        <tbody>
          <tr><td><strong>Trello</strong></td><td>Power-Up Google Drive, Labels, Checklist, Assignee, Due Date.</td><td>Gắn bình luận chi tiết và link Drive vào từng thẻ việc để không bị trôi thông tin như trên chat.</td></tr>
          <tr><td><strong>Google Docs</strong></td><td><code>Suggesting mode</code>, <code>Comment</code> gắn thẻ, <code>Version History</code>.</td><td>Áp dụng quy tắc “Vùng làm việc” phân cách bằng đường kẻ ngang để tránh xóa nhầm đoạn văn của nhau.</td></tr>
          <tr><td><strong>Google Drive</strong></td><td>Cây thư mục 3 cấp, phân quyền <code>Editor</code> / <code>Viewer</code>.</td><td>Đặt tên chuẩn <code>[Ngày]_[Nội dung]_[Phiên bản]_[Tên]</code> và khóa quyền <code>Viewer</code> cho thư mục tham khảo.</td></tr>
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
        <img src="assets/bai4/p2_img3.png" alt="Chi tiết thẻ tác vụ" />
        <figcaption>Hình 4.4: Checklist, thời hạn và tương tác chi tiết trong thẻ tác vụ cá nhân</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai4/trello_card_updated.png" alt="Thẻ Trello đã cập nhật và đính kèm Drive" />
        <figcaption>Hình 4.5: Minh chứng thẻ Workshop đã cập nhật (cột Doing, nhãn Nội dung, hạn 15/12, Checklist 67%, đính kèm Drive v2 và bình luận tiến độ)</figcaption>
      </figure>
      <figure class="evidence-figure">
        <img src="assets/bai4/trello_permission.png" alt="Phân quyền chia sẻ bảng Trello" />
        <figcaption>Hình 4.6: Minh chứng phân quyền trên bảng Trello (Quản trị viên: Lê Bạch Tuyết, quyền mời mặc định: Thành viên, không mở link công khai)</figcaption>
      </figure>
    </div>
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
          <h2>Nhìn lại hành trình học phần</h2>
          <p>Từ những thao tác tổ chức tệp tin cơ bản ở tuần đầu tiên đến khi làm chủ kỹ thuật Prompting, hợp tác nhóm đa nền tảng, sáng tạo nội dung đa phương tiện và xác lập chuẩn mực đạo đức AI ở tuần cuối, học phần VNU1001 đã giúp tôi xây dựng nền tảng năng lực số toàn diện cho bậc đại học.</p>
        </div>
      </article>
      <article class="epilogue-item">
        <div class="epilogue-num" aria-hidden="true">II</div>
        <div class="epilogue-body">
          <h2>Kỹ năng cốt lõi &amp; Khó khăn đã vượt qua</h2>
          <p>Tôi đã khắc phục thói quen lưu file rời rạc bằng quy ước đặt tên chuẩn, thay thế việc tìm kiếm cảm tính bằng 6 toán tử nâng cao, vượt qua kết quả AI sáo rỗng nhờ khung R-C-T-F và xử lý triệt để xung đột Google Docs bằng quy tắc Vùng làm việc cùng Suggesting mode.</p>
        </div>
      </article>
      <article class="epilogue-item">
        <div class="epilogue-num" aria-hidden="true">III</div>
        <div class="epilogue-body">
          <h2>Góc nhìn về AI có trách nhiệm</h2>
          <p>AI là công cụ khuếch đại năng lực chứ không thể thay thế tư duy phản biện của con người. Quy trình 4 bước C – K – B – T (Chủ động – Kiểm chứng – Biên tập – Trích dẫn) là kim chỉ nam giúp tôi khai thác công nghệ hiệu quả mà vẫn giữ vững liêm chính học thuật.</p>
        </div>
      </article>
      <article class="epilogue-item">
        <div class="epilogue-num" aria-hidden="true">IV</div>
        <div class="epilogue-body">
          <h2>Định hướng ứng dụng tương lai</h2>
          <p>Tiếp tục ứng dụng hệ sinh thái công cụ số và AI vào việc đọc hiểu, nghiên cứu, số hóa và lan tỏa tri thức chuyên ngành trong các học phần chuyên sâu, khóa luận và các dự án cộng đồng sắp tới.</p>
        </div>
      </article>
    </div>

    <div class="seal-signoff">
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

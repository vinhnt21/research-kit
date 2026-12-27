<div align="center">

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="figures/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="figures/logo-light.svg">
    <img src="figures/logo-dark.svg" alt="Research Kit Logo" width="520">
  </picture>
</p>

# 🔬 Research Kit: Bộ Skill Nghiên Cứu Khoa Học Tinh Gọn Cho AI Agent

**Bộ skill nghiên cứu khoa học tinh gọn, chuẩn mực và có thể tái lập dành cho AI Agent — đảm bảo tính nghiêm ngặt thực nghiệm, không làm phình context, và chỉ chiếm dưới 0,50% context thường trực. Bộ kit gồm 6 skill quy trình cốt lõi và 5 skill mở rộng.**

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/🇺🇸%20English-2563eb?style=for-the-badge" alt="English"></a>
  <a href="README.vi.md"><img src="https://img.shields.io/badge/🇻🇳%20Tiếng%20Việt-16a34a?style=for-the-badge" alt="Tiếng Việt"></a>
</p>

<div style="width: 100%; height: 2px; margin: 20px 0; background: linear-gradient(90deg, transparent, #2563eb, transparent);"></div>

</div>

## 🎉 Nhật Ký Cải Tiến

- **[2026.12.27]** 📖 **[Trang giải thích bài báo, lối viết trực tiếp & ràng buộc hình]**: Skill mới [`rk-explain`](skills/rk-explain/SKILL.md) biến một bài báo thành một trang HTML chi tiết, mở được offline, có ví dụ tính tay, phần tương tác, hình có icon và mục lục mở từ một nút cố định ở góc. `rk-write` v3.0.0 dùng một lối viết duy nhất là câu khẳng định trực tiếp, kèm `check-prose.py` để bắt câu hỏi và chữ thừa. `rk-academic-visualize` v3.2.0 có thêm [bộ ràng buộc hình](skills/rk-academic-visualize/references/figure-constraints.md) cho bài báo, slide và blog: khối có tên đều có icon, giới hạn số chữ và cỡ chữ theo nơi dùng, không ghi nguồn các bộ icon mở đã pin lên hình.
- **[2026.12.18]** 🎨 **[Visual dẫn dắt bằng icon & kiểm khoảng cách v3.1.0]**: `rk-academic-visualize` dựng sơ đồ quanh pictogram thay cho các hộp chỉ có chữ. Sáu bộ icon mở (Phosphor, Tabler, Lucide, Iconoir, Material Symbols, Bootstrap Icons) được pin đúng phiên bản kèm bảng ánh xạ khái niệm; icon từ nhiều bộ được đồng bộ về một độ dày nét, kích thước và màu. Script offline mới: `icon-url.py` in URL pinned theo thứ tự mirror, `register-icon.py` làm sạch, đồng bộ, render và ghi nguồn gốc icon đã tải, `check-svg-layout.py` phát hiện hình SVG bị chật. `check-deck.py` nay báo lỗi khi block đặt quá gần hoặc mũi tên quá ngắn để đọc. Xem [hướng dẫn visual asset](skills/rk-academic-visualize/references/visual-assets.md).
- **[2026.12.08]** 🚀 **[Suite v2.0 & Slide Flipbook kiểu Harvard CS v3.0.0]**: Chuẩn hóa cả 10 skill theo chuẩn mở `agentskills.io` với chỉ dẫn khai thác năng lực agent harness 2026 (subagent chỉ đọc tách context, ưu tiên MCP kiểm nguồn, cô lập dữ liệu thô qua sandbox/worktree, kiểm ảnh trực quan) cùng cấu trúc thư mục nghiên cứu đánh số tùy chọn (`00-admin/` → `99-archive/`). Thiết kế lại `rk-academic-visualize`: bỏ template `.pptx` nhị phân cứng nhắc, chuyển sang ngữ pháp thiết kế khai báo theo phong cách **Harvard CS / CS50 flipbook motion** (chuỗi slide neo tọa độ kèm `scripts/inject-morph.py` cho PowerPoint Morph hoặc HTML `data-auto-animate`), không đánh số trang, và bổ sung kiểm tra tự động **chồng chéo hình/chữ + độ tương phản WCAG AA** trong `check-deck.py`. Xem [hướng dẫn style](skills/rk-academic-visualize/references/style-guide.md).
- **[2026.10.20]** 🎯 **[Visual học thuật v2.4.0]**: Nâng cấp khả năng trực quan hóa slide — mỗi slide nội dung đều có quyết định visual gắn liền với luận điểm khoa học (ưu tiên biểu đồ số liệu hoặc sơ đồ quy trình thay vì lạm dụng icon trang trí; chấp nhận slide thuần chữ khi cần diễn giải cô đọng). Bổ sung sổ theo dõi bản quyền/credit asset minh bạch (`visual-ledger.json`), quy trình làm sạch SVG sang PNG an toàn, và linter kiểm tra mật độ chữ. Xem [hướng dẫn visual asset](skills/rk-academic-visualize/references/visual-assets.md).
- **[2026.10.04]** 🎯 **[Diagram LaTeX v2.3.0]**: Cải thiện bố cục diagram nhiều luồng với khoảng cách theo chiều cao thực của khối, dây nối và nhãn rõ ràng, khung bao đủ nội dung. Render, xem ảnh và sửa lỗi trước khi bàn giao. Có [ví dụ hai pass chạy được](skills/rk-academic-visualize/assets/two-pass-flow.tex).
- **[2026.10.04]** 🎯 **[Slide & Công Thức Toán Native]**: Cải thiện render slide với công thức LaTeX biên dịch sang OMML native chỉnh sửa được, không dùng ký tự đặc biệt thay thế. Hỗ trợ toán inline, đồng bộ cỡ chữ và kiểm tra tràn khung bằng OOXML. Xem [skill và bộ công cụ](skills/rk-academic-visualize/SKILL.md).
- **[2026.10.03]** 🎯 **[Giao Tiếp Tự Nhiên]**: Nâng cấp toàn bộ 10 kỹ năng nghiên cứu để tự động trao đổi và tổng hợp theo ngôn ngữ làm việc của nhà nghiên cứu bằng văn phong đồng nghiệp tự nhiên ("như trao đổi cùng đồng nghiệp"), đồng thời giữ nguyên cấu trúc chỉ dẫn tiếng Anh nhằm bảo đảm tính ổn định thực thi và tránh làm loãng ngữ cảnh của agent.
- **[2026.10.02]** 🎯 **[Phát Hành v1.0.0]**: Chính thức đóng gói phiên bản Research Kit v1.0.0 gồm 6 kỹ năng nghiên cứu tuần tự (`rk-survey` đến `rk-report`) và 4 module chuyên ngành, đi kèm bộ kiểm tra tính toàn vẹn bằng mã băm SHA-256 (`scripts/check-suite.py`).
- **[2026.10.01]** 🎯 **[Cổng Thông Tin & Cẩm Nang Quy Trình]**: Ra mắt cổng thông tin học thuật song ngữ ([research-kit.vinhnguyenthanh.com](https://research-kit.vinhnguyenthanh.com)) và cẩm nang hướng dẫn quy trình nghiên cứu toàn diện (`documents/guide.md` và `documents/guide.vi.md`).

## Mục lục

- [Nhật Ký Cải Tiến](#-nhật-ký-cải-tiến)
- [Tổng quan & Kiến trúc Hệ thống](#tổng-quan--kiến-trúc-hệ-thống)
  - [Phần 1: Quy trình Cốt lõi — 6 Skill cho Vòng đời Bài báo Khoa học](#phần-1-quy-trình-cốt-lõi--6-skill-cho-vòng-đời-bài-báo-khoa-học)
  - [Phần 2: Mở rộng Chuyên ngành — 4 Skill theo Hướng nghiên cứu của Tác giả](#phần-2-mở-rộng-chuyên-ngành--4-skill-theo-hướng-nghiên-cứu-của-tác-giả)
- [Yêu Cầu Môi Trường & Thiết Lập Công Cụ](#️-yêu-cầu-môi-trường--thiết-lập-công-cụ)
- [Hướng dẫn Cài đặt & Bắt đầu Nhanh](#hướng-dẫn-cài-đặt--bắt-đầu-nhanh)
  - [1. Dùng Skills CLI (Khuyến nghị)](#1-dùng-skills-cli-khuyến-nghị)
  - [2. Dùng GitHub CLI (từ bản v2.90.0)](#2-dùng-github-cli-từ-bản-v2900)
  - [3. Tải file ZIP và nhờ Agent tự cài đặt (Agent-Assisted)](#3-tải-file-zip-và-nhờ-agent-tự-cài-đặt-agent-assisted)
  - [4. Cài đặt thủ công](#4-cài-đặt-thủ-công)
  - [5. Kiểm định & Bộ Test Suite](#5-kiểm-định--bộ-test-suite)
- [Tài liệu](#tài-liệu)
- [So sánh & Các Ưu điểm Cốt lõi](#so-sánh--các-ưu-điểm-cốt-lõi)
  - [Bảng So sánh Trực diện: Scientific Agent Skills (v2.65.0) & Science Superpowers vs. Research Kit](#bảng-so-sánh-trực-diện-scientific-agent-skills-v2650--science-superpowers-vs-research-kit)
  - [Các Ưu điểm & Luận chứng Kiến trúc](#các-ưu-điểm--luận-chứng-kiến-trúc)
- [Tài liệu Quy trình & Biểu mẫu Nghiệp vụ](#tài-liệu-quy-trình--biểu-mẫu-nghiệp-vụ)
- [Nguồn Tham Khảo & Kế Thừa](#nguồn-tham-khảo--kế-thừa)

## Tổng quan & Kiến trúc Hệ thống

Research Kit là bộ công cụ mã nguồn mở gồm các **skill nghiên cứu theo quy trình**, được thiết kế để dẫn dắt các AI coding và research agent (Cursor, Claude Code, Codex, Antigravity) thực thi trọn vẹn vòng đời phát triển một bài báo khoa học. Từ khảo sát tài liệu, hình thành giả thuyết, đến đóng băng giao thức thực nghiệm, chạy lại kiểm chứng dữ liệu thô, và hoàn thiện bản thảo — Research Kit đảm bảo tính nghiêm ngặt khoa học ở từng giai đoạn.

Bộ kit được tổ chức thành **hai phần chính**:
- **Phần 1 — Quy trình Cốt lõi (6 skill)**: Bao quát toàn bộ vòng đời bài báo khoa học — từ khảo sát tài liệu đến phổ biến kết quả — tạo thành một pipeline thực thi tuần tự, rành mạch từng giai đoạn.
- **Phần 2 — Mở rộng (5 skill)**: Các module phản ánh hướng nghiên cứu của tác giả (tính toán lượng tử, mạng lượng tử, AI/ML, hình và slide học thuật, trang giải thích bài báo). Đây là các skill tham khảo — bạn có thể sử dụng, điều chỉnh hoặc thay thế cho phù hợp với lĩnh vực nghiên cứu của mình.

So với các thư viện quy mô lớn như **Scientific Agent Skills** (bản v2.65.0, chứa 163 skill chưa qua sàng lọc, chiếm tới 14.246 token thường trực ngay khi mở phiên), Research Kit chỉ chiếm **dưới 0,50%** cửa sổ context tiêu chuẩn.

<p align="center">
  <img src="figures/workflow-vi.svg" alt="Quy trình thực thi nghiên cứu 6 giai đoạn cốt lõi và 5 module mở rộng của Research Kit." width="920">
</p>

### Phần 1: Quy trình Cốt lõi — 6 Skill cho Vòng đời Bài báo Khoa học

6 skill này tạo thành xương sống của Research Kit, bao quát mọi giai đoạn từ khảo sát tài liệu đến phổ biến kết quả theo một pipeline tuần tự rành mạch:

| Skill | Giai đoạn | Trách nhiệm chính | Cổng kiểm định bắt buộc |
| :--- | :--- | :--- | :--- |
| [`rk-survey`](skills/rk-survey/SKILL.md) | **01. Khảo sát tài liệu** | Tìm kiếm có hệ thống, kiểm tra trích dẫn, phân tích khoảng trống | Khóa biên bằng chứng & thẩm định nguồn gốc |
| [`rk-idea`](skills/rk-idea/SKILL.md) | **02. Ý tưởng & Giả thuyết** | Đặt câu hỏi nghiên cứu, giả thuyết đối lập, tiêu chí bác bỏ | Ma trận Quyết định Làm / Dừng trước khi viết mã |
| [`rk-method`](skills/rk-method/SKILL.md) | **03. Phương pháp & Giao thức** | Thiết kế thí nghiệm, đối chứng, phân tích công suất, ngân sách | Đóng băng giao thức (chống chỉnh sửa p-hacking sau thí nghiệm) |
| [`rk-data`](skills/rk-data/SKILL.md) | **04. Dữ liệu & Phân tích** | Kiểm tra dữ liệu thô, phân tích thống kê, tạo đồ thị công bố | Bắt buộc chạy lại kiểm chứng trước khi đưa ra kết luận |
| [`rk-write`](skills/rk-write/SKILL.md) | **05. Soạn thảo & Chỉnh sửa** | Câu khẳng định trực tiếp, mỗi đoạn một ý, kiểm tra lối viết, phản hồi phản biện | Khớp 100% giữa kết luận và bằng chứng thực nghiệm |
| [`rk-report`](skills/rk-report/SKILL.md) | **06. Phổ biến & Báo cáo** | Tóm tắt tiến độ, báo cáo tổng hợp, bài trình bày bảo vệ | Cổng báo cáo chuẩn mực (chỉ chứa kết luận đã kiểm chứng) |

### Phần 2: Mở rộng Chuyên ngành — 4 Skill theo Hướng nghiên cứu của Tác giả

Đây là các skill chuyên sâu phản ánh lĩnh vực nghiên cứu của tác giả. Bạn có thể tham khảo, điều chỉnh hoặc thay thế bằng các skill phù hợp với chuyên ngành của mình:

| Skill | Lĩnh vực | Trách nhiệm chính | Cổng kiểm định bắt buộc |
| :--- | :--- | :--- | :--- |
| [`rk-quantum`](skills/rk-quantum/SKILL.md) | Tính toán lượng tử | Mô phỏng mạch & Hamiltonian cục bộ, thuật toán biến phân | Mặc định mô phỏng cục bộ; chạy QPU phải duyệt ngân sách |
| [`rk-quantum-network`](skills/rk-quantum-network/SKILL.md) | Mạng lượng tử | Phân phối liên đới lượng tử, bộ nhớ trạm lặp, định tuyến & lập lịch | Kiểm tra độ trung thực & thẩm định giao thức |
| [`rk-ai`](skills/rk-ai/SKILL.md) | AI / Học máy | Chia tập train/val/test, kiểm tra rò rỉ dữ liệu, baseline & đánh giá | Chặn rò rỉ dữ liệu & kiểm tra tái lập seed |
| [`rk-academic-visualize`](skills/rk-academic-visualize/SKILL.md) | Trực quan hóa & Slide học thuật | Hình có icon cho bài báo, slide, blog và slide thuyết trình bám nguồn | Ràng buộc hình theo nơi dùng; render và xem ảnh; kiểm tra cấu trúc slide |
| [`rk-explain`](skills/rk-explain/SKILL.md) | Trang giải thích bài báo | Một bài báo thành một trang HTML: phương pháp, ví dụ tính tay, phần tương tác, kết quả, giới hạn, bài tập | Mọi con số truy về bài báo; kiểm tra trang rồi xem trên trình duyệt |

---

## 🛠️ Yêu Cầu Môi Trường & Thiết Lập Công Cụ

Các SOP Markdown cốt lõi chỉ cần agent tương thích. Kiểm tra bộ skill, chèn toán vào slide và render hình dùng công cụ phù hợp với từng việc:

| Công cụ | Phiên bản tối thiểu | Mục đích sử dụng | Mức độ cần thiết |
|---|---|---|---|
| **Python** | 3.9+ | Chạy test, kiểm tra OOXML và visual plan, làm sạch SVG, xác thực hash suite | **Cần cho các bước kiểm tra này** (chỉ dùng thư viện chuẩn; không cần pip package ngoài) |
| **Pandoc** | 3.0+ | Biên dịch công thức LaTeX sang Office Math Markup Language (OMML `a14:m`) native cho slide, hoặc MathML | **Bắt buộc** khi dùng `rk-academic-visualize` để inject công thức toán (`inject-math.py`) và khi trang `rk-explain` có công thức |
| **LaTeX / TikZ** | TeX Live 2022+ / MacTeX | Biên dịch mã nguồn TikZ `.tex` sang PDF vector | **Cần khi render TikZ trên máy**, tùy chọn với SOP cốt lõi |
| **Công cụ render & xem ảnh** | Tùy định dạng | Chuyển PDF thành ảnh; render Mermaid/SVG, gồm SVG asset đã làm sạch; mở ảnh để kiểm tra | **Cần cho hình đã xác minh và asset SVG sang PNG**; tùy chọn với SOP cốt lõi |
| **Git** | 2.30+ | Quản lý phiên bản bài báo và mã nguồn | **Bắt buộc** |
| **PowerPoint / Office** | 2010+ | Mở xem và trực tiếp chỉnh sửa công thức toán OMML native | **Tùy chọn** (công thức tương thích đầy đủ với Office/Word/PowerPoint hiện đại) |

Render bằng công cụ đúng định dạng, rồi mở ảnh raster để kiểm tra khoảng cách, dây nối, nhãn, khung bao và lề. Nếu chưa render hoặc chưa mở ảnh để kiểm tra được, ghi rõ hình chưa được xác minh. Lệnh dùng được trên các môi trường và các ngưỡng bố cục nằm trong [hướng dẫn minh họa](skills/rk-academic-visualize/references/illustration-guide.md). Xem [ảnh luồng hai pass và slide công thức native](https://research-kit.vinhnguyenthanh.com/roadmap#figure-layout) trong nhật ký cải tiến. Bấm thumbnail để mở ảnh đầy đủ ngay trong trang.

Khi tạo deck slide mới, chạy `python3 skills/rk-academic-visualize/scripts/check-visual-plan.py slide-plan.json --require-visual` cùng bộ kiểm tra deck, thêm `--require-pictogram` để chặn sơ đồ chỉ gồm hộp chữ. Nếu có dùng asset bên ngoài, bổ sung `visual-ledger.json` trước `--require-visual`. Tham khảo [hướng dẫn visual asset](skills/rk-academic-visualize/references/visual-assets.md) về sáu bộ icon đã pin, cách đăng ký icon offline, kiểm tra bản quyền và chuyển đổi SVG an toàn sang PNG. Với hình SVG, chạy `python3 skills/rk-academic-visualize/scripts/check-svg-layout.py figure.svg --profile paper` (hoặc `paper-wide`, `slide`, `blog`) trước khi mở ảnh render. Linter giúp rà soát mật độ chữ để tối ưu khả năng truyền đạt trực quan, đồng thời chấp nhận các slide thuần chữ có lý do xác đáng.

### Lệnh Kiểm Tra Môi Trường

```bash
# Kiểm tra Python và bộ kiểm định toàn vẹn
python3 --version
python3 scripts/check-suite.py

# Kiểm tra Pandoc cho việc inject công thức toán
pandoc --version

# Chạy test cho hình, lối viết và trang giải thích
python3 -m unittest discover skills/rk-academic-visualize/scripts/tests
python3 -m unittest discover skills/rk-write/scripts/tests
python3 -m unittest discover skills/rk-explain/scripts/tests
```

---

## Hướng dẫn Cài đặt & Bắt đầu Nhanh

### 1. Dùng Skills CLI (Khuyến nghị)
Cài đặt trực tiếp toàn bộ bộ kit vào dự án hoặc môi trường agent qua [skills CLI](https://github.com/vercel-labs/skills):
```bash
npx skills add vinhnt21/research-kit
```

> [!NOTE]
> **Lưu ý đặc biệt với Antigravity**:
> - **Phạm vi Dự án (Project Scope - Khuyến nghị)**: Khi đứng tại thư mục gốc của dự án và chạy `npx skills add vinhnt21/research-kit`, các skill sẽ được cài vào thư mục `.agents/skills/`. Antigravity sẽ tự động nhận diện các skill này cho workspace hiện tại.
> - **Phạm vi Toàn cục (Global Scope)**: **Không** dùng `npx skills add -g` cho Antigravity. Lý do là `npx skills` sẽ đưa các skill vào `~/.agents/skills/` (thư mục home), trong khi Google Antigravity IDE quản lý cấu hình toàn cục tại `~/.gemini/config/skills/` (và Antigravity CLI tại `~/.gemini/antigravity/skills/`). Để cài đặt toàn cục cho Antigravity, vui lòng dùng GitHub CLI:
>   ```bash
>   gh skill install vinhnt21/research-kit --dir ~/.gemini/config/skills --all
>   ```
>   hoặc sao chép thủ công: `cp -r skills/rk-* ~/.gemini/config/skills/`.

### 2. Dùng GitHub CLI (từ bản v2.90.0)
Cài đặt trực tiếp cho từng môi trường agent cụ thể:
```bash
# Cài đặt cho Cursor
gh skill install vinhnt21/research-kit --agent cursor

# Hoặc chỉ định agent đích khác:
# --agent claude-code
# --agent codex
# --agent antigravity

# Cài đặt toàn cục cho Antigravity IDE:
gh skill install vinhnt21/research-kit --dir ~/.gemini/config/skills --all
```

#### Cập nhật các skill đã cài

Cả hai công cụ đều có thể cập nhật các skill đã cài khi nguồn thay đổi. Hãy dùng đúng công cụ đã dùng để cài đặt:

```bash
# Skills CLI: kiểm tra và cập nhật các skill trong dự án (Workspace scope)
npx skills update

# GitHub CLI: xem trước, sau đó cập nhật ở chế độ tương tác
gh skill update --dry-run
gh skill update

# Google Antigravity / Gemini (Cập nhật Toàn cục máy từ thư mục local):
cd path/to/research-kit && git pull && cp -r skills/rk-* ~/.gemini/config/skills/
```

Skills CLI cũng chấp nhận `npx skills upgrade` như bí danh của `update`; GitHub CLI dùng `gh skill update`. Để cập nhật không cần xác nhận, dùng `npx skills update -y` hoặc `gh skill update --all`. Cả hai CLI cũng nhận tên skill để chỉ cập nhật skill được chọn, ví dụ `npx skills update rk-ai` hoặc `gh skill update rk-ai`. Skill hoàn toàn mới trong repository không được xem là bản cập nhật của skill đã cài; hãy chạy lại lệnh cài đặt tương ứng để thêm skill đó. Xem hướng dẫn chính thức về [cập nhật bằng Skills CLI](https://github.com/vercel-labs/skills#skills-update) và tài liệu [`gh skill update`](https://cli.github.com/manual/gh_skill_update).

### 3. Tải file ZIP và nhờ Agent tự cài đặt (Agent-Assisted)
1. Tải file ZIP mã nguồn: [research-kit-main.zip](https://github.com/vinhnt21/research-kit/archive/refs/heads/main.zip).
2. Đưa câu lệnh/prompt cho AI Agent (Cursor, Claude Code, Codex, Antigravity) để giải nén và tự động cài đặt:
   ```text
   Hãy giải nén file research-kit-main.zip vừa tải về và sao chép toàn bộ các thư mục bên trong skills/rk-* vào thư mục skills của bạn (~/.cursor/skills/, ~/.claude/skills/, ~/.codex/skills/, hoặc ~/.agents/skills/).
   ```

### 4. Cài đặt thủ công
Sao chép thư mục `skills/rk-*` trực tiếp vào thư mục kỹ năng của agent bạn đang sử dụng:
- **Cursor**: `~/.cursor/skills/`
- **Claude Code**: `~/.claude/skills/`
- **Codex**: `${CODEX_HOME:-$HOME/.codex}/skills/`
- **Antigravity (Toàn cục - Global IDE)**: `~/.gemini/config/skills/` *(hoặc `~/.gemini/antigravity/skills/` cho CLI)*
- **Antigravity (Theo dự án - Workspace)**: `.agents/skills/` *(tại thư mục gốc dự án)*
- **Agent thông dụng (Universal Agents)**: `~/.agents/skills/`

### 5. Kiểm định & Bộ Test Suite
Kiểm tra tính toàn vẹn của skill, metadata và liên kết nội bộ:
```bash
python3 scripts/check-suite.py
```

Kết xuất lại toàn bộ biểu đồ tài liệu kỹ thuật *(yêu cầu XeLaTeX và Ghostscript)*:
```bash
python3 scripts/render-doc-figures.py
```

---

## Tài liệu

Tài liệu công khai nằm trong [`documents/`](documents/):

| Tài liệu | Mô tả |
| :--- | :--- |
| [`documents/guide.md`](documents/guide.md) | Cẩm nang vận hành đầy đủ (tiếng Anh): cài đặt/cập nhật/gỡ bỏ, quản lý nhiều bài báo trong cùng một repo, sổ tay từng skill, playbook đầu-cuối, bảng quyết định và anti-patterns |
| [`documents/guide.vi.md`](documents/guide.vi.md) | Cùng cẩm nang bằng tiếng Việt |

Xem bản tương tác trên website: [Tài liệu](https://research-kit.vinhnguyenthanh.com/docs).

---

## So sánh & Các Ưu điểm Cốt lõi

Nghiên cứu khoa học với AI agent hiện nay gặp phải nhiều vấn đề: context bị lãng phí nghiêm trọng, agent "ảo giác" khi tìm kiếm công cụ, và phụ thuộc vào các framework cứng nhắc. Research Kit được thiết kế để giải quyết trực tiếp các điểm nghẽn kiến trúc tồn tại ở các thư viện trước đó như **Scientific Agent Skills** (Kassis và cộng sự, 2026) và **Science Superpowers** (K-Dense-AI).

<p align="center">
  <img src="figures/human-agent-pipeline-vi.svg" alt="So sánh hai quy trình cộng tác: bộ skill tự do lớn (hơn 150 skill) khiến việc chọn skill và kiểm chứng khó, còn Research Kit (11 skill theo giai đoạn) giữ thực thi trong phạm vi và việc rà soát nhanh hơn." width="920">
</p>

<p align="center">
  <img src="figures/context-vi.svg" alt="So sánh chi phí context thường trực giữa Scientific Agent Skills v2.65.0 (14.246 token, 7,12%) và Research Kit (<0,50%)." width="920">
</p>

### Bảng So sánh Trực diện: Scientific Agent Skills (v2.65.0) & Science Superpowers vs. Research Kit

| Tiêu chí so sánh | Scientific Agent Skills (v2.65.0, 163 Skill) & Công trình trước | Research Kit (11 Skill Tinh gọn) | Giá trị thực tiễn mang lại |
| :--- | :--- | :--- | :--- |
| **Cấu trúc danh mục** | **Scientific Agent Skills**: 163 skill vụn vặt, chồng chéo chức năng trên 16 lĩnh vực | **11 skill bao hàm trọn vòng đời nghiên cứu** | **Tinh gọn & thuận tiện**, loại bỏ hoàn toàn ma trận lựa chọn công cụ |
| **Độ tập trung nghiên cứu** | **Scientific Agent Skills**: Agent dễ lạc vào ma trận tìm kiếm và cài đặt giữa 163 ứng viên | **Điều hướng 1:1 theo từng giai đoạn chuẩn** | **Tập trung tối đa vào nghiên cứu & bài báo cốt lõi** |
| **Context thường trực** | **Scientific Agent Skills**: Chiếm 14.246 token (7,12% cửa sổ context) ngay từ đầu | **Chỉ tốn ~1.000 token (<0,50% cửa sổ context)** | **Dành trọn >99,5% context** cho dữ liệu thực nghiệm & lập luận |
| **Rủi ro vận hành** | **Scientific Agent Skills & Superpowers**: Phụ thuộc 105 script bên ngoài & hook mở phiên | **SOP Markdown + công cụ CLI kiểm tra và renderer đúng định dạng hình** | Công cụ kiểm tra được và cổng xác minh rõ ràng; SOP cốt lõi không thêm phụ thuộc bắt buộc |
| **Ràng buộc framework & Nhiều bài trong 1 repo** | **Science Superpowers**: Ép buộc `docs/science-superpowers/` và git freeze; thiếu hỗ trợ nhiều bài báo trong cùng một repo | **Khai báo Active Paper, ranh giới bằng chứng rành mạch, layout linh hoạt** | **Bảo đảm tuyệt đối tính liêm chính** giữa các bài báo trong cùng repo mà không bị trói buộc |

### Các Ưu điểm & Luận chứng Kiến trúc

#### 1. Tiết kiệm tối đa dung lượng context (chiếm dưới 0,50%)
Theo [Đặc tả chuẩn Agent Skills](https://agentskills.io/specification), nền tảng agent nạp sẵn `name` và `description` của toàn bộ skill vào system prompt khi khởi động phiên.
- **Mức chiếm dụng của Scientific Agent Skills (v2.65.0)**: 163 phần mô tả chiếm tới **14.246 token**—tương đương **7,12%** cửa sổ context 200.000 token trước khi agent đọc bất kỳ dòng dữ liệu nào (Kassis và cộng sự, 2026).
- **Mức tiêu thụ tối ưu của Research Kit**: Đúng 11 skill tinh gọn với 2.782 ký tự và 387 từ, chiếm chưa tới **0,50%** (<1.000 token).
- **Lợi ích thực tiễn**: Tiết kiệm hơn **13.000 token** trên mỗi lượt prompt, dành trọn không gian cho dữ liệu thực nghiệm, tài liệu học thuật và lập luận khoa học.

#### 2. Định tuyến thông minh theo giai đoạn kế cận (Neighbor-Aware Routing)
Mỗi skill phụ trách đúng một giai đoạn nghiên cứu và chỉ dẫn rõ ràng đến các bước kế tiếp. Tài liệu thuộc về `rk-survey`, phương pháp thuộc về `rk-method`, kiểm chứng số liệu thuộc về `rk-data`. Agent tự động định tuyến theo tỷ lệ 1:1 mà không rơi vào vòng lặp tìm kiếm hay chọn nhầm công cụ giữa hơn 160 lựa chọn.

#### 3. Nhiều bài báo trong cùng một repo & Ranh giới bằng chứng
Trong nghiên cứu thực tế, một repository thường chứa nhiều bài báo hoặc hướng nghiên cứu song song. Nếu thiếu cơ chế phân vùng, AI agent rất dễ gây ô nhiễm chéo: lấy số liệu thử nghiệm của ý tưởng này làm baseline cho ý tưởng khác.

<p align="center">
  <img src="figures/papers-vi.svg" alt="Kiến trúc nhiều bài báo trong cùng một repo với ranh giới bằng chứng và thư viện đọc chung an toàn." width="920">
</p>

```text
my-research-project/           # Đề tài nghiên cứu tổng thể (1 Repository / Thư mục đề tài)
├── AGENTS.md                  # Hướng dẫn tổng quan & quy ước chung cho toàn bộ đề tài
├── literature/                # Kệ tài liệu nghiên cứu dùng chung (Chỉ đọc - Read-Only)
│   ├── references.bib         # Danh mục trích dẫn toàn cục của đề tài
│   └── pdfs/                  # Các bài báo, tiền ấn phẩm tải về để tra cứu
│
├── papers/                    # Không gian phân vùng các ý tưởng / bài báo độc lập
│   ├── 2026-quantum-routing/  # [Ý tưởng A / Bài báo 1] - Không gian độc lập
│   │   ├── AGENTS.md          # Khai báo Active Paper: câu hỏi, giả thuyết của Bài 1
│   │   ├── src/               # Mã nguồn thực nghiệm riêng của Bài 1
│   │   ├── data/              # Dữ liệu & log rerun kiểm chứng độc lập của Bài 1
│   │   ├── figures/           # Đồ thị xuất bản riêng của Bài 1
│   │   └── manuscript/        # Bản thảo bài báo (LaTeX / Markdown)
│   │
│   └── 2026-repeater-sched/   # [Ý tưởng B / Bài báo 2] - Không gian độc lập
│       ├── AGENTS.md          # Khai báo Active Paper: câu hỏi, giả thuyết của Bài 2
│       ├── src/               # Mã nguồn thực nghiệm riêng của Bài 2
│       ├── data/              # Dữ liệu & log rerun kiểm chứng độc lập của Bài 2
│       ├── figures/           # Đồ thị xuất bản riêng của Bài 2
│       └── manuscript/        # Bản thảo bài báo của Bài 2
│
└── shared/                    # (Tùy chọn) Tiện ích hoặc mã nguồn thư viện dùng chung
```

- **Xác định bài báo đang làm (Active Paper Resolution)**: Agent bắt buộc phải xác định rõ bài báo mục tiêu từ prompt, thư mục hiện hành (`cwd`) hoặc file `AGENTS.md` cạnh bài báo trước khi thao tác file hay chạy code. Nếu mơ hồ, agent phải hỏi lại người dùng.
- **Ranh giới bằng chứng tuyệt đối**: Bản thảo nháp, script thử nghiệm hay số liệu chưa công bố của bài báo bên cạnh trong cùng repo **tuyệt đối không được coi là bằng chứng, baseline hay tài liệu trích dẫn** cho bài báo hiện tại.
- **Kệ tài liệu dùng chung ở chế độ Chỉ đọc**: Thư viện chung (`literature/`) phục vụ tra cứu toàn cục, nhưng mỗi trích dẫn đều phải được thẩm định độc lập đối với từng luận điểm của bài báo đang làm.
- **Linh hoạt không áp đặt quy ước**: Phòng lab có thể đặt tên thư mục là `papers/`, `studies/`, `ideas/` tùy ý. Research Kit chỉ đòi hỏi nguyên tắc cốt lõi: mỗi bài báo là một không gian riêng trong cùng repo, có khai báo Active Paper rành mạch.

#### 4. Kỷ luật quy trình thuần túy (Không ràng buộc Framework)
- **Không ép buộc cây thư mục**: Khác với **Science Superpowers** áp đặt thư mục cố định `docs/science-superpowers/`, các hook mở phiên ngầm, hay lệnh commit git freeze làm đứt gãy luồng nghiên cứu, Research Kit trao quyền kiểm soát cấu trúc và git 100% cho dự án.
- **Đăng ký trước giao thức là công cụ hỗ trợ, không phải giáo điều**: Pre-registration được áp dụng cho các thí nghiệm khẳng định (confirmatory trial) mà không cản trở phát triển lý thuyết toán học hay mô phỏng khám phá ban đầu.
- **Không phụ thuộc runtime độc quyền**: Tương thích mượt mà với mọi môi trường agent mà không cần giao thức subagent chuyên biệt.

#### 5. Tra cứu tài liệu trực tuyến thay vì lưu trữ tài liệu tĩnh
Các thư viện khoa học (Qiskit, QuTiP, PennyLane, PyTorch, scikit-learn) thay đổi liên tục. Thay vì nhúng bản sao tài liệu tĩnh dễ lỗi thời vào trong skill, Research Kit hướng dẫn agent tra cứu trực tiếp tài liệu chính thức của đúng phiên bản thư viện đang cài đặt trong dự án.

---

## Tài liệu Quy trình & Biểu mẫu Nghiệp vụ

Mỗi skill đều đi kèm tài liệu quy trình chi tiết (`references/`) và biểu mẫu chuẩn hóa (`assets/`). Nhờ cơ chế nạp theo nhu cầu (progressive disclosure), agent chỉ tải các tài liệu này khi skill tương ứng được kích hoạt:

| Kỹ năng (Skill) | Tài liệu quy trình (`references/`) & Biểu mẫu chuẩn (`assets/`) |
| :--- | :--- |
| `rk-survey` | `references/search-boundary.md`, `references/citation-check.md`, `references/evidence-map.md`<br>`assets/search-record.md`, `assets/citation-checklist.md` |
| `rk-idea` | `references/framing.md`, `references/hypothesis-quality.md`, `references/rivals-and-falsification.md`, `references/biases-and-fallacies.md`<br>`assets/hypothesis-record.md`, `assets/rival-matrix.md` |
| `rk-method` | `references/design-choice.md`, `references/power-and-precision.md`, `references/feasibility-and-freeze.md`<br>`assets/method-plan.md` |
| `rk-data` | `references/inspect.md`, `references/test-choice.md`, `references/figures.md`, `references/anomalies-and-rerun.md`<br>`assets/analysis-record.md` |
| `rk-write` | `references/claim-evidence.md`, `references/section-roles.md`, `references/paragraph-flow.md`, `references/review-and-response.md`, `references/writing-style.md`<br>`assets/claim-evidence-record.md`<br>`scripts/check-prose.py` |
| `rk-report` | `references/report-gate.md`<br>`assets/report-record.md` |
| `rk-quantum` | `references/model-checks.md`, `references/execution-boundary.md`<br>`assets/quantum-run-record.md` |
| `rk-ai` | `references/leakage-and-splits.md`, `references/evaluation.md`<br>`assets/ml-eval-record.md` |
| `rk-explain` | `references/page-structure.md`, `references/explanation-style.md`<br>`assets/explainer-template.html`, `assets/explain-record.md`, `assets/example/`<br>`scripts/build-page.py`, `scripts/check-page.py` |

*(Ghi chú: `rk-quantum-network` là một skill đặc tả khép kín, không có thư mục `references/` riêng. `skills/rk-academic-visualize` đóng gói ngữ pháp minh họa khoa học và slide flipbook kiểu Harvard CS cùng bộ công cụ chèn toán OMML, PowerPoint Morph, công cụ icon mở đã pin, kiểm tra chồng chéo/khoảng cách/mũi tên/tương phản và test suite kiểm định chuẩn học thuật).*

---

## Nguồn Tham Khảo & Kế Thừa

Research Kit chắt lọc các phương pháp luận khoa học đã được kiểm chứng, đồng thời loại bỏ sự cồng kềnh từ các công trình trước. Toàn bộ nội dung viết lại là văn bản quy trình mới, được cấp phép theo [Apache-2.0](LICENSE). Giấy phép của các dự án gốc vẫn thuộc về tác giả ban đầu.

| Công trình / Nguồn tham khảo | Phiên bản / Trích dẫn | Hạn chế ở công trình trước | Nguyên lý cốt lõi được kế thừa | Giải pháp cải tiến của Research Kit |
| :--- | :--- | :--- | :--- | :--- |
| **[Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills)** | `v2.65.0`<br>[arXiv:2609.00065](https://arxiv.org/abs/2609.00065) | 163 skill vụn vặt, chiếm 14.246 token thường trực (7,12% context); 105 script phụ; 29 biến môi trường credentials; tràn context ở 29/46 workflow. | Phân tách rành mạch các khâu nghiên cứu: tài liệu, phương pháp, dữ liệu thực nghiệm, viết bài, động lực học lượng tử, và đánh giá ML. | Cô đọng thành **10 skill tự định tuyến** (<1.000 token, <0,50% dung lượng); CLI độc lập (OMML/OOXML, visual lint, làm sạch SVG); 0 API khóa kín; tập trung 100% vào luồng nghiên cứu cốt lõi. |
| **[Science Superpowers](https://github.com/K-Dense-AI/science-superpowers)** | Commit [`0374bdf`](https://github.com/K-Dense-AI/science-superpowers/commit/0374bdf) | Áp đặt "Luật thép" bắt buộc pre-registration cho mọi thứ; script tự động đóng băng git commit; hook mở phiên ngầm; ép buộc thư mục `docs/science-superpowers/`. | Chuỗi kiểm soát chất lượng: đặt câu hỏi, khóa biên tìm kiếm, thiết kế giao thức, xử lý số liệu bất thường và chạy lại kiểm chứng trước khi kết luận. | Giữ trọn các bước kiểm chứng thực nghiệm mà không áp đặt: pre-registration là lựa chọn cho thử nghiệm khẳng định; 0 hook/commit tự động; người dùng sở hữu cấu trúc thư mục. |
| **[Research Paper Writing Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills)** | Commit [`77e7c2c`](https://github.com/Master-cai/Research-Paper-Writing-Skills/commit/77e7c2c) | Một skill đơn lẻ gắn chặt với khung mẫu bài báo học máy ML/CV/NLP; thiếu các kiểm tra thực nghiệm cho các ngành đặc thù khác. | Kỷ luật viết bài khoa học: mỗi đoạn một ý cốt lõi, khớp 100% giữa kết luận và bằng chứng thực nghiệm, quy trình giải trình phản biện chuẩn. | Tách thành `rk-write` dùng cho soạn thảo bài báo khoa học tổng quát; các kiểm định thực nghiệm chuyên ngành chuyển giao cho các module chuyên biệt (`rk-quantum`, `rk-ai`,...). |
| **[NVIDIA Skills](https://github.com/NVIDIA/skills)** | Commit [`d8519c5`](https://github.com/NVIDIA/skills/commit/d8519c5) | Danh mục sản phẩm lớn đặc thù của hãng với câu lệnh CLI tĩnh và nguy cơ phát sinh chi phí ngoài ý muốn trên backend QPU đám mây. | Ranh giới thực thi an toàn nghiêm ngặt: mặc định mô phỏng cục bộ; chạy trên phần cứng QPU vật lý bắt buộc phải có sự phê duyệt rõ ràng. | Tích hợp mặc định mô phỏng cục bộ an toàn vào `rk-quantum` và tra cứu tài liệu CUDA-Q trực tuyến; chạy QPU trả phí bắt buộc phải được người dùng phê duyệt ngân sách. |
| **[Đặc tả Agent Skills](https://agentskills.io/specification)** | Bản 1/10/2026 | Danh mục skill chưa chọn lọc dễ làm tràn cửa sổ context thường trực của client khi khởi tạo phiên làm việc. | Cấu trúc module chuẩn hóa: một thư mục, một file `SKILL.md`, `name` và `description` nạp trước ở mức siêu nhẹ, nạp động tài nguyên khi cần. | Giới hạn nghiêm ngặt ở 11 skill với metadata cực nhẹ (~100 token/skill), tuân thủ 100% đặc tả chuẩn và giữ mức chiếm dụng <0,50% context. |

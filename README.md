# BananaV — bản việt hóa không chính thức

Bản dựng Windows x64 của [BananaV](https://github.com/acasoq-web/BananaV)
v0.4.0 với giao diện **Tiếng Việt** (dịch phần thiết yếu: menu, cửa sổ
chính, dòng thời gian, hộp thoại xuất video — 1.616 chuỗi theo cùng bộ
key với bản tiếng Thái; phần còn lại hiển thị tiếng Anh).

Đây là bản việt hóa không chính thức, không thuộc dự án BananaV gốc.
Mã nguồn gốc: https://github.com/acasoq-web/BananaV (tag `v0.4.0`).
Repo này chứa catalog dịch (`vi.rs`), script áp dụng
(`apply_viet_hoa.py`) và workflow build
(`.github/workflows/build-windows.yml`) — workflow clone mã nguồn gốc,
áp bản dịch, build và đóng gói installer Inno Setup.

Mặc định mở app bằng tiếng Việt; đổi lại English trong
Options › Preferences (Tùy chọn › Cài đặt).

Giấy phép: GPL-3.0-or-later (xem `LICENSE`), như dự án gốc.
Installer chưa ký số: Windows SmartScreen có thể cảnh báo —
chọn **More info → Run anyway** nếu tin tưởng nguồn này.

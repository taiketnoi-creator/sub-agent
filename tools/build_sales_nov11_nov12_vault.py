#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_sales_nov11_nov12_vault.py — Kết xuất & Lên lịch 9 Bài Ảnh Vuông 1:1 (Minimal Pop-Bold Typography)
Cho 3 Page Bán Hàng Affiliate (Phòng Trọ Hết Cứu, Ký Túc Xá Có Biến, Hội Deadline)
Khung giờ: 11/11 20:00 (Sale Đôi 11/11), 12/11 11:45, 12/11 20:00.
- 100% chuẩn Minimal Pop-Bold Typography (2 dòng chữ chính siêu dày + 3 nhãn Pill ngắn đáy ảnh).
- 100% ĐÓNG BĂNG VIDEO BÁN HÀNG (chỉ đăng ảnh vuông 1:1).
- 100% gắn Pinned Comment #1 chứa link Shopee Affiliate chính chủ (SHOPEE_AFFILIATE_ID=17395830088).
"""

import argparse
import datetime as dt
import json
import shutil
import sys
import time
import urllib.parse
from pathlib import Path
from PIL import Image

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SUBAGENT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SUBAGENT_DIR / "tools"))

from render_vid_style_card import render_html_to_image
from render_sales_bold_editorial import clean_photo_zones_to_data_uri, build_bold_sales_card_html
from zero_repost_gate import verify_fresh_content, record_published_content

VN_TZ = dt.timezone(dt.timedelta(hours=7))
AFF_ID = "17395830088"
VAULT_DIR = SUBAGENT_DIR / "campaigns" / "2026-11-11" / "sales-nov11-nov12-vault"
RAW_DIR = VAULT_DIR / "raw"
FINAL_DIR = VAULT_DIR / "images"
QA_GRID_PATH = VAULT_DIR / "sales_nov11_nov12_9_qa_grid.jpg"
MANIFEST_PATH = VAULT_DIR / "manifest.json"

ARTIFACT_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\brain\8992b9c0-c4d5-4924-b4a5-680d3c99d348")

RAW_SOURCE_MAP = {
    "phongtro_10_ban_ui_hoi_nuoc_gap_gon_raw.jpg": ARTIFACT_DIR / "phongtro_10_ban_ui_hoi_nuoc_gap_gon_raw_1794396958743.jpg",
    "phongtro_11_tu_giay_gap_gon_nam_cham_raw.jpg": ARTIFACT_DIR / "phongtro_11_tu_giay_gap_gon_nam_cham_raw_1794397001699.jpg",
    "phongtro_12_voi_sen_tang_ap_loi_loc_raw.jpg": ARTIFACT_DIR / "phongtro_12_voi_sen_tang_ap_loi_loc_raw_1794397022438.jpg",
    "ktx_10_den_hoc_kep_giuong_pin_sac_raw.jpg": ARTIFACT_DIR / "ktx_10_den_hoc_kep_giuong_pin_sac_raw_1794396956875.jpg",
    "ktx_11_may_say_giay_khu_mui_gap_gon_raw.jpg": ARTIFACT_DIR / "ktx_11_may_say_giay_khu_mui_gap_gon_raw_1794396978382.jpg",
    "ktx_12_gio_treo_dau_giuong_khung_sat_raw.jpg": ARTIFACT_DIR / "ktx_12_gio_treo_dau_giuong_khung_sat_raw_1794397000351.jpg",
    "deadline_10_cu_sac_nhanh_gan_65w_raw.jpg": ARTIFACT_DIR / "deadline_10_cu_sac_nhanh_gan_65w_raw_1794396968023.jpg",
    "deadline_11_ban_ke_chan_cong_thai_hoc_raw.jpg": ARTIFACT_DIR / "deadline_11_ban_ke_chan_cong_thai_hoc_raw_1794396990393.jpg",
    "deadline_12_de_ham_nong_ca_phe_thong_minh_raw.jpg": ARTIFACT_DIR / "deadline_12_de_ham_nong_ca_phe_thong_minh_raw_1794397009760.jpg",
}


def build_shopee_link(keyword: str, sub_id: str) -> str:
    origin = f"https://shopee.vn/search?keyword={urllib.parse.quote(keyword)}"
    return f"https://s.shopee.vn/an_redir?origin_link={urllib.parse.quote(origin, safe='')}&affiliate_id={AFF_ID}&sub_id={sub_id}"


SALES_ITEMS_SPEC = [
    # ------------------------------------------------------------------
    # 1. PHÒNG TRỌ HẾT CỨU (1442323328956326)
    # ------------------------------------------------------------------
    {
        "page_id": "1442323328956326",
        "page_name": "Phòng Trọ Hết Cứu",
        "sku_code": "PT-STEAMER-FOLD-1111",
        "slot_dt": "2026-11-11 20:00",
        "raw_file": "phongtro_10_ban_ui_hoi_nuoc_gap_gon_raw.jpg",
        "out_file": "phongtro_10_ban_ui_hoi_nuoc_gap_gon_bold.jpg",
        "accent_hex": "#FF3D00",
        "accent_dark_hex": "#9A1B00",
        "page_badge": "PHẲNG ÁO TRONG 15S",
        "title_line1": "BÀN ỦI HƠI NƯỚC",
        "title_highlight": "GẤP GỌN PHẲNG TRONG 15S",
        "spec_pills": [],
        "macro_points": [],
        "detail_items": [
            ("TAY CẦM GẤP 90°", ""),
            ("BÌNH NƯỚC THÁO RỜI", ""),
            ("PHUN HƠI NÓNG 30S", ""),
        ],
        "shopee_kw": "ban ui hoi nuoc cam tay gap gon mini du lich",
        "sub_id": "phongtro-1111-steamerfold-pin-img",
        "caption": (
            "Sáng vội đi làm đi học mở tủ quần áo phòng trọ ra thấy chiếc sơ mi nhăn nhúm như lò xo, mà bày cái cầu là cồng kềnh ra giữa phòng 15m² thì hết sạch lối đi!\n\n"
            "Treo thẳng áo lên móc rồi lướt nhẹ chiếc Bàn Ủi Hơi Nước Cầm Tay Gấp Gọn Phun Hơi Nóng 30 Giây này là phẳng phiu tươm tất ngay trước khi ra cửa:\n"
            "✨ Làm nóng siêu tốc chỉ trong 25–30 giây: Luồng hơi nước áp lực mạnh xuyên sâu làm mềm sợi vải sơ mi, quần âu, váy lụa mà không lo cháy bóng vải.\n"
            "✨ Thiết kế cổ gập 90° nhỏ gọn bằng bàn tay, cất gọn trong ngăn kéo bàn trọ hoặc bỏ vali mang về quê cực tiện.\n"
            "✨ Mặt đế phủ men gốm lướt êm mượt cả khi ủi đứng trên móc lẫn ủi nằm trên nệm.\n\n"
            "💬 Mỗi sáng trước khi đi làm bạn hay ủi đồ từ tối hôm trước hay sáng dậy mới ủi vội? Săn ngay deal sale 11/11 bàn ủi hơi nước gấp gọn dưới bình luận đầu tiên nha! 👇"
        ),
    },
    {
        "page_id": "1442323328956326",
        "page_name": "Phòng Trọ Hết Cứu",
        "sku_code": "PT-SHOE-CABINET-1211",
        "slot_dt": "2026-11-12 11:45",
        "raw_file": "phongtro_11_tu_giay_gap_gon_nam_cham_raw.jpg",
        "out_file": "phongtro_11_tu_giay_gap_gon_nam_cham_bold.jpg",
        "accent_hex": "#0066FF",
        "accent_dark_hex": "#003D99",
        "page_badge": "GÓC CỬA GỌN ĐẸP",
        "title_line1": "TỦ GIÀY GẤP GỌN",
        "title_highlight": "CỬA TRONG HÚT NAM CHÂM",
        "spec_pills": [],
        "macro_points": [],
        "detail_items": [
            ("KHUNG XẾP LIỀN KHỐI", ""),
            ("CỬA HÚT NAM CHÂM", ""),
            ("NÓC TỦ CHỊU TẢI NẶNG", ""),
        ],
        "shopee_kw": "tu giay nhua gap gon cua trong suot nam cham",
        "sub_id": "phongtro-1211-shoecabinet-pin-img",
        "caption": (
            "Ngay cửa ra vào phòng trọ xếp 5–7 đôi giày dép lộn xộn vừa bám bụi bẩn, vừa ám mùi ẩm mốc khắp phòng kín máy lạnh!\n\n"
            "Biến góc cửa phòng trọ đẹp như showroom chỉ trong 2 phút với chiếc Tủ Giày Gấp Gọn Liền Khối Cửa Trong Hút Nam Châm này:\n"
            "✨ Cơ chế kéo giãn liền khối thông minh: Mở thùng kéo nhẹ 1 cái là lên dáng cả tủ 5–6 tầng cứng cáp, không phải ngồi lắp từng mảnh nhựa đau cả tay.\n"
            "✨ Cửa nhựa Acrylic màu trà trong suốt kèm chốt nam châm đóng kín khít: Chống bụi, ngăn mùi giày tuyệt đối và nhìn thấy ngay đôi cần mang.\n"
            "✨ Chuyển trọ chỉ cần gập phẳng lại dày đúng 10cm kẹp sau xe máy nhẹ tênh!\n\n"
            "💬 Giày dép ở phòng trọ bạn đang để kệ hở hay tủ kín có cửa che bụi? Xem ngay link tủ giày gấp gọn chính hãng tại bình luận đầu tiên nhé! 👇"
        ),
    },
    {
        "page_id": "1442323328956326",
        "page_name": "Phòng Trọ Hết Cứu",
        "sku_code": "PT-FILTER-SHOWER-1211",
        "slot_dt": "2026-11-12 20:00",
        "raw_file": "phongtro_12_voi_sen_tang_ap_loi_loc_raw.jpg",
        "out_file": "phongtro_12_voi_sen_tang_ap_loi_loc_bold.jpg",
        "accent_hex": "#00A859",
        "accent_dark_hex": "#065F46",
        "page_badge": "NƯỚC MẠNH SẠCH CẶN",
        "title_line1": "VÒI SEN TĂNG ÁP",
        "title_highlight": "LÕI LỌC PP SẠCH CẶN BẨN",
        "spec_pills": [],
        "macro_points": [],
        "detail_items": [
            ("LÕI BÔNG LỌC RỈ SÉT", ""),
            ("NÚT BẤM NGẮT NƯỚC", ""),
            ("3 CHẾ ĐỘ PHUN ÊM", ""),
        ],
        "shopee_kw": "voi sen tang ap co loi loc nuoc pp nut tat mo",
        "sub_id": "phongtro-1211-filtershower-pin-img",
        "caption": (
            "Ở phòng trọ tầng cao bồn nước yếu chảy rỉ rả từng giọt, lại thêm đường ống sắt lâu năm đóng cặn vàng khiến da lưng dễ nổi mụn và tóc khô xơ!\n\n"
            "Thay ngay đầu vòi cũ trong 30 giây bằng chiếc Vòi Sen Tăng Áp Tích Hợp Lõi Lọc Bông PP Đa Tầng này là tắm sướng như khách sạn:\n"
            "✨ Mặt sen Inox đục lỗ vi điểm Laser siêu nhỏ giúp nén áp lực nước mạnh gấp 3 lần mà tia nước phun ra vẫn mịn êm không rát da.\n"
            "✨ Thân vòi trong suốt chứa lõi bông PP nén chặt giữ lại cặn rỉ sét, bùn đất — nhìn bằng mắt thường thấy lõi chuyển vàng là biết lọc sạch cỡ nào.\n"
            "✨ Tích hợp nút gạt tắt/mở nước ngay trên tay cầm cực tiện khi đang xoa dầu gội.\n\n"
            "💬 Nước nhà tắm phòng trọ bạn hiện đang chảy mạnh hay yếu xìu giờ cao điểm tối? Săn ngay bộ vòi sen tăng áp kèm lõi lọc ở bình luận đầu tiên nha! 👇"
        ),
    },

    # ------------------------------------------------------------------
    # 2. KÝ TÚC XÁ CÓ BIẾN (1421270697727753)
    # ------------------------------------------------------------------
    {
        "page_id": "1421270697727753",
        "page_name": "Ký Túc Xá Có Biến",
        "sku_code": "KTX-CLIP-LAMP-1111",
        "slot_dt": "2026-11-11 20:00",
        "raw_file": "ktx_10_den_hoc_kep_giuong_pin_sac_raw.jpg",
        "out_file": "ktx_10_den_hoc_kep_giuong_pin_sac_bold.jpg",
        "accent_hex": "#FF6B00",
        "accent_dark_hex": "#9A3412",
        "page_badge": "ÔN THI SAU 23H ĐÊM",
        "title_line1": "ĐÈN HỌC KẸP GIƯỜNG",
        "title_highlight": "PIN SẠC DỊU MẮT 3 MÀU",
        "spec_pills": [],
        "macro_points": [],
        "detail_items": [
            ("CHÂN KẸP ĐỆM ÊM", ""),
            ("CẢM ỨNG 3 MÀU SÁNG", ""),
            ("SẠC TYPE-C DÙNG LÂU", ""),
        ],
        "shopee_kw": "den hoc tich dien kep ban kep giuong chong can 3 mau anh sang",
        "sub_id": "ktx-1111-cliplamp-pin-img",
        "caption": (
            "Đúng 23h đêm KTX tắt điện hành lang đi ngủ mà mai kiểm tra giữa kỳ rồi, bật đèn trần thì cả phòng chói mắt không ngủ được, soi đèn flash điện thoại thì nhức mắt kinh khủng!\n\n"
            "Bảo bối sống còn mùa thi của sinh viên KTX chính là chiếc Đèn Học Tích Điện Kẹp Thành Giường Chống Chói 3 Chế Độ Sáng này:\n"
            "✨ Chân kẹp lót đệm cao su ngoạm chắc vào thành giường tầng sắt hoặc mép bàn gập, cổ ngỗng xoay dẻo 360° gom vùng sáng gọn đúng trang vở của bạn.\n"
            "✨ Chóa tán quang tổ ong lọc ánh sáng xanh, đổi 3 màu Trắng – Vàng – Trung tính êm dịu không làm chói mắt bạn giường bên.\n"
            "✨ Pin sạc Type-C dung lượng lớn dùng không dây suốt nhiều buổi tối ôn thi.\n\n"
            "💬 Ở phòng KTX của bạn mấy giờ là cả phòng tắt đèn lớn đi ngủ? Săn ngay deal 11/11 đèn kẹp giường tích điện tại bình luận đầu tiên nhé! 👇"
        ),
    },
    {
        "page_id": "1421270697727753",
        "page_name": "Ký Túc Xá Có Biến",
        "sku_code": "KTX-SHOE-DRYER-1211",
        "slot_dt": "2026-11-12 11:45",
        "raw_file": "ktx_11_may_say_giay_khu_mui_gap_gon_raw.jpg",
        "out_file": "ktx_11_may_say_giay_khu_mui_gap_gon_bold.jpg",
        "accent_hex": "#6D28D9",
        "accent_dark_hex": "#4C1D95",
        "page_badge": "GIÀY KHÔ THƠM SẠCH",
        "title_line1": "MÁY SẤY GIÀY MINI",
        "title_highlight": "KHỬ MÙI TIA TÍM GẤP GỌN",
        "spec_pills": [],
        "macro_points": [],
        "detail_items": [
            ("GẤP PHẲNG GỌN NHẸ", ""),
            ("HẸN GIỜ TỰ NGẮT", ""),
            ("ỐNG SẤY KÉO DÀI", ""),
        ],
        "shopee_kw": "may say giay khu mui tia uv gap gon hen gio tu ngat",
        "sub_id": "ktx-1211-shoedryer-pin-img",
        "caption": (
            "Đi học thể dục hay dầm mưa về KTX mà ban công khu nội trú thiếu nắng, đôi sneaker phơi 3 ngày vẫn ẩm xìu và bốc mùi chua cực kỳ ngại khi cởi giày ở phòng chung!\n\n"
            "Chỉ cần đặt đôi giày lên chiếc Máy Sấy Giày Khử Mùi Gấp Gọn Tỏa Nhiệt Ấm 360° này trước khi đi ngủ là sáng mai khô cong thơm tho:\n"
            "✨ Luồng gió ấm ổn định 48°C luân chuyển đều từ mũi giày tới gót giày, làm khô nhanh mà không bao giờ làm bong keo hay co form giày vải, giày da.\n"
            "✨ Hỗ trợ khử mùi ẩm mồ hôi hiệu quả, giữ tất và giày luôn khô thoáng sạch khuẩn.\n"
            "✨ Công suất siêu tiết kiệm điện chuẩn an toàn KTX, dùng xong gập phẳng 90° đút vừa ngăn kéo tủ sắt.\n\n"
            "💬 Mỗi lần mưa ướt giày ở KTX bạn hay nhét giấy báo hay mang quạt ra thổi? Xem ngay máy sấy giày gấp gọn giá sinh viên dưới bình luận đầu tiên nha! 👇"
        ),
    },
    {
        "page_id": "1421270697727753",
        "page_name": "Ký Túc Xá Có Biến",
        "sku_code": "KTX-BEDSIDE-CADDY-1211",
        "slot_dt": "2026-11-12 20:00",
        "raw_file": "ktx_12_gio_treo_dau_giuong_khung_sat_raw.jpg",
        "out_file": "ktx_12_gio_treo_dau_giuong_khung_sat_bold.jpg",
        "accent_hex": "#0284C7",
        "accent_dark_hex": "#075985",
        "page_badge": "KỆ ĐẦU GIƯỜNG TẦNG",
        "title_line1": "GIỎ TREO GIƯỜNG TẦNG",
        "title_highlight": "KHUNG SẮT ĐỰNG LAPTOP",
        "spec_pills": [],
        "macro_points": [],
        "detail_items": [
            ("MÓC SẮT CHỊU 10KG", ""),
            ("NGĂN CHIA ĐỰNG IPAD", ""),
            ("MÓC TREO + TÚI NƯỚC", ""),
        ],
        "shopee_kw": "gio vai treo dau giuong tang khung sat cho sinh vien ktx",
        "sub_id": "ktx-1211-bedsidecaddy-pin-img",
        "caption": (
            "Nằm giường tầng 2 KTX mỗi lần muốn cất laptop, kính cận, điện thoại hay chai nước là phải leo cầu thang lên xuống mỏi nhừ cả chân, để luôn trên nệm thì ngủ quên đạp rơi vỡ màn hình!\n\n"
            "Móc ngay chiếc Giỏ Vải Canvas Khung Sắt Treo Đầu Giường Tầng Đa Ngăn này vào thanh chắn giường là có ngay chiếc 'tủ đầu giường' siêu xịn:\n"
            "✨ Khung sắt sơn tĩnh điện chữ U dày dặn chịu tải tới 10kg: Bỏ cả chiếc laptop 14–15 inch, iPad, giáo trình dày và bình nước vẫn vững chãi không xệ.\n"
            "✨ Vải bố Canvas đứng form chia nhiều ngăn nhỏ đựng điện thoại, khăn giấy, son dưỡng kèm móc treo tai nghe tiện lợi.\n"
            "✨ Đưa tay nhẹ một cái là lấy được đồ ngay trên giường tầng 2!\n\n"
            "💬 Hiện tại nằm giường tầng KTX bạn đang để điện thoại và mắt kính ở góc nệm hay có giỏ treo riêng? Săn ngay giỏ treo khung sắt tại bình luận đầu tiên nhé! 👇"
        ),
    },

    # ------------------------------------------------------------------
    # 3. HỘI DEADLINE (1407231352464711)
    # ------------------------------------------------------------------
    {
        "page_id": "1407231352464711",
        "page_name": "Hội Deadline",
        "sku_code": "DL-GAN-65W-1111",
        "slot_dt": "2026-11-11 20:00",
        "raw_file": "deadline_10_cu_sac_nhanh_gan_65w_raw.jpg",
        "out_file": "deadline_10_cu_sac_nhanh_gan_65w_bold.jpg",
        "accent_hex": "#E11D48",
        "accent_dark_hex": "#881337",
        "page_badge": "1 CỦ CÂN CẢ BALO",
        "title_line1": "CỦ SẠC NHANH GAN 65W",
        "title_highlight": "3 CỔNG GỌN TRONG LÒNG TAY",
        "spec_pills": [],
        "macro_points": [],
        "detail_items": [
            ("CHÂN CẮM GẬP GỌN", ""),
            ("NHỎ BẰNG HỘP TAI NGHE", ""),
            ("SẠC CẢ LAPTOP & ĐT", ""),
        ],
        "shopee_kw": "cu sac nhanh gan 65w 3 cong type c cho laptop dien thoai",
        "sub_id": "deadline-1111-gan65w-pin-img",
        "caption": (
            "Mỗi lần vác balo ra quán cà phê chạy deadline hay đi công tác là phải mang theo cục gạch sạc laptop nặng trịch cộng thêm 2 củ sạc điện thoại, dây nhợ rối tung cả ngăn túi!\n\n"
            "Tối giản toàn bộ hành trang đi làm chỉ với 1 chiếc Củ Sạc Nhanh Công Nghệ GaN 65W Đa Cổng Nhỏ Bằng Hộp Tai Nghe này:\n"
            "✨ Công suất thực 65W chuẩn PD: Cắm 1 cổng sạc đầy pin MacBook / Laptop văn phòng Type-C nhanh thần tốc, hoặc chia điện thông minh sạc cùng lúc Laptop + Điện thoại + Tai nghe.\n"
            "✨ Chip bán dẫn GaN thế hệ mới giúp thu nhỏ kích thước hơn 50% và kiểm soát nhiệt độ mát mẻ suốt cả ngày cắm sạc.\n"
            "✨ Chân cắm gập 90° gọn gàng không làm trầy xước máy tính bảng và điện thoại trong balo.\n\n"
            "💬 Trong balo đi làm hằng ngày bạn đang phải mang mấy củ sạc khác nhau? Săn ngay deal sale 11/11 củ sạc GaN 65W chính hãng dưới bình luận đầu tiên nha! 👇"
        ),
    },
    {
        "page_id": "1407231352464711",
        "page_name": "Hội Deadline",
        "sku_code": "DL-FOOTREST-ERGO-1211",
        "slot_dt": "2026-11-12 11:45",
        "raw_file": "deadline_11_ban_ke_chan_cong_thai_hoc_raw.jpg",
        "out_file": "deadline_11_ban_ke_chan_cong_thai_hoc_bold.jpg",
        "accent_hex": "#0066FF",
        "accent_dark_hex": "#1E3A8A",
        "page_badge": "NGỒI 8H HẾT TÊ CHÂN",
        "title_line1": "BÀN KÊ CHÂN GẦM BÀN",
        "title_highlight": "CON LĂN MASSAGE ĐỠ MỎI",
        "spec_pills": [],
        "macro_points": [],
        "detail_items": [
            ("CHỈNH 6 MỨC ĐỘ NGHIÊNG", ""),
            ("CON LĂN MASSAGE CHÂN", ""),
            ("ĐẾ CAO SU BÁM SÀN", ""),
        ],
        "shopee_kw": "ke chan cong thai hoc van phong duoi gam ban co con lan massage",
        "sub_id": "deadline-1211-footrest-pin-img",
        "caption": (
            "Ghế văn phòng hơi cao khiến bàn chân lơ lửng hoặc phải vắt chéo chân suốt 8 tiếng làm việc, chiều về là tê cứng bắp chân và đau mỏi thắt lưng kinh khủng!\n\n"
            "Đặt ngay chiếc Bàn Kê Chân Công Thái Học Tích Hợp Con Lăn Massage Lòng Bàn Chân này dưới gầm bàn làm việc là tư thế ngồi chuẩn chỉnh tức thì:\n"
            "✨ Nâng đỡ góc đầu gối và cổ chân về chuẩn 90° công thái học, giảm áp lực tì đè lên mặt dưới đùi và cột sống lưng dưới.\n"
            "✨ Bề mặt hạt sỏi nổi kết hợp 3 trục con lăn mượt mà: Đang ngồi gõ báo cáo tháo giày lăn nhẹ lòng bàn chân cực kỳ thư giãn và tỉnh táo.\n"
            "✨ Điều chỉnh linh hoạt 6 mức chiều cao & góc nghiêng kèm chân đế cao su bám chặt mặt sàn văn phòng.\n\n"
            "💬 Khi ngồi máy tính lâu bạn có hay có thói quen vắt chéo chân hoặc co chân lên ghế không? Trải nghiệm ngay bàn kê chân công thái học tại bình luận đầu tiên nhé! 👇"
        ),
    },
    {
        "page_id": "1407231352464711",
        "page_name": "Hội Deadline",
        "sku_code": "DL-MUG-WARMER-1211",
        "slot_dt": "2026-11-12 20:00",
        "raw_file": "deadline_12_de_ham_nong_ca_phe_thong_minh_raw.jpg",
        "out_file": "deadline_12_de_ham_nong_ca_phe_thong_minh_bold.jpg",
        "accent_hex": "#0D9488",
        "accent_dark_hex": "#115E59",
        "page_badge": "TRÀ ẤM SUỐT ĐÊM ĐÔNG",
        "title_line1": "ĐẾ HÂM NÓNG CÀ PHÊ",
        "title_highlight": "GIỮ ẤM 55°C TỰ ĐỘNG BẬT",
        "spec_pills": [],
        "macro_points": [],
        "detail_items": [
            ("VIỀN MỎNG MẶT KÍNH", ""),
            ("CẢM BIẾN ĐẶT LY TỰ BẬT", ""),
            ("KÈM CỐC SỨ ĐÁY PHẲNG", ""),
        ],
        "shopee_kw": "de ham nong ca phe tra sua 55 do kem coc su cao cap",
        "sub_id": "deadline-1211-mugwarmer-pin-img",
        "caption": (
            "Trời chuyển lạnh pha tách cà phê nóng hay trà gừng mật ong để cạnh laptop, mải tập trung chạy deadline 15 phút quay ra uống thì đã nguội ngắt mất ngon!\n\n"
            "Giữ từng ngụm trà, cà phê, sữa hạt luôn ấm nóng vừa miệng suốt cả ca làm việc với Bộ Đế Điện Hâm Nóng 55°C Kèm Cốc Sứ Cao Cấp này:\n"
            "✨ Mặt kính vi tinh thể dẫn nhiệt nhanh và giữ nhiệt độ ổn định quanh mức vàng 55°C — uống bất cứ lúc nào cũng ấm áp mà không lo bỏng môi.\n"
            "✨ Công tắc cảm biến trọng lực thông minh dưới đáy: Đặt cốc xuống tự động gia nhiệt, nhấc cốc lên tự ngắt điện an toàn tuyệt đối.\n"
            "✨ Tương thích đa dạng chất liệu từ cốc sứ, ly thủy tinh chịu nhiệt tới hộp sữa giấy.\n\n"
            "💬 Mùa se lạnh ngồi làm việc tối bạn thích nhâm nhi trà gừng nóng, cacao nóng hay cà phê sữa ấm? Xem ngay bộ đế hâm nóng sang xịn ở bình luận đầu tiên nha! 👇"
        ),
    },
]


def stage_raw_files() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for dst_name, src_path in RAW_SOURCE_MAP.items():
        dst_path = RAW_DIR / dst_name
        if src_path.exists():
            shutil.copy2(src_path, dst_path)


def build_qa_grid_9(image_paths: list[Path], out_grid: Path) -> None:
    cols, rows = 3, 3
    cell = 360
    canvas = Image.new("RGB", (cols * cell, rows * cell), (15, 23, 42))
    for idx, p in enumerate(image_paths[:9]):
        with Image.open(p) as im:
            thumb = im.convert("RGB").resize((cell - 10, cell - 10), Image.Resampling.LANCZOS)
            x = (idx % cols) * cell + 5
            y = (idx // cols) * cell + 5
            canvas.paste(thumb, (x, y))
    canvas.save(out_grid, format="JPEG", quality=93, optimize=True)


def publish_and_schedule_sales_9(manifest_items: list[dict]) -> list[dict]:
    import requests
    from mama_auto_scheduler_engine import load_vault, graph_post

    pages = load_vault()
    now_ts = int(dt.datetime.now(VN_TZ).timestamp())

    for item in manifest_items:
        pid = item["page_id"]
        tok = pages[pid]["access_token"]
        img_path = Path(item["image_path"])

        ok_fresh, reason = verify_fresh_content(pid, img_path, item["caption"])
        if not ok_fresh:
            print(f"🛑 [Zero-Repost Gate] Chặn bài {item['sku_code']}: {reason}", flush=True)
            item["status"] = "BLOCKED_ZERO_REPOST"
            item["error"] = reason
            continue

        dt_obj = dt.datetime.strptime(item["slot_dt"], "%Y-%m-%d %H:%M").replace(tzinfo=VN_TZ)
        sched_ts = int(dt_obj.timestamp())
        if sched_ts <= now_ts + 900:
            sched_ts = 0

        data = {"caption": item["caption"], "access_token": tok}
        if sched_ts > 0:
            data["published"] = "false"
            data["scheduled_publish_time"] = str(sched_ts)
        else:
            data["published"] = "true"

        with open(img_path, "rb") as f:
            r = requests.post(
                f"https://graph.facebook.com/v22.0/{pid}/photos",
                data=data,
                files={"source": (img_path.name, f, "image/jpeg")},
                timeout=90,
            )
        res = r.json()
        post_id = res.get("post_id") or res.get("id", "")
        cmt_id = ""
        if post_id:
            record_published_content(
                page_id=pid,
                media_path=img_path,
                caption=item["caption"],
                post_id=str(post_id),
            )
            c_res = graph_post(f"{post_id}/comments", tok, {"message": item["pinned_cmt"]})
            cmt_id = c_res.get("id", "")
            item["status"] = "LIVE_PUBLISHED" if sched_ts == 0 else "SCHEDULED"
            item["post_id"] = post_id
            item["comment_id"] = cmt_id
            print(f"✅ [{item['page_name']} | {item['sku_code']}] {item['status']} ({item['slot_dt']}) -> post_id={post_id} | cmt_id={cmt_id}", flush=True)
        else:
            item["status"] = "ERROR"
            item["error"] = res
            print(f"❌ [{item['sku_code']}] Lỗi: {res}", flush=True)
        time.sleep(1.1)
    return manifest_items


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--publish", action="store_true", help="Đăng/Hẹn giờ 9 bài lên 3 Page Bán Hàng")
    args = parser.parse_args()

    stage_raw_files()
    FINAL_DIR.mkdir(parents=True, exist_ok=True)
    rendered_paths = []
    manifest_items = []

    for idx, spec in enumerate(SALES_ITEMS_SPEC, 1):
        raw_p = RAW_DIR / spec["raw_file"]
        if not raw_p.exists():
            raise FileNotFoundError(f"Chưa có ảnh raw: {raw_p}")
        out_jpg = FINAL_DIR / spec["out_file"]
        uri, bg_col = clean_photo_zones_to_data_uri(raw_p, erase_legacy_text=False)
        html = build_bold_sales_card_html(
            bg_data_uri=uri,
            bg_css_color=bg_col,
            page_badge=spec["page_badge"],
            title_line1=spec["title_line1"],
            title_highlight=spec["title_highlight"],
            spec_pills=spec["spec_pills"],
            macro_points=spec["macro_points"],
            detail_items=spec["detail_items"],
            accent_hex=spec["accent_hex"],
            accent_dark_hex=spec["accent_dark_hex"],
            secondary_hex="#0F172A",
        )
        render_html_to_image(html, out_jpg, width=1080, height=1080)
        rendered_paths.append(out_jpg)

        shopee_url = build_shopee_link(spec["shopee_kw"], spec["sub_id"])
        pinned_cmt = (
            f"🛒 LINK CHÍNH HÃNG {spec['title_line1']} {spec['title_highlight']} GIÁ ƯU ĐÃI:\n"
            f"👉 Xem chi tiết & săn deal trên Shopee tại đây: {shopee_url}\n\n"
            f"ℹ️ [Affiliate Disclosure: Chia sẻ có thể mang lại khoản hoa hồng nhỏ giúp duy trì Page mà không làm thay đổi giá mua của bạn!]"
        )
        manifest_items.append({
            "index": idx,
            "page_id": spec["page_id"],
            "page_name": spec["page_name"],
            "sku_code": spec["sku_code"],
            "slot_dt": spec["slot_dt"],
            "image_path": str(out_jpg),
            "shopee_url": shopee_url,
            "caption": spec["caption"],
            "pinned_cmt": pinned_cmt,
        })
        print(f"  ✔ [{idx:02d}/09] Đã kết xuất ảnh Minimal Pop-Bold Typography: {out_jpg.name}", flush=True)

    build_qa_grid_9(rendered_paths, QA_GRID_PATH)
    print(f"🖼️ Đã tạo bảng QA Grid 9 ảnh bán hàng tại: {QA_GRID_PATH}", flush=True)

    if args.publish:
        manifest_items = publish_and_schedule_sales_9(manifest_items)

    MANIFEST_PATH.write_text(json.dumps(manifest_items, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"📄 Đã lưu Manifest tại: {MANIFEST_PATH}", flush=True)


if __name__ == "__main__":
    main()

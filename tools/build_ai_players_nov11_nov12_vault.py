#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_ai_players_nov11_nov12_vault.py — Kết xuất & Lên lịch 8 Bài Ảnh Độc Bản Zero-Clone (Cards 18..25)
Cho Fanpage "AI Players - Người chơi hệ AI" (1022527194267367) ngày 11/11 – 12/11/2026.
- 100% bám sát Định vị: Hệ Sinh Thái Subagent Cá Nhân & Doanh Nghiệp Toàn Diện — Nhận Xây Dựng Đội Ngũ Subagent May Đo 1:1.
- 100% Kiến trúc không gian + Bảng màu + Đồ họa SVG độc bản (< 58% qua verify_zero_clone_images).
- 100% gắn Pinned Comment #1 kép (Đặt lịch tư vấn 1:1 + Link Nhóm Zalo VIP https://zalo.me/g/fzxvbf259).
"""

import argparse
import datetime as dt
import json
import sys
import time
from pathlib import Path
from PIL import Image

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SUBAGENT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SUBAGENT_DIR / "tools"))

from render_vid_style_card import get_local_fonts_css, render_html_to_image
from zero_repost_gate import verify_zero_clone_images, verify_fresh_content, record_published_content

AI_PAGE_ID = "1022527194267367"
ZALO_URL = "https://zalo.me/g/fzxvbf259"
VN_TZ = dt.timezone(dt.timedelta(hours=7))

OUT_ROOT = SUBAGENT_DIR / "campaigns" / "2026-11-11" / "ai-players-nov11-nov12-vault"
IMAGES_DIR = OUT_ROOT / "images"
QA_GRID_PATH = OUT_ROOT / "subagent_nov11_nov12_8_images_qa_grid.jpg"
MANIFEST_PATH = OUT_ROOT / "subagent_nov11_nov12_8_images_manifest.json"


def _base_css(bg_css: str) -> str:
    font_css = get_local_fonts_css()
    return f"""
    {font_css}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      width: 1080px; height: 1080px; overflow: hidden;
      font-family: 'Be Vietnam Pro', 'Montserrat', sans-serif;
      color: #FFFFFF; position: relative;
      -webkit-font-smoothing: antialiased;
      {bg_css}
    }}
    """


# ---------------------------------------------------------------------------
# CARD 18: Circular Orbital Radar 8 Satellites (Lime #CCFF00 on Deep Carbon)
# ---------------------------------------------------------------------------
def build_c18_ecom_mega_sale_radar() -> str:
    bg = "background: radial-gradient(circle at 50% 54%, rgba(204,255,0,0.22) 0%, transparent 56%), #06090F;"
    satellites = [
        (540, 240, "01. SĂN TREND", "Quét mã hot 11/11"),
        (795, 330, "02. KỊCH BẢN", "Hook 3s chốt đơn"),
        (885, 555, "03. ĐỒ HỌA AI", "Ảnh & Video 1:1"),
        (795, 780, "04. LỊCH ĐĂNG", "Phủ 4 kênh giờ vàng"),
        (540, 865, "05. GHIM LINK", "Tự gắn Sub_ID #1"),
        (285, 780, "06. TRỰC PAGE", "Bắt khách 24/7"),
        (195, 555, "07. SEEDING", "Kéo phễu tự nhiên"),
        (285, 330, "08. ĐỐI SOÁT", "Báo cáo lãi lỗ 8h"),
    ]
    sat_html = ""
    spokes_svg = ""
    for sx, sy, stitle, sdesc in satellites:
        spokes_svg += f'<line x1="540" y1="555" x2="{sx}" y2="{sy}" stroke="#CCFF00" stroke-width="2.5" stroke-dasharray="7 6" opacity="0.55"/>'
        sat_html += f"""
        <div style="position:absolute; left:{sx-108}px; top:{sy-46}px; width:216px; height:92px; background:#0E1624; border:2.5px solid #CCFF00; border-radius:20px; padding:12px 14px; text-align:center; box-shadow:0 10px 26px rgba(0,0,0,0.45);">
          <div style="color:#CCFF00; font-weight:900; font-size:17px;">{stitle}</div>
          <div style="color:#E2E8F0; font-weight:700; font-size:15px; margin-top:4px;">{sdesc}</div>
        </div>
        """
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{_base_css(bg)}</style></head><body>
      <div style="position:absolute; top:34px; left:48px; right:48px; display:flex; justify-content:space-between; align-items:center;">
        <div style="background:#CCFF00; color:#06090F; font-weight:900; font-size:18px; padding:8px 22px; border-radius:999px;">🛒 E-COMMERCE &amp; AFFILIATE // ĐỘI NGŨ SUBAGENT MÙA SALE</div>
        <div style="border:2px solid #CCFF00; color:#CCFF00; font-weight:800; font-size:16px; padding:6px 18px; border-radius:999px;">MAY ĐO 1:1</div>
      </div>
      <div style="position:absolute; top:94px; left:48px; right:48px; text-align:center; font-size:42px; font-weight:900; line-height:1.12;">
        BẢN ĐỒ <span style="color:#CCFF00;">8 SUBAGENT BÁN HÀNG</span> CHẠY TỰ ĐỘNG NGÀY SALE ĐÔI
      </div>
      <svg width="1080" height="1080" style="position:absolute; inset:0; pointer-events:none;">
        <circle cx="540" cy="555" r="315" fill="none" stroke="rgba(204,255,0,0.28)" stroke-width="2"/>
        <circle cx="540" cy="555" r="205" fill="none" stroke="rgba(204,255,0,0.4)" stroke-width="2" stroke-dasharray="10 8"/>
        {spokes_svg}
      </svg>
      {sat_html}
      <div style="position:absolute; left:405px; top:455px; width:270px; height:200px; background:linear-gradient(145deg,#CCFF00,#84CC16); color:#06090F; border-radius:34px; padding:22px; text-align:center; display:flex; flex-direction:column; justify-content:center; box-shadow:0 0 60px rgba(204,255,0,0.45);">
        <div style="font-size:16px; font-weight:900; background:#06090F; color:#CCFF00; padding:5px 12px; border-radius:999px; display:inline-block; margin:0 auto;">TRUNG TÂM CHỈ HUY</div>
        <div style="font-size:30px; font-weight:900; margin-top:10px; line-height:1.08;">TỔNG QUẢN<br>MAMA AI</div>
        <div style="font-size:15px; font-weight:800; margin-top:6px;">1 Người = 1 Phòng Thương Mại</div>
      </div>
      <div style="position:absolute; bottom:32px; left:48px; right:48px; background:#111B2E; border:2px solid #CCFF00; border-radius:20px; padding:16px 26px; display:flex; justify-content:space-between; align-items:center;">
        <div style="font-size:20px; font-weight:800;">🎯 Nhận thiết kế trọn gói Đội ngũ Subagent riêng cho Chủ Shop &amp; KOC</div>
        <div style="background:#CCFF00; color:#06090F; font-weight:900; font-size:19px; padding:10px 22px; border-radius:14px;">GÕ "SHOP8"</div>
      </div>
    </body></html>"""


# ---------------------------------------------------------------------------
# CARD 19: Split Day/Night Autopilot (Top-Left Amber #F59E0B / Bottom-Right Violet #8B5CF6)
# ---------------------------------------------------------------------------
def build_c19_night_shift_autopilot() -> str:
    bg = "background: linear-gradient(135deg, #1F1304 0%, #160D29 52%, #090514 100%);"
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{_base_css(bg)}</style></head><body>
      <svg width="1080" height="1080" style="position:absolute; inset:0;">
        <polygon points="0,0 1080,0 0,620" fill="rgba(245,158,11,0.14)"/>
        <polygon points="1080,1080 1080,290 0,1080" fill="rgba(139,92,246,0.20)"/>
        <line x1="0" y1="620" x2="1080" y2="290" stroke="#F59E0B" stroke-width="4" stroke-dasharray="14 10"/>
      </svg>
      <div style="position:absolute; top:38px; left:50px; background:#F59E0B; color:#1A0F02; font-weight:900; font-size:18px; padding:8px 22px; border-radius:999px;">🌙 CA ĐÊM TỰ HÀNH // 24/7 PERSONAL &amp; SME WORKFORCE</div>
      <div style="position:absolute; top:98px; left:50px; width:650px; font-size:44px; font-weight:900; line-height:1.1;">
        23H ĐÊM BẠN <span style="color:#FBBF24;">ĐI NGỦ</span>,<br>ĐỘI SUBAGENT <span style="color:#C084FC;">VÀO CA LÀM!</span>
      </div>

      <!-- Top-Left Human Resting Zone -->
      <div style="position:absolute; top:245px; left:50px; width:430px; background:#271907; border:3px solid #F59E0B; border-radius:28px; padding:26px;">
        <div style="color:#FBBF24; font-weight:900; font-size:19px;">😴 CHỦ NHÂN NGHỈ NGƠI (23:00 – 06:30)</div>
        <div style="font-size:28px; font-weight:900; margin-top:10px;">Tắt máy tính • Sạc lại năng lượng</div>
        <div style="font-size:18px; color:#FDE68A; margin-top:10px; line-height:1.45;">Không còn cảnh thức tới 2h sáng cày báo cáo, cắt video hay trả lời tin nhắn khách muộn.</div>
      </div>

      <!-- Bottom-Right Subagent Night Shift Stack -->
      <div style="position:absolute; top:405px; right:50px; width:535px; background:#191030; border:3.5px solid #A855F7; border-radius:32px; padding:28px; box-shadow:0 24px 60px rgba(139,92,246,0.35);">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <span style="background:#A855F7; color:#FFF; font-weight:900; font-size:17px; padding:6px 16px; border-radius:999px;">⚡ 4 TÁC VỤ CHẠY XUYÊN ĐÊM</span>
          <span style="color:#DDD6FE; font-weight:900; font-size:20px;">UPTIME 99.9%</span>
        </div>
        <div style="margin-top:18px; display:flex; flex-direction:column; gap:14px;">
          <div style="background:#261847; padding:16px 20px; border-radius:18px; border-left:6px solid #F59E0B;">
            <div style="font-size:21px; font-weight:900;">00:30 • Subagent Nghiên Cứu quét 100 nguồn dữ liệu</div>
          </div>
          <div style="background:#261847; padding:16px 20px; border-radius:18px; border-left:6px solid #38BDF8;">
            <div style="font-size:21px; font-weight:900;">02:00 • Subagent Nội Dung &amp; Edit dựng sẵn bài ngày mới</div>
          </div>
          <div style="background:#261847; padding:16px 20px; border-radius:18px; border-left:6px solid #34D399;">
            <div style="font-size:21px; font-weight:900;">04:00 • Subagent CSKH phản hồi khách hỏi giá khuya</div>
          </div>
          <div style="background:#261847; padding:16px 20px; border-radius:18px; border-left:6px solid #F472B6;">
            <div style="font-size:21px; font-weight:900;">07:00 • Tổng Quản gửi tóm tắt 6 dòng vào Zalo/Telegram</div>
          </div>
        </div>
      </div>

      <!-- Bottom-Left CTA Pill -->
      <div style="position:absolute; bottom:46px; left:50px; width:415px; background:linear-gradient(90deg,#F59E0B,#D97706); color:#140B00; border-radius:24px; padding:22px 24px;">
        <div style="font-size:17px; font-weight:900;">THIẾT KẾ ĐỘI SUBAGENT CÁ NHÂN &amp; SME</div>
        <div style="font-size:27px; font-weight:900; margin-top:4px;">BÌNH LUẬN "CADEM" ↓</div>
      </div>
    </body></html>"""


# ---------------------------------------------------------------------------
# CARD 20: 3-Column Olympic Podium (Emerald #10B981 on Deep Forest #03150E)
# ---------------------------------------------------------------------------
def build_c20_advisor_bds_finance_podium() -> str:
    bg = "background: radial-gradient(circle at 50% 20%, rgba(16,185,129,0.28) 0%, transparent 55%), #03150E;"
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{_base_css(bg)}</style></head><body>
      <div style="position:absolute; top:36px; left:50px; right:50px; text-align:center;">
        <span style="background:#10B981; color:#03150E; font-weight:900; font-size:18px; padding:8px 26px; border-radius:999px;">🏆 BỘ ĐỘI SUBAGENT CHO CHUYÊN GIA TƯ VẤN CÁ NHÂN</span>
        <div style="font-size:43px; font-weight:900; margin-top:18px; line-height:1.12;">
          ĐỘI NGŨ SUBAGENT CHO <span style="color:#34D399;">BẤT ĐỘNG SẢN, TÀI CHÍNH &amp; BẢO HIỂM</span>
        </div>
      </div>

      <!-- Left Podium Column -->
      <div style="position:absolute; left:50px; bottom:138px; width:305px; height:520px; background:#06291C; border:3px solid #10B981; border-radius:28px 28px 14px 14px; padding:26px; display:flex; flex-direction:column; justify-content:space-between;">
        <div>
          <div style="background:#041A12; color:#6EE7B7; font-weight:900; font-size:18px; padding:7px 14px; border-radius:12px; display:inline-block;">TRỤ CỘT #02</div>
          <div style="font-size:29px; font-weight:900; margin-top:14px; line-height:1.15;">Subagent Xây Thương Hiệu Cá Nhân</div>
          <div style="font-size:18px; color:#D1FAE5; margin-top:14px; line-height:1.45;">Tự động biến kiến thức thị trường thành 9 bài phân tích chuyên sâu &amp; Reels uy tín mỗi ngày.</div>
        </div>
        <div style="background:#10B981; color:#03150E; font-weight:900; font-size:20px; padding:14px; border-radius:16px; text-align:center;">HÚT KHÁCH CHỦ ĐỘNG</div>
      </div>

      <!-- Center Champion Podium (Tallest) -->
      <div style="position:absolute; left:387px; bottom:138px; width:306px; height:640px; background:linear-gradient(180deg,#10B981 0%,#047857 100%); color:#03150E; border:4px solid #A7F3D0; border-radius:32px 32px 14px 14px; padding:28px; display:flex; flex-direction:column; justify-content:space-between; box-shadow:0 24px 65px rgba(16,185,129,0.4);">
        <div>
          <div style="background:#03150E; color:#34D399; font-weight:900; font-size:18px; padding:8px 16px; border-radius:12px; display:inline-block;">👑 LÕI CHỐT HẸN #01</div>
          <div style="font-size:33px; font-weight:900; margin-top:16px; line-height:1.12;">Subagent Trợ Lý CRM &amp; Chăm Khách VIP</div>
          <div style="font-size:19px; font-weight:800; color:#042419; margin-top:16px; line-height:1.45;">Ghi nhớ sinh nhật, khẩu vị đầu tư, ngân sách từng khách; tự soạn bảng tính dòng tiền &amp; nhắc lịch follow-up đúng thời điểm vàng.</div>
        </div>
        <div style="background:#03150E; color:#34D399; font-weight:900; font-size:22px; padding:16px; border-radius:18px; text-align:center;">X3 TỶ LỆ GẶP HẸN 1:1</div>
      </div>

      <!-- Right Podium Column -->
      <div style="position:absolute; right:50px; bottom:138px; width:305px; height:470px; background:#06291C; border:3px solid #34D399; border-radius:28px 28px 14px 14px; padding:26px; display:flex; flex-direction:column; justify-content:space-between;">
        <div>
          <div style="background:#041A12; color:#6EE7B7; font-weight:900; font-size:18px; padding:7px 14px; border-radius:12px; display:inline-block;">TRỤ CỘT #03</div>
          <div style="font-size:29px; font-weight:900; margin-top:14px; line-height:1.15;">Subagent Đọc Hợp Đồng &amp; Pháp Lý</div>
          <div style="font-size:18px; color:#D1FAE5; margin-top:14px; line-height:1.45;">Tóm tắt điều khoản quan trọng &amp; lập bảng so sánh sản phẩm trực quan trong 30 giây.</div>
        </div>
        <div style="background:#059669; color:#FFF; font-weight:900; font-size:20px; padding:14px; border-radius:16px; text-align:center;">CHUẨN XÁC 100%</div>
      </div>

      <div style="position:absolute; bottom:36px; left:50px; right:50px; background:#073021; border:2px solid #34D399; border-radius:20px; padding:18px 28px; display:flex; justify-content:space-between; align-items:center;">
        <div style="font-size:21px; font-weight:800;">Nhận thiết kế Đội ngũ Subagent may đo riêng cho Chuyên gia Tư vấn</div>
        <div style="background:#34D399; color:#03150E; font-weight:900; font-size:20px; padding:10px 24px; border-radius:14px;">GÕ "CHUYENGIA"</div>
      </div>
    </body></html>"""


# ---------------------------------------------------------------------------
# CARD 21: Horizontal Waterfall Cost Bar Comparison (Coral Red #F43F5E vs Cyan #2DD4BF)
# ---------------------------------------------------------------------------
def build_c21_waterfall_roi_comparison() -> str:
    bg = "background: linear-gradient(180deg, #16070C 0%, #071318 100%);"
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{_base_css(bg)}</style></head><body>
      <div style="position:absolute; top:38px; left:52px; right:52px; display:flex; justify-content:space-between;">
        <span style="background:#F43F5E; color:#FFF; font-weight:900; font-size:18px; padding:8px 22px; border-radius:999px;">💰 BÀI TOÁN TÀI CHÍNH CEO // 12 THÁNG VẬN HÀNH</span>
        <span style="background:#2DD4BF; color:#041A17; font-weight:900; font-size:18px; padding:8px 22px; border-radius:999px;">TIẾT KIỆM > 80%</span>
      </div>
      <div style="position:absolute; top:96px; left:52px; right:52px; font-size:37px; font-weight:900; line-height:1.15;">
        THUÊ 3 NHÂN SỰ RỜI RẠC <span style="color:#FB7185;">(360 TRIỆU/NĂM)</span><br>HAY SỞ HỮU <span style="color:#2DD4BF;">ĐỘI SUBAGENT TRỌN GÓI?</span>
      </div>

      <!-- Old Cost Bar (Wide Red) -->
      <div style="position:absolute; top:238px; left:52px; right:52px; background:#260B14; border:3px solid #F43F5E; border-radius:28px; padding:26px 28px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <div style="font-size:26px; font-weight:900; color:#FDA4AF;">❌ MÔ HÌNH CŨ: THUÊ LẺ CONTENT + DESIGN + TRỰC PAGE</div>
          <div style="font-size:34px; font-weight:900; color:#F43F5E;">~360.000.000Đ/NĂM</div>
        </div>
        <div style="margin-top:18px; width:100%; height:44px; background:linear-gradient(90deg,#F43F5E,#E11D48); border-radius:14px; display:flex; align-items:center; padding:0 20px; font-weight:900; font-size:19px;">
          Tốn 2 tháng tuyển dụng • Nghỉ việc đột xuất mất quy trình • Chỉ làm 8h/ngày
        </div>
      </div>

      <!-- SVG Waterfall Drop Arrow -->
      <svg width="976" height="90" style="position:absolute; top:480px; left:52px;">
        <path d="M 488 8 L 488 68 M 468 48 L 488 72 L 508 48" stroke="#2DD4BF" stroke-width="6" fill="none" stroke-linecap="round"/>
        <rect x="330" y="20" width="316" height="44" rx="22" fill="#0D9488"/>
        <text x="488" y="49" text-anchor="middle" fill="#FFFFFF" font-size="20" font-weight="900" font-family="Be Vietnam Pro">CHUYỂN ĐỔI SANG SUBAGENT</text>
      </svg>

      <!-- New Subagent Asset Box (Compact Green Bar + 3 Asset Badges) -->
      <div style="position:absolute; top:585px; left:52px; right:52px; background:#072522; border:3.5px solid #2DD4BF; border-radius:30px; padding:30px; box-shadow:0 24px 60px rgba(45,212,191,0.28);">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <div style="font-size:27px; font-weight:900; color:#5EEAD4;">✅ ĐỘI NGŨ SUBAGENT MAY ĐO 1:1 (AI PLAYERS SETUP)</div>
          <div style="background:#2DD4BF; color:#041E1B; font-size:24px; font-weight:900; padding:8px 20px; border-radius:14px;">ĐẦU TƯ 1 LẦN</div>
        </div>
        <div style="margin-top:18px; width:24%; height:44px; background:linear-gradient(90deg,#2DD4BF,#10B981); color:#041E1B; border-radius:14px; display:flex; align-items:center; justify-content:center; font-weight:900; font-size:20px;">
          CHI PHÍ CHỈ ~18%
        </div>
        <div style="margin-top:22px; display:grid; grid-template-columns:1fr 1fr 1fr; gap:16px;">
          <div style="background:#0B3833; padding:18px; border-radius:18px;">
            <div style="color:#2DD4BF; font-weight:900; font-size:20px;">Sở Hữu Vĩnh Viễn</div>
            <div style="font-size:16px; color:#CCFBF1; margin-top:4px;">Bàn giao 100% mã nguồn &amp; Bộ não thứ 2</div>
          </div>
          <div style="background:#0B3833; padding:18px; border-radius:18px;">
            <div style="color:#2DD4BF; font-weight:900; font-size:20px;">Làm Việc 24/7/365</div>
            <div style="font-size:16px; color:#CCFBF1; margin-top:4px;">Không nghỉ phép, nhân bản công suất x10</div>
          </div>
          <div style="background:#0B3833; padding:18px; border-radius:18px;">
            <div style="color:#2DD4BF; font-weight:900; font-size:20px;">Đúng Quy Chuẩn</div>
            <div style="font-size:16px; color:#CCFBF1; margin-top:4px;">Cổng kiểm duyệt ≥ 9.0/10 trước khi đăng</div>
          </div>
        </div>
      </div>

      <div style="position:absolute; bottom:36px; left:52px; right:52px; display:flex; justify-content:space-between; align-items:center; background:#0F172A; border:2px solid #2DD4BF; border-radius:20px; padding:16px 28px;">
        <div style="font-size:20px; font-weight:800;">Nhận bảng dự toán &amp; Sơ đồ Đội ngũ Subagent riêng cho doanh nghiệp bạn</div>
        <div style="background:#2DD4BF; color:#041E1B; font-weight:900; font-size:19px; padding:10px 24px; border-radius:14px;">GÕ "TOIUU"</div>
      </div>
    </body></html>"""


# ---------------------------------------------------------------------------
# CARD 22: Left Audio Waveform Tower + Right 4 Staggered Action Cards (Sky #38BDF8)
# ---------------------------------------------------------------------------
def build_c22_meeting_secretary_pm() -> str:
    bg = "background: radial-gradient(circle at 18% 60%, rgba(56,189,248,0.28) 0%, transparent 52%), #040B17;"
    bars = ""
    heights = [36, 78, 124, 64, 152, 98, 48, 138, 88, 160, 72, 110, 54, 92]
    for i, h in enumerate(heights):
        y = 330 + i * 34
        bars += f'<rect x="{196 - h//2}" y="{y}" width="{h}" height="20" rx="10" fill="#38BDF8" opacity="0.9"/>'
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{_base_css(bg)}</style></head><body>
      <div style="position:absolute; top:38px; left:50px; right:50px; display:flex; justify-content:space-between;">
        <span style="background:#38BDF8; color:#040B17; font-weight:900; font-size:18px; padding:8px 22px; border-radius:999px;">🎙️ SUBAGENT THƯ KÝ HỌP &amp; QUẢN TRỊ DỰ ÁN 24/7</span>
        <span style="border:2px solid #38BDF8; color:#7DD3FC; font-weight:800; font-size:17px; padding:6px 18px; border-radius:999px;">EXECUTIVE ASSISTANT</span>
      </div>
      <div style="position:absolute; top:98px; left:50px; right:50px; font-size:43px; font-weight:900; line-height:1.12;">
        HỌP XONG 60 PHÚT CÓ NGAY <span style="color:#38BDF8;">BIÊN BẢN, ĐẦU VIỆC &amp; NHẮC DEADLINE</span>
      </div>

      <!-- Left Waveform Pillar -->
      <div style="position:absolute; top:235px; left:50px; width:292px; bottom:50px; background:#08182E; border:3px solid #38BDF8; border-radius:32px; padding:24px; text-align:center;">
        <div style="color:#7DD3FC; font-weight:900; font-size:19px;">GHI ÂM CUỘC HỌP</div>
        <div style="font-size:28px; font-weight:900; margin-top:6px;">60 PHÚT VOICE</div>
        <svg width="244" height="530" style="margin-top:14px;">
          {bars}
        </svg>
        <div style="background:#38BDF8; color:#040B17; font-weight:900; font-size:19px; padding:14px; border-radius:18px;">XỬ LÝ TRONG 45 GIÂY</div>
      </div>

      <!-- Right 4 Staggered Output Cards -->
      <div style="position:absolute; top:235px; left:372px; right:50px; display:flex; flex-direction:column; gap:20px;">
        <div style="margin-left:0px; background:#0A1F3B; border-left:8px solid #38BDF8; border-radius:22px; padding:22px 26px;">
          <div style="color:#38BDF8; font-weight:900; font-size:18px;">BƯỚC 01 // BÓC BĂNG &amp; TÓM TẮT QUYẾT ĐỊNH</div>
          <div style="font-size:24px; font-weight:900; margin-top:4px;">Lọc bỏ lan man, giữ đúng 5 kết luận cốt lõi của Sếp</div>
        </div>
        <div style="margin-left:28px; background:#0A1F3B; border-left:8px solid #22D3EE; border-radius:22px; padding:22px 26px;">
          <div style="color:#22D3EE; font-weight:900; font-size:18px;">BƯỚC 02 // TỰ ĐỘNG CHIA VIỆC THEO TÊN NHÂN SỰ</div>
          <div style="font-size:24px; font-weight:900; margin-top:4px;">Ai làm việc gì, hạn chót ngày giờ nào rõ ràng 100%</div>
        </div>
        <div style="margin-left:0px; background:#0A1F3B; border-left:8px solid #818CF8; border-radius:22px; padding:22px 26px;">
          <div style="color:#A5B4FC; font-weight:900; font-size:18px;">BƯỚC 03 // LƯU VÀO BỘ NÃO THỨ 2 CỦA CÔNG TY</div>
          <div style="font-size:24px; font-weight:900; margin-top:4px;">Truy xuất lại mọi cam kết dự án sau 6 tháng chỉ bằng 1 câu hỏi</div>
        </div>
        <div style="margin-left:28px; background:#0A1F3B; border-left:8px solid #34D399; border-radius:22px; padding:22px 26px;">
          <div style="color:#6EE7B7; font-weight:900; font-size:18px;">BƯỚC 04 // TỰ ĐỘNG NHẮC LỊCH QUA ZALO / TELEGRAM</div>
          <div style="font-size:24px; font-weight:900; margin-top:4px;">Báo cáo tiến độ tự động trước giờ họp giao ban sáng</div>
        </div>
        <div style="background:linear-gradient(90deg,#0284C7,#38BDF8); color:#040B17; border-radius:22px; padding:20px 26px; display:flex; justify-content:space-between; align-items:center;">
          <div style="font-size:21px; font-weight:900;">Trang bị ngay Subagent Thư Ký riêng cho bạn!</div>
          <div style="background:#040B17; color:#38BDF8; font-size:20px; font-weight:900; padding:10px 22px; border-radius:14px;">GÕ "THUKY"</div>
        </div>
      </div>
    </body></html>"""


# ---------------------------------------------------------------------------
# CARD 23: 5-Node Pentagon Constellation (Hot Pink #EC4899 on Deep Plum #170412)
# ---------------------------------------------------------------------------
def build_c23_clinic_spa_academy_constellation() -> str:
    bg = "background: radial-gradient(circle at 50% 56%, rgba(236,72,153,0.28) 0%, transparent 56%), #170412;"
    nodes = [
        (540, 235, "01. TƯ VẤN DỊCH VỤ", "Giải đáp liệu trình & học phí 24/7"),
        (865, 430, "02. ĐẶT LỊCH HẸN", "Tự xếp khung giờ trống không trùng"),
        (745, 790, "03. NHẮC TÁI KHÁM", "Nhắn chăm sóc sau 3 - 7 - 30 ngày"),
        (335, 790, "04. CONTENT UY TÍN", "Lên bài feedback & kiến thức chuẩn"),
        (215, 430, "05. BÁO CÁO DOANH SỐ", "Tổng hợp lịch hẹn & tỷ lệ đến"),
    ]
    pts = " ".join(f"{x},{y}" for x, y, _, _ in nodes)
    lines = "".join(f'<line x1="540" y1="535" x2="{x}" y2="{y}" stroke="#F472B6" stroke-width="3"/>' for x, y, _, _ in nodes)
    cards = ""
    for x, y, t, d in nodes:
        cards += f"""
        <div style="position:absolute; left:{x-135}px; top:{y-56}px; width:270px; background:#2B0A22; border:3px solid #EC4899; border-radius:24px; padding:16px 18px; text-align:center; box-shadow:0 14px 32px rgba(0,0,0,0.45);">
          <div style="color:#F9A8D4; font-weight:900; font-size:18px;">{t}</div>
          <div style="color:#FCE7F3; font-size:16px; font-weight:700; margin-top:6px; line-height:1.3;">{d}</div>
        </div>
        """
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{_base_css(bg)}</style></head><body>
      <div style="position:absolute; top:34px; left:48px; right:48px; text-align:center;">
        <span style="background:#EC4899; color:#FFF; font-weight:900; font-size:18px; padding:8px 24px; border-radius:999px;">🏥 GIẢI PHÁP NGÀNH DỊCH VỤ // SPA • NHA KHOA • TRUNG TÂM ĐÀO TẠO</span>
        <div style="font-size:41px; font-weight:900; margin-top:16px; line-height:1.12;">
          CHÒM SAO <span style="color:#F472B6;">5 SUBAGENT CHĂM KHÁCH</span> LẤP ĐẦY LỊCH HẸN MỖI TUẦN
        </div>
      </div>
      <svg width="1080" height="1080" style="position:absolute; inset:0;">
        <polygon points="{pts}" fill="rgba(236,72,153,0.08)" stroke="#EC4899" stroke-width="2.5" stroke-dasharray="10 8"/>
        {lines}
      </svg>
      {cards}
      <div style="position:absolute; left:415px; top:455px; width:250px; height:165px; background:linear-gradient(145deg,#EC4899,#BE185D); border-radius:30px; padding:18px; text-align:center; display:flex; flex-direction:column; justify-content:center; box-shadow:0 0 55px rgba(236,72,153,0.5);">
        <div style="font-size:16px; font-weight:900; color:#FCE7F3;">TRUNG TÂM ĐIỀU PHỐI</div>
        <div style="font-size:29px; font-weight:900; margin-top:6px;">0% RƠI KHÁCH</div>
        <div style="font-size:16px; font-weight:800; margin-top:4px;">Phản hồi trong 3 giây</div>
      </div>
      <div style="position:absolute; bottom:34px; left:52px; right:52px; background:#290920; border:2px solid #F472B6; border-radius:20px; padding:16px 28px; display:flex; justify-content:space-between; align-items:center;">
        <div style="font-size:20px; font-weight:800;">Thiết kế Đội ngũ Subagent riêng cho Phòng khám, Spa &amp; Học viện</div>
        <div style="background:#EC4899; color:#FFF; font-weight:900; font-size:19px; padding:10px 24px; border-radius:14px;">GÕ "DICHVU"</div>
      </div>
    </body></html>"""


# ---------------------------------------------------------------------------
# CARD 24: 4-Tier Inverted Laser Funnel (Blaze Orange #F97316 & Gold #FACC15)
# ---------------------------------------------------------------------------
def build_c24_b2b_proposal_funnel() -> str:
    bg = "background: radial-gradient(circle at 50% 82%, rgba(249,115,22,0.28) 0%, transparent 55%), #160902;"
    tiers = [
        (60, 960, 245, "#EA580C", "TẦNG 01 // SUBAGENT QUÉT NHU CẦU THỊ TRƯỜNG B2B", "Tự động tổng hợp danh sách khách hàng doanh nghiệp đang cần giải pháp"),
        (135, 810, 405, "#F97316", "TẦNG 02 // SUBAGENT PHÂN TÍCH HỒ SƠ ĐỐI TÁC", "Đọc website, ngành nghề & nỗi đau riêng của từng khách trước khi chào"),
        (210, 660, 565, "#FB923C", "TẦNG 03 // SUBAGENT SOẠN PROPOSAL CÁ NHÂN HÓA", "Tạo bản đề xuất giải pháp & báo giá may đo chuẩn thương hiệu trong 3 phút"),
        (285, 510, 725, "#FACC15", "TẦNG 04 // TỔNG QUẢN NHẮC LỊCH CHỐT HỢP ĐỒNG", "Theo sát lịch phản hồi & báo ngay cho Giám đốc Kinh doanh khi khách mở xem"),
    ]
    t_html = ""
    for idx, (left, w, top, col, t1, t2) in enumerate(tiers):
        txt_col = "#160902" if idx == 3 else "#FFFFFF"
        sub_col = "#291202" if idx == 3 else "#FFEDD5"
        t_html += f"""
        <div style="position:absolute; left:{left}px; width:{w}px; top:{top}px; height:136px; background:{col}; color:{txt_col}; border-radius:26px; padding:20px 28px; text-align:center; display:flex; flex-direction:column; justify-content:center; box-shadow:0 16px 36px rgba(0,0,0,0.4);">
          <div style="font-size:22px; font-weight:900;">{t1}</div>
          <div style="font-size:17px; font-weight:800; color:{sub_col}; margin-top:6px;">{t2}</div>
        </div>
        """
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{_base_css(bg)}</style></head><body>
      <div style="position:absolute; top:36px; left:52px; right:52px; text-align:center;">
        <span style="background:#F97316; color:#160902; font-weight:900; font-size:18px; padding:8px 24px; border-radius:999px;">🎯 B2B AGENCY &amp; ENTERPRISE SALES // PHỄU CHỐT HỢP ĐỒNG LỚN</span>
        <div style="font-size:43px; font-weight:900; margin-top:16px; line-height:1.12;">
          PHỄU 4 TẦNG <span style="color:#FB923C;">SUBAGENT BÁN HÀNG B2B</span> &amp; SOẠN PROPOSAL TỰ ĐỘNG
        </div>
      </div>
      {t_html}
      <div style="position:absolute; bottom:38px; left:180px; right:180px; background:#291104; border:3px solid #FACC15; border-radius:22px; padding:18px 28px; display:flex; justify-content:space-between; align-items:center;">
        <div style="font-size:21px; font-weight:900; color:#FEF08A;">🚀 Đặt lịch thiết kế Phòng Sales B2B AI riêng</div>
        <div style="background:#FACC15; color:#160902; font-weight:900; font-size:20px; padding:10px 24px; border-radius:14px;">GÕ "B2B"</div>
      </div>
    </body></html>"""


# ---------------------------------------------------------------------------
# CARD 25: 4-Step Ascending Staircase Bottom-Left to Top-Right (Purple #A855F7 & Cyan #22D3EE)
# ---------------------------------------------------------------------------
def build_c25_7day_handover_staircase() -> str:
    bg = "background: radial-gradient(circle at 82% 24%, rgba(34,211,238,0.25) 0%, transparent 48%), linear-gradient(135deg, #0D051A 0%, #17092E 100%);"
    steps = [
        (46, 700, "#7E22CE", "NGÀY 1–2 // KHẢO SÁT", "Bóc tách quy trình, nỗi đau & mục tiêu riêng của bạn"),
        (292, 560, "#9333EA", "NGÀY 3–4 // XÂY ĐỘI", "Thiết kế Tổng quản Mama + các Subagent chuyên môn"),
        (538, 420, "#0891B2", "NGÀY 5–6 // BỘ NÃO #2", "Đấu nối Zalo/Telegram/Page & nạp SOP chuẩn"),
        (784, 280, "#22D3EE", "NGÀY 7 // BÀN GIAO", "Cầm tay chỉ việc, sở hữu mã nguồn & bảo hành"),
    ]
    s_html = ""
    for i, (x, y, col, st, sd) in enumerate(steps):
        tc = "#061824" if i == 3 else "#FFFFFF"
        w = 250
        s_html += f"""
        <div style="position:absolute; left:{x}px; top:{y}px; width:{w}px; height:210px; background:{col}; color:{tc}; border-radius:24px; padding:20px; box-shadow:0 20px 45px rgba(0,0,0,0.45); border:2.5px solid rgba(255,255,255,0.28);">
          <div style="font-size:18px; font-weight:900;">{st}</div>
          <div style="font-size:17px; font-weight:800; margin-top:10px; line-height:1.38;">{sd}</div>
        </div>
        """
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{_base_css(bg)}</style></head><body>
      <div style="position:absolute; top:38px; left:46px; width:690px;">
        <span style="background:#22D3EE; color:#081426; font-weight:900; font-size:18px; padding:8px 22px; border-radius:999px;">🤝 QUY TRÌNH TRIỂN KHAI TRỌN GÓI // AI PLAYERS AGENCY</span>
        <div style="font-size:41px; font-weight:900; margin-top:16px; line-height:1.12;">
          LỘ TRÌNH <span style="color:#22D3EE;">7 NGÀY</span> BÀN GIAO ĐỘI NGŨ SUBAGENT RIÊNG CHO BẠN
        </div>
        <div style="margin-top:16px; background:#1E0E3B; border:2px solid #A855F7; border-radius:20px; padding:16px 22px; width:440px;">
          <div style="color:#E9D5FF; font-weight:900; font-size:20px;">✔ Không cần bạn biết lập trình</div>
          <div style="color:#A5F3FC; font-weight:800; font-size:17px; margin-top:6px;">Đội ngũ kỹ sư AI Players thiết kế may đo A–Z</div>
        </div>
      </div>
      {s_html}
      <div style="position:absolute; right:46px; bottom:42px; width:640px; background:#150A2B; border:3px solid #22D3EE; border-radius:26px; padding:22px 28px; display:flex; justify-content:space-between; align-items:center;">
        <div>
          <div style="color:#67E8F9; font-weight:900; font-size:18px;">SẴN SÀNG SỞ HỮU ĐỘI NHÂN SỰ AI 24/7?</div>
          <div style="font-size:25px; font-weight:900; margin-top:4px;">Đặt lịch khảo sát quy trình 1:1 ngay hôm nay</div>
        </div>
        <div style="background:#22D3EE; color:#061824; font-weight:900; font-size:20px; padding:12px 22px; border-radius:16px;">GÕ "7NGAY"</div>
      </div>
    </body></html>"""


CARDS_8_SPEC = [
    (
        "subagent_18_ecom_mega_sale_8_agents",
        "LIVE_NOW",
        "SHOP8",
        build_c18_ecom_mega_sale_radar,
        "🛒 NGÀY SALE ĐÔI 11/11: TẠI SAO CÓ CHỦ SHOP PHẢI THỨC TRẮNG ĐÊM CÒN CÓ NGƯỜI CHỈ CẦN 15 PHÚT ĐIỀU PHỐI ĐỘI NGŨ 8 SUBAGENT?\n\n"
        "Vào những ngày cao điểm chiến dịch như 11/11, một cá nhân làm hết từ tìm mã hot, viết bài, làm ảnh, đăng 4 kênh đến trực bình luận chắc chắn sẽ quá tải. Đó là lý do các Chủ Shop, KOC và đội Affiliate chuyên nghiệp chuyển sang sở hữu **Đội Ngũ 8 Subagent Bán Hàng Toàn Diện**:\n"
        "⚡ 1 Tổng Quản Mama chỉ huy xuyên suốt + 8 Subagent chuyên môn (Săn trend, Viết Hook 3s, Đồ họa độc bản, Lên lịch đa kênh, Ghim link Sub_ID, Trực bình luận 24/7, Seeding kéo phễu & Đối soát doanh thu).\n"
        "⚡ Giữ trọn 100% chất lượng đồng bộ thông qua cổng kiểm duyệt Bộ Não Thứ 2.\n\n"
        "💬 Hiện tại khâu nào đang ngốn nhiều thời gian nhất của bạn mỗi mùa sale? Bình luận **'SHOP8'** hoặc bấm ngay vào **Bình luận ghim đầu tiên (#1)** để nhận bản vẽ kiến trúc & Đặt lịch thiết kế Đội ngũ Subagent may đo 1:1 nhé! 👇",
    ),
    (
        "subagent_19_night_shift_23h_autopilot",
        "2026-11-11 21:15",
        "CADEM",
        build_c19_night_shift_autopilot,
        "🌙 23H ĐÊM KHI BẠN TẮT ĐÈN ĐI NGỦ — ĐỘI NGŨ SUBAGENT CÁ NHÂN & DOANH NGHIỆP BẮT ĐẦU VÀO CA LÀM VIỆC!\n\n"
        "Giá trị lớn nhất của việc sở hữu một **Hệ Sinh Thái Subagent Toàn Diện** không chỉ là làm nhanh hơn ban ngày, mà là khả năng **vận hành tự động xuyên đêm** khi bạn đang nghỉ ngơi:\n"
        "🕛 **00:30:** Subagent Nghiên cứu tự động quét biến động thị trường & đối thủ.\n"
        "🕑 **02:00:** Subagent Biên kịch & Đồ họa chuẩn bị sẵn lô nội dung độc bản cho ngày hôm sau.\n"
        "🕓 **04:00:** Subagent CSKH phản hồi tức thì những khách hàng lướt mạng hỏi giá lúc khuya.\n"
        "🕖 **07:00 sáng:** Bạn mở điện thoại đã thấy bản báo cáo gọn gàng 6 dòng trên Zalo/Telegram!\n\n"
        "💬 Bạn muốn giao việc gì cho 'Ca đêm Subagent' xử lý giúp mình đầu tiên? Bình luận **'CADEM'** hoặc xem chi tiết dịch vụ Thiết kế Đội ngũ Subagent riêng tại **Bình luận ghim đầu tiên (#1)**! 👇",
    ),
    (
        "subagent_20_advisor_bds_finance_podium",
        "2026-11-12 08:30",
        "CHUYENGIA",
        build_c20_advisor_bds_finance_podium,
        "🏆 BỘ BA SUBAGENT 'VŨ KHÍ BÍ MẬT' DÀNH CHO CHUYÊN GIA BẤT ĐỘNG SẢN, TÀI CHÍNH & BẢO HIỂM NĂM 2026!\n\n"
        "Với các chuyên gia tư vấn độc lập và trưởng nhóm kinh doanh, thu nhập tỷ lệ thuận với uy tín thương hiệu cá nhân và tốc độ chăm sóc khách hàng VIP. AI Players thiết kế gói **Đội Ngũ Subagent Cá Nhân Chuyên Gia** xoay quanh 3 trụ cột:\n"
        "1️⃣ **Subagent Trợ Lý CRM & Chăm Khách VIP:** Ghi nhớ từng nhu cầu, khẩu vị đầu tư và nhắc lịch hỏi thăm đúng thời điểm vàng.\n"
        "2️⃣ **Subagent Xây Kênh Chuyên Gia:** Đều đặn xuất bản bài phân tích thị trường & video ngắn mang đậm dấu ấn cá nhân của bạn.\n"
        "3️⃣ **Subagent Phân Tích Pháp Lý & Bảng Dòng Tiền:** Tóm tắt hợp đồng dài 50 trang và xuất bảng phương án tài chính trong 30 giây.\n\n"
        "💬 Bình luận **'CHUYENGIA'** hoặc bấm vào **Bình luận ghim đầu tiên (#1)** để nhận tư vấn xây dựng Đội ngũ Subagent may đo 1:1 cho lĩnh vực của bạn! 👇",
    ),
    (
        "subagent_21_waterfall_roi_comparison",
        "2026-11-12 10:15",
        "TOIUU",
        build_c21_waterfall_roi_comparison,
        "💰 PHẪU THUẬT BÀI TOÁN CHI PHÍ 12 THÁNG: THUÊ 3 NHÂN SỰ RỜI RẠC (360 TRIỆU) HAY XÂY DỰNG ĐỘI NGŨ SUBAGENT SỞ HỮU VĨNH VIỄN?\n\n"
        "Rất nhiều chủ doanh nghiệp SME và chủ shop đang mất 25–30 triệu mỗi tháng cho các đầu việc lặp đi lặp lại nhưng vẫn gặp cảnh nhân sự nghỉ việc đột xuất làm đứt gãy quy trình.\n\n"
        "Khi chuyển sang **Đội Ngũ Subagent Doanh Nghiệp May Đo 1:1** do AI Players thiết kế:\n"
        "✅ **Tiết kiệm trên 80% chi phí vận hành:** Đầu tư thiết lập bài bản 1 lần, sở hữu trọn đời mã nguồn và cấu hình.\n"
        "✅ **Không bao giờ mất tri thức công ty:** Toàn bộ quy trình SOP và lịch sử khách hàng được khóa chặt trong Bộ Não Thứ 2.\n"
        "✅ **Mở rộng quy mô tức thì:** Tăng gấp 5–10 lần sản lượng nội dung và tốc độ phản hồi khách mà không phình quỹ lương.\n\n"
        "💬 Bình luận **'TOIUU'** hoặc xem **Bình luận ghim đầu tiên (#1)** để đặt lịch Khảo sát & Thiết kế Đội ngũ Subagent tối ưu nhất cho doanh nghiệp bạn! 👇",
    ),
    (
        "subagent_22_meeting_secretary_pm",
        "2026-11-12 13:30",
        "THUKY",
        build_c22_meeting_secretary_pm,
        "🎙️ HỌP 60 PHÚT XONG MÀ KHÔNG AI NHỚ MÌNH PHẢI LÀM GÌ? HÃY GIAO NGAY CHO SUBAGENT THƯ KÝ PHÒNG HỌP & QUẢN TRỊ DỰ ÁN!\n\n"
        "Trong gói **Hệ Sinh Thái Subagent Cá Nhân CEO & Doanh Nghiệp**, vị trí được các sếp yêu thích nhất chính là **Subagent Thư Ký Điều Hành 24/7**:\n"
        "📌 Tự động bóc băng cuộc họp tiếng Việt, lọc bỏ phần trao đổi lan man và chắt lọc đúng các quyết định quan trọng.\n"
        "📌 Tự động lập bảng phân công đầu việc theo tên từng nhân sự kèm mốc thời gian hoàn thành.\n"
        "📌 Lưu trữ vào Bộ Não Thứ 2 và tự động nhắn nhắc việc lịch sự qua Zalo/Telegram trước hạn deadline!\n\n"
        "💬 Bạn muốn tích hợp ngay Subagent Thư Ký này vào quy trình làm việc hằng ngày? Bình luận **'THUKY'** hoặc bấm vào **Bình luận ghim đầu tiên (#1)** để đội ngũ AI Players tư vấn 1:1 nhé! 👇",
    ),
    (
        "subagent_23_clinic_spa_academy_constellation",
        "2026-11-12 15:15",
        "DICHVU",
        build_c23_clinic_spa_academy_constellation,
        "🏥 GIẢI PHÁP ĐỘI NGŨ 5 SUBAGENT CHUYÊN BIỆT CHO PHÒNG KHÁM, SPA, NHA KHOA & TRUNG TÂM ĐÀO TẠO!\n\n"
        "Khách nhắn hỏi giá lúc 22h tối không ai trực dẫn đến sang bên đối thủ đặt lịch? Khách làm dịch vụ xong quên lịch tái khám? Hệ thống **5 Subagent Ngành Dịch Vụ** giải quyết trọn vẹn vòng đời khách hàng:\n"
        "✨ **Subagent Tư Vấn 3 Giây:** Giải đáp chi tiết liệu trình, khóa học đúng chuẩn chuyên môn 24/7.\n"
        "✨ **Subagent Đặt Lịch Thông Minh:** Kiểm tra khung giờ trống và xác nhận lịch hẹn tự động.\n"
        "✨ **Subagent Chăm Sóc Sau Bán:** Tự động nhắn hỏi thăm và nhắc lịch tái khám sau 3 – 7 – 30 ngày.\n\n"
        "💬 Bình luận **'DICHVU'** hoặc xem ngay **Bình luận ghim đầu tiên (#1)** để nhận bản Demo & Đặt lịch thiết kế Đội ngũ Subagent riêng cho cơ sở của bạn! 👇",
    ),
    (
        "subagent_24_b2b_proposal_funnel",
        "2026-11-12 18:15",
        "B2B",
        build_c24_b2b_proposal_funnel,
        "🎯 ĐỘI NGŨ SUBAGENT PHÒNG KINH DOANH B2B: TỪ NGHIÊN CỨU KHÁCH HÀNG ĐẾN BẢN PROPOSAL CHÀO THẦU TRONG 3 PHÚT!\n\n"
        "Với các công ty Agency, Nội thất, Phần mềm, Luật hay Cung ứng doanh nghiệp, việc soạn từng bản Proposal may đo thường ngốn mất 1–2 ngày của nhân sự cấp cao. Hãy nâng cấp lên **Phễu 4 Subagent B2B Chuyên Nghiệp**:\n"
        "🔸 Tự động đọc hiểu hồ sơ, website và bài toán thực tế của doanh nghiệp khách hàng trước buổi gặp.\n"
        "🔸 Tự động rút các Case Study thành công tương đồng từ Bộ Não Thứ 2 của công ty để đưa vào bản chào thầu.\n"
        "🔸 Nhắc lịch chăm sóc sau gửi báo giá giúp tăng gấp đôi tỷ lệ ký kết hợp đồng lớn!\n\n"
        "💬 Bình luận **'B2B'** hoặc bấm vào **Bình luận ghim đầu tiên (#1)** để đội ngũ Kiến trúc sư AI Players thiết kế Phòng Sales B2B AI riêng cho bạn! 👇",
    ),
    (
        "subagent_25_7day_handover_staircase",
        "2026-11-12 21:15",
        "7NGAY",
        build_c25_7day_handover_staircase,
        "🤝 KHÔNG CẦN BIẾT LẬP TRÌNH: LỘ TRÌNH 7 NGÀY AI PLAYERS THIẾT KẾ & BÀN GIAO ĐỘI NGŨ SUBAGENT RIÊNG CHO BẠN!\n\n"
        "Nhiều anh chị CEO và cá nhân kinh doanh rất muốn có một dàn nhân sự Subagent phục vụ riêng nhưng ngại cài đặt kỹ thuật phức tạp. Tại **AI Players**, chúng tôi triển khai theo hình thức **Chìa Khóa Trao Tay 1:1 trong 7 ngày**:\n"
        "🔹 **Ngày 1–2:** Khảo sát trực tiếp quy trình làm việc, văn phong và mục tiêu kinh doanh của riêng bạn.\n"
        "🔹 **Ngày 3–4:** Xây dựng Tổng quản Mama + Đội ngũ Subagent chuyên môn hóa theo đúng đầu việc.\n"
        "🔹 **Ngày 5–6:** Nạp tài liệu vào Bộ Não Thứ 2 và đấu nối trực tiếp lên Zalo / Telegram / Fanpage.\n"
        "🔹 **Ngày 7:** Cầm tay chỉ việc, bàn giao 100% quyền sở hữu vĩnh viễn và đồng hành bảo hành vận hành!\n\n"
        "💬 Bình luận **'7NGAY'** hoặc bấm vào link Nhóm Zalo VIP tại **Bình luận ghim đầu tiên (#1)** để đặt lịch khảo sát 1:1 ngay hôm nay! 👇",
    ),
]


def build_qa_grid_8(image_paths: list[Path], out_grid: Path) -> None:
    cols, rows = 4, 2
    cell = 320
    canvas = Image.new("RGB", (cols * cell, rows * cell), (8, 12, 22))
    for idx, p in enumerate(image_paths[:8]):
        with Image.open(p) as im:
            thumb = im.convert("RGB").resize((cell - 12, cell - 12), Image.Resampling.LANCZOS)
            x = (idx % cols) * cell + 6
            y = (idx // cols) * cell + 6
            canvas.paste(thumb, (x, y))
    canvas.save(out_grid, format="JPEG", quality=92, optimize=True)


def publish_and_schedule_8_cards(manifest_items: list[dict]) -> list[dict]:
    import requests
    from mama_auto_scheduler_engine import load_vault, graph_post

    pages = load_vault()
    tok = pages[AI_PAGE_ID]["access_token"]
    now_ts = int(dt.datetime.now(VN_TZ).timestamp())

    for item in manifest_items:
        img_path = Path(item["image_path"])
        ok_fresh, reason = verify_fresh_content(AI_PAGE_ID, img_path, item["caption"])
        if not ok_fresh:
            print(f"🛑 [Zero-Repost Gate] Chặn bài {item['code']}: {reason}", flush=True)
            item["status"] = "BLOCKED_ZERO_REPOST"
            item["error"] = reason
            continue

        if item["slot_dt"] == "LIVE_NOW":
            sched_ts = 0
        else:
            dt_obj = dt.datetime.strptime(item["slot_dt"], "%Y-%m-%d %H:%M").replace(tzinfo=VN_TZ)
            sched_ts = int(dt_obj.timestamp())
            if sched_ts <= now_ts + 900:
                sched_ts = now_ts + 1200

        pinned_msg = (
            f"📌 [ĐẶT LỊCH THIẾT KẾ ĐỘI NGŨ SUBAGENT MAY ĐO 1:1 & NHẬN KHUNG MẪU — MÃ: {item['cta_kw']}]\n"
            f"1️⃣ Đăng ký Khảo sát & Xây dựng Đội ngũ Subagent riêng cho Cá nhân / Doanh nghiệp: Nhắn tin trực tiếp cho Fanpage hoặc vào Nhóm Zalo VIP bên dưới.\n"
            f"2️⃣ Nhận miễn phí Bộ Khung 10 Subagent (.MD) & Xem Demo thực chiến tại Nhóm Zalo Cộng Đồng VIP:\n"
            f"🔗 {ZALO_URL}"
        )
        data = {"caption": item["caption"], "access_token": tok}
        if sched_ts > 0:
            data["published"] = "false"
            data["scheduled_publish_time"] = str(sched_ts)
        else:
            data["published"] = "true"

        with open(img_path, "rb") as f:
            r = requests.post(
                f"https://graph.facebook.com/v22.0/{AI_PAGE_ID}/photos",
                data=data,
                files={"source": (img_path.name, f, "image/jpeg")},
                timeout=90,
            )
        res = r.json()
        post_id = res.get("post_id") or res.get("id", "")
        cmt_id = ""
        if post_id:
            record_published_content(page_id=AI_PAGE_ID, media_path=img_path, caption=item["caption"], post_id=str(post_id))
            c_res = graph_post(f"{post_id}/comments", tok, {"message": pinned_msg})
            cmt_id = c_res.get("id", "")
            item["status"] = "LIVE_PUBLISHED" if sched_ts == 0 else "SCHEDULED"
            item["post_id"] = post_id
            item["comment_id"] = cmt_id
            print(f"✅ [{item['code']}] {item['status']} ({item['slot_dt']}) -> post_id={post_id} | cmt_id={cmt_id}", flush=True)
        else:
            item["status"] = "ERROR"
            item["error"] = res
            print(f"❌ [{item['code']}] Lỗi: {res}", flush=True)
        time.sleep(0.9)
    return manifest_items


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--publish", action="store_true", help="Đăng/Hẹn giờ 8 bài ảnh Subagent Agency mới lên AI Players")
    args = parser.parse_args()

    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    rendered_paths = []
    manifest_items = []

    print("🎨 Đang kết xuất 8 Ảnh Độc Bản Zero-Clone Tuyến Subagent Cá Nhân & Doanh Nghiệp (11/11 - 12/11)...")
    for idx, (code, slot_dt, cta_kw, builder, caption) in enumerate(CARDS_8_SPEC, 1):
        out_jpg = IMAGES_DIR / f"{code}.jpg"
        html = builder()
        render_html_to_image(html, out_jpg, width=1080, height=1080)
        rendered_paths.append(out_jpg)
        manifest_items.append({
            "index": idx,
            "code": code,
            "slot_dt": slot_dt,
            "cta_kw": cta_kw,
            "image_path": str(out_jpg),
            "caption": caption,
        })
        print(f"  ✔ [{idx:02d}/08] Đã render: {out_jpg.name}", flush=True)

    ok, gate_msg = verify_zero_clone_images(IMAGES_DIR, max_similarity=0.58)
    print(("🛡️ " if ok else "🛑 ") + gate_msg, flush=True)
    if not ok:
        sys.exit(1)

    build_qa_grid_8(rendered_paths, QA_GRID_PATH)
    print(f"🖼️ Đã tạo bảng QA Grid 8 thiết kế độc bản tại: {QA_GRID_PATH}", flush=True)

    if args.publish:
        manifest_items = publish_and_schedule_8_cards(manifest_items)

    MANIFEST_PATH.write_text(json.dumps(manifest_items, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"📄 Đã lưu Manifest tại: {MANIFEST_PATH}", flush=True)


if __name__ == "__main__":
    main()

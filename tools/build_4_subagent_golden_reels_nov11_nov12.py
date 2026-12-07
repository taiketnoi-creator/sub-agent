#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_4_subagent_golden_reels_nov11_nov12.py
Sản xuất & Lên lịch 4 Video Reels Remotion Độc Bản Zero-Clone Chuẩn 5 Quy Tắc Vàng (1080×1920 @ 30fps)
cho Fanpage "AI Players - Người chơi hệ AI" (1022527194267367) ngày 11/11 – 12/11/2026:
  1. ReelSub11PersonalTeam    -> 2026-11-11 20:00 (Giờ vàng tối 11/11)
  2. ReelSub12EnterpriseDepts -> 2026-11-12 11:45 (Trưa 12/11)
  3. ReelSub13MeetingSecretary-> 2026-11-12 16:30 (Chiều 12/11)
  4. ReelSub14CustomHandover  -> 2026-11-12 20:00 (Giờ vàng tối 12/11)

Tuân thủ 100%:
- LUẬT #1 & MEM-20261104: Tuyến nội dung Hệ Sinh Thái Subagent Cá Nhân & Doanh Nghiệp Toàn Diện — Nhận Xây Dựng Đội Ngũ Subagent May Đo 1:1.
- LUẬT #2: 1 Video = 1 Thư mục TSX Độc Bản (`verify_zero_clone_tsx`) + Chuẩn 5 Quy Tắc Vàng (`verify_video_slide_brandkit_compliance`).
- LUẬT #10: Qua cổng kiểm duyệt Bộ Não Thứ 2 (`second_brain_gatekeeper.py`).
"""

import argparse
import math
import shutil
import subprocess
import sys
import time
import json
from pathlib import Path
from PIL import Image

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "tools"))

from zero_repost_gate import (
    verify_zero_clone_tsx,
    verify_video_slide_brandkit_compliance,
    verify_fresh_content,
    record_published_content,
)

REMOTION_DIR = ROOT_DIR / "templates" / "remotion-cuongit-template"
SRC_DIR = REMOTION_DIR / "src"
PUBLIC_DIR = REMOTION_DIR / "public"
AUDIO_SUB_DIR = PUBLIC_DIR / "audio" / "subagent_nov11"
BUNDLE_DIR = REMOTION_DIR / "build-subagent-nov11"

OUT_DIR = ROOT_DIR / "campaigns" / "2026-11-11" / "ai-players-nov11-nov12-vault" / "golden_reels"
QA_GRID_PATH = OUT_DIR / "subagent_nov11_nov12_4_reels_qa_grid.jpg"
MANIFEST_PATH = OUT_DIR / "subagent_nov11_nov12_4_reels_manifest.json"

TTS_SCRIPT = ROOT_DIR / "tools" / "generate_voice_tts.py"
FFPROBE_EXE = shutil.which("ffprobe") or "ffprobe"
FFMPEG_EXE = shutil.which("ffmpeg") or "ffmpeg"
NODE_EXE = shutil.which("node") or "node"
ZALO_VIP_URL = "https://zalo.me/g/fzxvbf259"

FOUR_REELS_SPEC = [
    {
        "folder": "ReelSub11PersonalTeam",
        "comp_id": "ReelSub11PersonalTeam",
        "audio_slug": "reel11",
        "schedule_vn": "2026-11-11 20:00",
        "keyword": "CANHAN",
        "outro_cta": "GÕ \"CANHAN\" ĐẶT LỊCH SETUP 1:1",
        "title": "ĐỘI NGŨ 6 SUBAGENT CÁ NHÂN TOÀN DIỆN PHỤC VỤ RIÊNG BẠN 24/7",
        "caption": (
            "🤖 TẠI SAO DÙNG CHATGPT MỖI NGÀY MÀ BẠN VẪN QUÁ TẢI TỪ SÁNG TỚI ĐÊM?\n\n"
            "Bởi vì 1 khung chat đơn lẻ chỉ trả lời rời rạc rồi quên sạch quy trình! Giải pháp đột phá năm 2026 là sở hữu **Đội Ngũ 6 Subagent Cá Nhân Toàn Diện** phục vụ riêng bạn:\n"
            "⚡ **1 Tổng Quản Mama** nhận lệnh trực tiếp qua Zalo / Telegram.\n"
            "⚡ **5 Subagent Chuyên Môn** phối hợp nhịp nhàng: Nghiên cứu thị trường, Viết bài đa kênh, Thiết kế đồ họa độc bản, Quản lý lịch & Bộ Não Thứ 2 ghi nhớ 100% văn phong của bạn.\n\n"
            "💬 Bạn muốn đội ngũ kỹ sư AI Players thiết kế trọn gói Hệ sinh thái Subagent Cá nhân may đo 1:1 cho riêng mình? Xem ngay **Bình luận ghim đầu tiên (#1)** hoặc bình luận **CANHAN** bên dưới nhé! 👇"
        ),
        "scenes": [
            {
                "text": "Tại sao ngày nào bạn cũng mở trí tuệ nhân tạo hỗ trợ, nhưng cuối ngày vẫn ngập đầu làm tay từ sáng đến khuya?",
                "highlightKeyword": "ngập đầu",
                "highlightWords": ["trí tuệ", "nhân tạo", "ngập đầu", "làm tay"],
            },
            {
                "text": "Sai lầm nằm ở chỗ nhồi nhét mười đầu việc khác nhau vào một khung chat duy nhất, khiến nó loạn ngữ cảnh và quên sạch quy tắc.",
                "highlightKeyword": "loạn ngữ cảnh",
                "highlightWords": ["mười đầu việc", "khung chat", "loạn ngữ cảnh", "quy tắc"],
            },
            {
                "text": "Giải pháp chuẩn là trang bị một Đội ngũ sáu Subagent Cá nhân Toàn diện, có một Tổng quản nhận lệnh và chia việc tự động.",
                "highlightKeyword": "Tổng quản",
                "highlightWords": ["sáu Subagent", "Cá nhân", "Tổng quản", "tự động"],
            },
            {
                "text": "Mỗi Subagent đảm nhận đúng một chuyên môn: người quét thị trường, người viết kịch bản, người dựng thiết kế và người quản lý lịch trình.",
                "highlightKeyword": "chuyên môn",
                "highlightWords": ["Subagent", "chuyên môn", "thị trường", "kịch bản", "lịch trình"],
            },
            {
                "text": "Đặc biệt, Bộ não thứ hai giúp cả đội ghi nhớ trọn vẹn thói quen và phong cách riêng của bạn trên cả máy tính lẫn điện thoại.",
                "highlightKeyword": "Bộ não",
                "highlightWords": ["Bộ não", "ghi nhớ", "phong cách", "điện thoại"],
            },
            {
                "text": "Nhắn ngay cho AI Players hoặc xem bình luận ghim đầu tiên để đặt lịch thiết kế Đội ngũ Subagent Cá nhân may đo một một.",
                "highlightKeyword": "AI Players",
                "highlightWords": ["AI Players", "bình luận", "Subagent", "một một"],
            },
        ],
    },
    {
        "folder": "ReelSub12EnterpriseDepts",
        "comp_id": "ReelSub12EnterpriseDepts",
        "audio_slug": "reel12",
        "schedule_vn": "2026-11-12 11:45",
        "keyword": "DOANHNGHIEP",
        "outro_cta": "GÕ \"DOANHNGHIEP\" TƯ VẤN A-Z",
        "title": "XÂY DỰNG 4 PHÒNG BAN SUBAGENT TỰ HÀNH 24/7 CHO DOANH NGHIỆP SME",
        "caption": (
            "🏢 ĐỪNG ĐỐT 30 TRIỆU MỖI THÁNG CHO CÁC ĐẦU VIỆC LẶP ĐI LẶP LẠI TRONG DOANH NGHIỆP NỮA!\n\n"
            "Thay vì liên tục tuyển dụng rồi lo lắng nhân sự thời vụ nghỉ việc làm đứt gãy quy trình, các chủ doanh nghiệp SME đang chuyển sang xây dựng **4 Phòng Ban Subagent Chuyên Môn Hóa**:\n"
            "✅ **Phòng Marketing AI:** Tự nghiên cứu, viết bài, thiết kế độc bản & hẹn giờ đa kênh.\n"
            "✅ **Phòng Sales & CSKH 24/7:** Phản hồi khách trong 3 giây bất kể lễ Tết.\n"
            "✅ **Phòng Tài Chính & Báo Cáo:** Đối soát số liệu chuẩn xác 100% gửi sếp mỗi 8h sáng.\n"
            "✅ **Phòng Đào Tạo SOP:** Kèm cặp nhân sự mới theo đúng quy chế công ty.\n\n"
            "💬 Đặt lịch khảo sát & xây dựng Đội ngũ Subagent riêng cho Doanh nghiệp của bạn tại **Bình luận ghim đầu tiên (#1)** hoặc gõ **DOANHNGHIEP** bên dưới! 👇"
        ),
        "scenes": [
            {
                "text": "Chi phí nhân sự ngày càng tăng cao, nhưng hễ nhân viên nghỉ việc đột xuất là toàn bộ quy trình chăm khách của công ty bị đứt gãy.",
                "highlightKeyword": "đứt gãy",
                "highlightWords": ["nhân sự", "đột xuất", "quy trình", "đứt gãy"],
            },
            {
                "text": "Thay vì thuê thêm người làm việc lặp lại, các doanh nghiệp nhạy bén đang xây dựng bốn Phòng ban Subagent vận hành tự động suốt ngày đêm.",
                "highlightKeyword": "bốn Phòng ban",
                "highlightWords": ["doanh nghiệp", "bốn Phòng ban", "Subagent", "tự động"],
            },
            {
                "text": "Phòng Marketing và Sales tự hành sản xuất nội dung đa kênh, đồng thời bắt tin nhắn tư vấn khách hàng chỉ trong ba giây.",
                "highlightKeyword": "ba giây",
                "highlightWords": ["Marketing", "đa kênh", "tư vấn", "ba giây"],
            },
            {
                "text": "Phòng Kế toán đối soát hàng ngàn đơn hàng chính xác tuyệt đối, còn Subagent Nhân sự đóng vai trò người thầy kèm cặp nhân viên mới.",
                "highlightKeyword": "chính xác",
                "highlightWords": ["Kế toán", "đối soát", "chính xác", "Nhân sự"],
            },
            {
                "text": "Mọi dữ liệu đều nằm an toàn trên máy chủ riêng của công ty, qua cổng kiểm duyệt chất lượng khắt khe trước khi xuất bản.",
                "highlightKeyword": "an toàn",
                "highlightWords": ["dữ liệu", "an toàn", "máy chủ", "kiểm duyệt"],
            },
            {
                "text": "Xem ngay bình luận ghim số một để đội ngũ AI Players khảo sát và thiết kế Phòng ban Subagent trọn gói cho doanh nghiệp bạn.",
                "highlightKeyword": "trọn gói",
                "highlightWords": ["bình luận", "AI Players", "Subagent", "trọn gói"],
            },
        ],
    },
    {
        "folder": "ReelSub13MeetingSecretary",
        "comp_id": "ReelSub13MeetingSecretary",
        "audio_slug": "reel13",
        "schedule_vn": "2026-11-12 16:30",
        "keyword": "THUKY",
        "outro_cta": "GÕ \"THUKY\" TRANG BỊ TRỢ LÝ 24/7",
        "title": "SUBAGENT THƯ KÝ PHÒNG HỌP & QUẢN TRỊ DỰ ÁN TỰ ĐỘNG QUA ZALO / TELEGRAM",
        "caption": (
            "🎙️ HỌP GIAO BAN CẢ TIẾNG ĐỒNG HỒ NHƯNG 3 NGÀY SAU MỌI ĐẦU VIỆC ĐỀU TRÔI VÀO QUÊN LÃNG?\n\n"
            "Trang bị ngay **Subagent Thư Ký Điều Hành & Quản Trị Tiến Độ** trong gói Hệ sinh thái Subagent Cá nhân CEO & Doanh nghiệp của AI Players:\n"
            "📌 Bóc băng cuộc họp 60 phút thành 5 quyết định cốt lõi chỉ trong 45 giây.\n"
            "📌 Tự động tách đầu việc theo tên từng người phụ trách kèm hạn chót rõ ràng.\n"
            "📌 Kết nối Zalo / Telegram tự động nhắc deadline lịch sự và báo cáo tiến độ mỗi sáng!\n\n"
            "💬 Xem hướng dẫn triển khai hoặc Đặt làm Trợ lý Subagent riêng tại **Bình luận ghim đầu tiên (#1)** (hoặc bình luận **THUKY**)! 👇"
        ),
        "scenes": [
            {
                "text": "Họp hành suốt sáu mươi phút căng thẳng, nhưng chỉ ba ngày sau không một ai nhớ rõ mình đã nhận cam kết đầu việc nào?",
                "highlightKeyword": "cam kết",
                "highlightWords": ["sáu mươi phút", "ba ngày", "cam kết", "đầu việc"],
            },
            {
                "text": "Ghi chép sổ tay thì thiếu sót ý chính, còn ngồi nghe lại toàn bộ bản ghi âm dài cả tiếng thì không quản lý nào đủ thời gian.",
                "highlightKeyword": "thiếu sót",
                "highlightWords": ["sổ tay", "thiếu sót", "ghi âm", "quản lý"],
            },
            {
                "text": "Hãy bàn giao việc đó cho Subagent Thư ký Điều hành: chỉ bốn mươi lăm giây là bóc tách xong toàn bộ kết luận quan trọng nhất.",
                "highlightKeyword": "Thư ký",
                "highlightWords": ["Subagent", "Thư ký", "bốn mươi lăm", "kết luận"],
            },
            {
                "text": "Hệ thống tự động lập bảng giao việc rõ tên từng người phụ trách, mốc thời gian hoàn thành và lưu thẳng vào Bộ não thứ hai.",
                "highlightKeyword": "giao việc",
                "highlightWords": ["tự động", "giao việc", "thời gian", "Bộ não"],
            },
            {
                "text": "Đến sát hạn chót, Subagent tự gửi tin nhắn nhắc việc lịch sự qua Telegram hoặc Zalo, rồi tổng hợp báo cáo gọn sáu dòng cho sếp.",
                "highlightKeyword": "nhắc việc",
                "highlightWords": ["hạn chót", "nhắc việc", "Telegram", "báo cáo"],
            },
            {
                "text": "Bấm ngay xuống bình luận ghim đầu tiên để AI Players thiết kế riêng Subagent Thư ký điều hành chuẩn xác cho bạn.",
                "highlightKeyword": "chuẩn xác",
                "highlightWords": ["bình luận", "AI Players", "Thư ký", "chuẩn xác"],
            },
        ],
    },
    {
        "folder": "ReelSub14CustomHandover",
        "comp_id": "ReelSub14CustomHandover",
        "audio_slug": "reel14",
        "schedule_vn": "2026-11-12 20:00",
        "keyword": "7NGAY",
        "outro_cta": "GÕ \"7NGAY\" ĐẶT LỊCH KHẢO SÁT",
        "title": "LỘ TRÌNH 7 NGÀY AI PLAYERS THIẾT KẾ & BÀN GIAO ĐỘI NGŨ SUBAGENT SỞ HỮU VĨNH VIỄN",
        "caption": (
            "🤝 KHÔNG CẦN BIẾT CODE: CHỈ SAU 7 NGÀY BẠN SỞ HỮU VĨNH VIỄN ĐỘI NGŨ SUBAGENT MAY ĐO 1:1!\n\n"
            "Bạn rất muốn ứng dụng Hệ sinh thái Subagent vào công việc cá nhân hoặc doanh nghiệp nhưng ngại cài đặt kỹ thuật? Đội ngũ kiến trúc sư **AI Players** thực hiện trọn gói chìa khóa trao tay:\n"
            "🔹 **Ngày 1–2:** Khảo sát 1:1 bài toán, quy trình và văn phong thực tế của bạn.\n"
            "🔹 **Ngày 3–4:** Xây dựng Tổng quản Mama + dàn Subagent chuyên môn hóa.\n"
            "🔹 **Ngày 5–6:** Nạp tài liệu vào Bộ Não Thứ 2 & đấu nối điều khiển qua điện thoại.\n"
            "🔹 **Ngày 7:** Cầm tay chỉ việc, bàn giao 100% mã nguồn sở hữu trọn đời!\n\n"
            "💬 Đặt lịch tư vấn 1:1 hoặc tải khung mẫu miễn phí ngay tại **Bình luận ghim đầu tiên (#1)** (hoặc gõ **7NGAY**)! 👇"
        ),
        "scenes": [
            {
                "text": "Bạn rất muốn có một đội ngũ nhân sự trí tuệ nhân tạo phục vụ riêng, nhưng lại ngại cài đặt kỹ thuật và không biết lập trình?",
                "highlightKeyword": "nhân sự",
                "highlightWords": ["đội ngũ", "nhân sự", "kỹ thuật", "lập trình"],
            },
            {
                "text": "Tự mày mò hàng chục công cụ rời rạc trên mạng chỉ khiến bạn tốn hàng tháng trời mà hệ thống vẫn hay lỗi vặt.",
                "highlightKeyword": "rời rạc",
                "highlightWords": ["mày mò", "công cụ", "rời rạc", "lỗi vặt"],
            },
            {
                "text": "Tại AI Players, chúng tôi triển khai dịch vụ xây dựng Đội ngũ Subagent may đo một một theo lộ trình chìa khóa trao tay bảy ngày.",
                "highlightKeyword": "bảy ngày",
                "highlightWords": ["AI Players", "Subagent", "một một", "bảy ngày"],
            },
            {
                "text": "Hai ngày đầu khảo sát sát quy trình thực tế; bốn ngày tiếp theo thiết kế Tổng quản, các Subagent chuyên môn và nạp Bộ não thứ hai.",
                "highlightKeyword": "khảo sát",
                "highlightWords": ["khảo sát", "quy trình", "Tổng quản", "Bộ não"],
            },
            {
                "text": "Ngày thứ bảy bàn giao toàn bộ mã nguồn sở hữu vĩnh viễn, đấu nối thẳng vào điện thoại và hướng dẫn cầm tay chỉ việc tận nơi.",
                "highlightKeyword": "vĩnh viễn",
                "highlightWords": ["bàn giao", "mã nguồn", "vĩnh viễn", "điện thoại"],
            },
            {
                "text": "Truy cập ngay liên kết ở bình luận ghim số một để đặt lịch tư vấn một một và nhận bộ khung mười Subagent mẫu hôm nay.",
                "highlightKeyword": "tư vấn",
                "highlightWords": ["bình luận", "tư vấn", "một một", "Subagent"],
            },
        ],
    },
]


def get_audio_duration(mp3_path: Path) -> float:
    res = subprocess.run(
        [FFPROBE_EXE, "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(mp3_path)],
        capture_output=True,
        text=True,
    )
    try:
        val = float(res.stdout.strip())
        return val if val > 1.0 else 6.0
    except Exception:
        return 6.0


def step_generate_audio() -> None:
    print("🎙️ Bước 1: Kết xuất 24 file Voiceover chuẩn -3dB cho 4 Video Reels Subagent Agency...", flush=True)
    for reel in FOUR_REELS_SPEC:
        slug = reel["audio_slug"]
        for s_idx, sc in enumerate(reel["scenes"], 1):
            mp3_path = AUDIO_SUB_DIR / slug / f"scene{s_idx}.mp3"
            mp3_path.parent.mkdir(parents=True, exist_ok=True)
            if not mp3_path.is_file() or mp3_path.stat().st_size < 1500:
                last_err = ""
                for prov in ("vbee", "edge"):
                    res = subprocess.run(
                        [sys.executable, str(TTS_SCRIPT), "--page", "4", "--provider", prov, "--text", sc["text"], "--output", str(mp3_path)],
                        capture_output=True,
                        text=True,
                        encoding="utf-8",
                        errors="ignore",
                        check=False,
                    )
                    last_err = (res.stderr or res.stdout or "").strip()
                    if mp3_path.is_file() and mp3_path.stat().st_size >= 1500:
                        break
                    time.sleep(0.5)
                if not mp3_path.is_file() or mp3_path.stat().st_size < 1500:
                    print(f"❌ Không thể tạo file voice {slug}/scene{s_idx}.mp3: {last_err[-400:]}", flush=True)
                    sys.exit(1)
            sec = round(get_audio_duration(mp3_path), 3)
            print(f"  ✔ {slug}/scene{s_idx}.mp3 ({sec}s)", flush=True)


def _write_reel_audio_and_index(reel: dict) -> int:
    folder_dir = SRC_DIR / reel["folder"]
    folder_dir.mkdir(parents=True, exist_ok=True)
    slug = reel["audio_slug"]

    scenes_manifest = []
    tot_frames = 0
    for s_idx, sc in enumerate(reel["scenes"], 1):
        mp3_path = AUDIO_SUB_DIR / slug / f"scene{s_idx}.mp3"
        sec = round(get_audio_duration(mp3_path), 3) if mp3_path.exists() else 6.0
        pad = 38 if s_idx == 6 else 15
        frames = int(math.ceil(sec * 30.0)) + pad
        tot_frames += frames
        scenes_manifest.append({
            "id": f"scene{s_idx}",
            "text": sc["text"],
            "highlightKeyword": sc["highlightKeyword"],
            "highlightWords": sc["highlightWords"],
            "audioFile": f"audio/subagent_nov11/{slug}/scene{s_idx}.mp3",
            "durationSec": sec,
            "durationInFrames": frames,
        })

    audio_ts = (
        f"import {{ AudioManifest }} from '../AiAgentVsChatbotShort/types';\n\n"
        f"export const TOTAL_DURATION_FRAMES = {tot_frames};\n\n"
        f"export const audioManifest: AudioManifest = {{\n"
        f"  totalFrames: {tot_frames},\n"
        f"  totalSeconds: {round(tot_frames / 30.0, 2)},\n"
        f"  scenes: {json.dumps(scenes_manifest, ensure_ascii=False, indent=4)},\n"
        f"}};\n"
    )
    (folder_dir / "audioData.ts").write_text(audio_ts, encoding="utf-8")

    # Scene6 Outro (Consistent Brand-Kit Outro with Reel-specific CTA keyword)
    scene6_tsx = f"""import React from "react";
import {{ AbsoluteFill, Audio, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig }} from "remotion";
import {{ Rocket, Sparkles, BellRing }} from "../AiAgentVsChatbotShort/icons";
import {{ SubtitleBox }} from "../AiAgentVsChatbotShort/SubtitleBox";
import {{ audioManifest }} from "./audioData";

export const Scene6: React.FC = () => {{
  const frame = useCurrentFrame();
  const {{ fps }} = useVideoConfig();
  const scene = audioManifest.scenes[5];
  const cardScale = spring({{ frame, fps, config: {{ damping: 12, stiffness: 105 }} }});
  const btnPulse = 1 + Math.sin(frame / 6) * 0.045;
  const rocketY = Math.sin(frame / 5) * -10;

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-10 text-white">
      <Audio src={{staticFile(scene.audioFile)}} />
      <Audio src={{staticFile("brand-kit/sfx/apple-pay-sound.mp3")}} volume={{0.25}} />
      <Sequence from={{24}} durationInFrames={{45}}>
        <Audio src={{staticFile("brand-kit/sfx/discord-notification.mp3")}} volume={{0.22}} />
      </Sequence>
      <div
        style={{{{ transform: `scale(${{cardScale}})` }}}}
        className="flex w-full max-w-[900px] flex-col items-center gap-6 rounded-3xl border border-white/30 bg-white/[0.08] p-10 shadow-[0_20px_60px_rgba(0,0,0,0.25)] backdrop-blur-md"
      >
        <div
          style={{{{ backgroundColor: "#87ff00", transform: `translateY(${{rocketY}}px)` }}}}
          className="flex h-24 w-24 items-center justify-center rounded-3xl shadow-[0_0_40px_rgba(135,255,0,0.6)]"
        >
          <Rocket className="h-14 w-14 text-slate-950" />
        </div>
        <h2 style={{{{ color: "#87ff00" }}}} className="text-center text-6xl font-black tracking-tight drop-shadow">
          AI PLAYERS
        </h2>
        <p className="text-center text-[28px] font-bold text-white/95 leading-snug">
          Thiết Kế Đội Ngũ Subagent Cá Nhân &amp; Doanh Nghiệp May Đo 1:1
        </p>
        <div
          style={{{{ transform: `scale(${{btnPulse}})`, backgroundColor: "#87ff00" }}}}
          className="mt-2 flex items-center gap-4 rounded-full px-10 py-5 text-[28px] font-black text-slate-950 shadow-[0_0_36px_rgba(135,255,0,0.6)]"
        >
          <BellRing className="h-8 w-8 text-slate-950" />
          <span>{reel['outro_cta']}</span>
          <Sparkles className="h-8 w-8 text-slate-950" />
        </div>
      </div>
      <SubtitleBox
        text={{scene.text}}
        durationInFrames={{scene.durationInFrames}}
        highlightKeyword={{scene.highlightKeyword}}
        highlightWords={{scene.highlightWords}}
        className="mt-60"
      />
    </AbsoluteFill>
  );
}};
"""
    (folder_dir / "Scene6.tsx").write_text(scene6_tsx, encoding="utf-8")

    index_tsx = f"""import React from "react";
import {{ AbsoluteFill, Audio, Img, Series, interpolate, staticFile, useCurrentFrame, useVideoConfig }} from "remotion";
import {{ BRAND_THEME }} from "../brandTheme";
import {{ BrandHeader }} from "../AiAgentVsChatbotShort/BrandHeader";
import {{ audioManifest }} from "./audioData";
import {{ Scene1 }} from "./Scene1";
import {{ Scene2 }} from "./Scene2";
import {{ Scene3 }} from "./Scene3";
import {{ Scene4 }} from "./Scene4";
import {{ Scene5 }} from "./Scene5";
import {{ Scene6 }} from "./Scene6";

export const {reel['comp_id']}: React.FC = () => {{
  const frame = useCurrentFrame();
  const {{ durationInFrames }} = useVideoConfig();
  const fadeIn = interpolate(frame, [0, 10], [0, 1], {{ extrapolateLeft: "clamp", extrapolateRight: "clamp" }});
  const fadeOut = interpolate(frame, [durationInFrames - 16, durationInFrames], [1, 0], {{ extrapolateLeft: "clamp", extrapolateRight: "clamp" }});
  const orb1X = Math.sin(frame / 34) * 175;
  const orb1Y = Math.cos(frame / 39) * 135;
  const orb2X = Math.cos(frame / 29) * -190;
  const orb2Y = Math.sin(frame / 43) * 155;
  const scenes = [Scene1, Scene2, Scene3, Scene4, Scene5, Scene6];

  return (
    <AbsoluteFill style={{{{ opacity: fadeIn * fadeOut }}}} className="relative overflow-hidden bg-slate-950 font-sans text-white select-none">
      <AbsoluteFill>
        <Img src={{staticFile("brand-kit/bg/BG-video-motion.jpg")}} className="h-full w-full object-cover" />
        <div
          style={{{{ transform: `translate(${{orb1X}}px, ${{orb1Y}}px)`, background: "radial-gradient(circle, rgba(135,255,0,0.16) 0%, rgba(135,255,0,0) 70%)" }}}}
          className="absolute top-1/4 left-1/4 h-[520px] w-[520px] rounded-full pointer-events-none"
        />
        <div
          style={{{{ transform: `translate(${{orb2X}}px, ${{orb2Y}}px)`, background: "radial-gradient(circle, rgba(56,189,248,0.18) 0%, rgba(56,189,248,0) 70%)" }}}}
          className="absolute bottom-1/4 right-1/4 h-[560px] w-[560px] rounded-full pointer-events-none"
        />
      </AbsoluteFill>
      <Audio src={{staticFile("brand-kit/bgm/1.The Violins.mp3")}} volume={{0.10}} />
      <BrandHeader channelName={{BRAND_THEME.channelName}} />
      <Series>
        {{audioManifest.scenes.map((sc, idx) => {{
          const Comp = scenes[idx];
          return (
            <Series.Sequence key={{sc.id}} durationInFrames={{sc.durationInFrames}}>
              <Comp />
            </Series.Sequence>
          );
        }})}}
      </Series>
      <div className="absolute left-20 right-20 bottom-44 h-2 rounded-full bg-white/20 overflow-hidden">
        <div style={{{{ width: `${{(frame / durationInFrames) * 100}}%`, backgroundColor: "#87ff00" }}}} className="h-full shadow-[0_0_12px_#87ff00]" />
      </div>
    </AbsoluteFill>
  );
}};
"""
    (folder_dir / "index.tsx").write_text(index_tsx, encoding="utf-8")
    return tot_frames


def write_bespoke_scenes_all_4_reels() -> None:
    """
    Mỗi Scene1..Scene5 trên cả 4 Reel có khung xương JSX + thẻ SVG + thuộc tính className hoàn toàn độc bản
    để vượt qua cổng cứng `verify_zero_clone_tsx(SRC_DIR)` và `verify_video_slide_brandkit_compliance`.
    """
    # =========================================================================
    # REEL 11: Personal 6-Subagent Team (Orbital / Split / Hub / 2x2 / Vault)
    # =========================================================================
    r11 = SRC_DIR / "ReelSub11PersonalTeam"
    r11.mkdir(parents=True, exist_ok=True)

    (r11 / "Scene1.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene1: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[0];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 105 } });
  const floatY = Math.sin(frame / 9) * 10;
  const handDeg = frame * 4;

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-12 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Sequence from={18} durationInFrames={40}><Audio src={staticFile("brand-kit/sfx/discord-notification.mp3")} volume={0.22} /></Sequence>
      <div style={{ transform: `scale(${pop})` }} className="rounded-full border border-white/30 bg-white/10 px-9 py-3 backdrop-blur-md">
        <span className="text-2xl font-black tracking-widest text-[#87ff00]">NGHỊCH LÝ LÀM VIỆC CÙNG AI</span>
      </div>
      <h1 className="mt-7 text-center text-[54px] font-black leading-tight text-[#87ff00] drop-shadow">
        MỞ AI CẢ NGÀY NHƯNG<br />VẪN NGẬP ĐẦU LÀM TAY?
      </h1>
      <div style={{ transform: `translateY(${floatY}px)` }} className="mt-8 flex w-full max-w-[880px] items-center justify-between rounded-3xl border border-white/30 bg-white/[0.08] p-9 backdrop-blur-md">
        <svg width="230" height="230" viewBox="0 0 230 230">
          <circle cx="115" cy="115" r="95" fill="none" stroke="rgba(255,255,255,0.28)" strokeWidth="8" />
          <path d="M 115 20 A 95 95 0 1 1 38 171" fill="none" stroke="#87ff00" strokeWidth="10" strokeLinecap="round" />
          <line x1="115" y1="115" x2={115 + Math.cos(handDeg * 0.05) * 65} y2={115 + Math.sin(handDeg * 0.05) * 65} stroke="#87ff00" strokeWidth="7" strokeLinecap="round" />
        </svg>
        <div className="flex w-[520px] flex-col gap-4">
          <div className="rounded-2xl border-l-4 border-[#87ff00] bg-white/10 px-6 py-4 text-[27px] font-bold">Gõ 20 câu lệnh rời rạc mỗi sáng</div>
          <div className="rounded-2xl border-l-4 border-cyan-300 bg-white/10 px-6 py-4 text-[27px] font-bold">Tự copy-paste sang 5 phần mềm</div>
          <div className="rounded-2xl border-l-4 border-rose-300 bg-white/10 px-6 py-4 text-[27px] font-bold">22h đêm vẫn chưa xong việc!</div>
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r11 / "Scene2.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene2: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[1];
  const s = spring({ frame, fps, config: { damping: 13, stiffness: 100 } });
  const shake = Math.sin(frame / 3) * 4;

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-10 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/apple-pay-sound.mp3")} volume={0.22} />
      <h2 className="text-center text-[50px] font-black leading-tight text-[#87ff00] drop-shadow">
        1 KHUNG CHAT ĐƠN LẺ<br />BỊ LOẠN NGỮ CẢNH!
      </h2>
      <div style={{ transform: `scale(${s}) translateX(${shake}px)` }} className="mt-8 grid w-full max-w-[900px] grid-cols-2 gap-6 rounded-3xl border border-white/30 bg-white/[0.08] p-9 backdrop-blur-md">
        <div className="col-span-2 flex items-center justify-center">
          <svg width="520" height="120" viewBox="0 0 520 120">
            <path d="M 20 60 Q 130 5 240 60 T 500 60" fill="none" stroke="#fb7185" strokeWidth="7" />
            <polygon points="260,18 295,95 225,95" fill="rgba(251,113,133,0.35)" stroke="#87ff00" strokeWidth="4" />
          </svg>
        </div>
        <div className="rounded-2xl border border-white/25 bg-white/10 p-6 text-center text-[26px] font-extrabold">Nhồi chung tài chính &amp; viết bài</div>
        <div className="rounded-2xl border border-white/25 bg-white/10 p-6 text-center text-[26px] font-extrabold">Quên sạch quy tắc thương hiệu</div>
        <div className="col-span-2 rounded-2xl bg-[#87ff00] py-4 text-center text-[28px] font-black text-slate-950">CẦN ĐỘI NGŨ CHUYÊN MÔN HÓA!</div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r11 / "Scene3.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene3: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[2];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 100 } });
  const pulse = 1 + Math.sin(frame / 7) * 0.05;

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-12 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/apple-pay-sound.mp3")} volume={0.22} />
      <h2 className="text-center text-[50px] font-black leading-tight text-[#87ff00] drop-shadow">
        ĐỘI NGŨ 6 SUBAGENT CÁ NHÂN<br />CÓ TỔNG QUẢN CHỈ HUY
      </h2>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 flex w-full max-w-[900px] flex-col items-center rounded-3xl border border-white/30 bg-white/[0.08] p-9 backdrop-blur-md">
        <div style={{ transform: `scale(${pulse})` }} className="rounded-2xl bg-[#87ff00] px-10 py-4 text-[32px] font-black text-slate-950 shadow-lg">
          👑 TỔNG QUẢN MAMA (NHẬN 1 LỆNH)
        </div>
        <svg width="700" height="90" viewBox="0 0 700 90">
          <path d="M 350 5 L 120 82 M 350 5 L 350 82 M 350 5 L 580 82" stroke="#87ff00" strokeWidth="5" fill="none" />
          <circle cx="350" cy="10" r="8" fill="#87ff00" />
        </svg>
        <div className="grid w-full grid-cols-3 gap-5 text-center">
          <div className="rounded-2xl border border-white/30 bg-white/10 p-5 text-[24px] font-bold">Nghiên Cứu &amp; Báo Cáo</div>
          <div className="rounded-2xl border border-white/30 bg-white/10 p-5 text-[24px] font-bold">Nội Dung &amp; Đồ Họa</div>
          <div className="rounded-2xl border border-white/30 bg-white/10 p-5 text-[24px] font-bold">Lịch Trình &amp; Bộ Não #2</div>
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r11 / "Scene4.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene4: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[3];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 105 } });
  const waveY = Math.sin(frame / 8) * 6;

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-10 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/discord-notification.mp3")} volume={0.20} />
      <h2 className="text-center text-[48px] font-black leading-tight text-[#87ff00] drop-shadow">
        CHUYÊN MÔN HÓA TỪNG VỊ TRÍ
      </h2>
      <div style={{ transform: `scale(${pop}) translateY(${waveY}px)` }} className="mt-8 grid w-full max-w-[900px] grid-cols-2 gap-6">
        <div className="rounded-3xl border-t-4 border-[#87ff00] bg-white/[0.10] p-7 backdrop-blur-md">
          <div className="text-[22px] font-black text-[#87ff00]">SUBAGENT 01</div>
          <div className="mt-2 text-[30px] font-black">Quét Thị Trường</div>
          <div className="mt-1 text-[22px] text-white/85">Tóm tắt 50 nguồn tin mỗi sáng</div>
        </div>
        <div className="rounded-3xl border-t-4 border-cyan-300 bg-white/[0.10] p-7 backdrop-blur-md">
          <div className="text-[22px] font-black text-cyan-300">SUBAGENT 02</div>
          <div className="mt-2 text-[30px] font-black">Biên Kịch Hook 3s</div>
          <div className="mt-1 text-[22px] text-white/85">Viết bài chuẩn văn phong riêng</div>
        </div>
        <div className="rounded-3xl border-t-4 border-emerald-300 bg-white/[0.10] p-7 backdrop-blur-md">
          <div className="text-[22px] font-black text-emerald-300">SUBAGENT 03</div>
          <div className="mt-2 text-[30px] font-black">Studio Thiết Kế</div>
          <div className="mt-1 text-[22px] text-white/85">Ảnh &amp; Video độc bản Zero-Clone</div>
        </div>
        <div className="rounded-3xl border-t-4 border-amber-300 bg-white/[0.10] p-7 backdrop-blur-md">
          <div className="text-[22px] font-black text-amber-300">SUBAGENT 04</div>
          <div className="mt-2 text-[30px] font-black">Thư Ký Lịch Trình</div>
          <div className="mt-1 text-[22px] text-white/85">Nhắc hẹn qua Zalo &amp; Telegram</div>
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r11 / "Scene5.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene5: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[4];
  const pop = spring({ frame, fps, config: { damping: 13, stiffness: 105 } });
  const rot = Math.sin(frame / 12) * 6;

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-12 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/apple-pay-sound.mp3")} volume={0.22} />
      <h2 className="text-center text-[50px] font-black leading-tight text-[#87ff00] drop-shadow">
        BỘ NÃO THỨ 2 GHI NHỚ<br />100% PHONG CÁCH CỦA BẠN
      </h2>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 flex w-full max-w-[880px] flex-col items-center gap-6 rounded-3xl border border-white/30 bg-white/[0.08] p-9 backdrop-blur-md">
        <svg width="220" height="160" viewBox="0 0 220 160" style={{ transform: `rotate(${rot}deg)` }}>
          <ellipse cx="110" cy="80" rx="92" ry="58" fill="rgba(135,255,0,0.16)" stroke="#87ff00" strokeWidth="5" />
          <path d="M 55 80 C 82 32, 138 32, 165 80 C 138 128, 82 128, 55 80 Z" fill="none" stroke="#38bdf8" strokeWidth="4" />
        </svg>
        <div className="flex w-full justify-between gap-5">
          <div className="w-1/2 rounded-2xl border border-white/25 bg-white/10 p-6 text-center text-[25px] font-bold">Đồng bộ Máy Công Ty ↔ Máy Ở Nhà</div>
          <div className="w-1/2 rounded-2xl border border-white/25 bg-white/10 p-6 text-center text-[25px] font-bold">Điều khiển từ xa trên Điện thoại</div>
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    # =========================================================================
    # REEL 12: Enterprise 4 Departments (BarDrop / 4-Pillar / SplitSpeed / Table / Shield)
    # =========================================================================
    r12 = SRC_DIR / "ReelSub12EnterpriseDepts"
    r12.mkdir(parents=True, exist_ok=True)

    (r12 / "Scene1.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene1: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[0];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 100 } });
  const dip = Math.sin(frame / 7) * 8;

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-10 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/discord-notification.mp3")} volume={0.22} />
      <h1 className="text-center text-[52px] font-black leading-tight text-[#87ff00] drop-shadow">
        NHÂN SỰ NGHỈ ĐỘT XUẤT<br />LÀ ĐỨT GÃY QUY TRÌNH?
      </h1>
      <div style={{ transform: `scale(${pop}) translateY(${dip}px)` }} className="mt-9 grid w-full max-w-[900px] grid-cols-3 gap-5 rounded-3xl border border-white/30 bg-white/[0.08] p-8 backdrop-blur-md">
        <div className="col-span-3">
          <svg width="820" height="110" viewBox="0 0 820 110">
            <path d="M 30 25 L 280 25 L 410 92 L 790 92" fill="none" stroke="#87ff00" strokeWidth="8" strokeDasharray="16 10" />
            <rect x="380" y="55" width="60" height="44" rx="10" fill="#fb7185" />
          </svg>
        </div>
        <div className="rounded-2xl bg-white/10 p-5 text-center text-[24px] font-bold">Chi phí lương cố định cao</div>
        <div className="rounded-2xl bg-white/10 p-5 text-center text-[24px] font-bold">Đào tạo lại từ con số 0</div>
        <div className="rounded-2xl bg-white/10 p-5 text-center text-[24px] font-bold">Bỏ lỡ khách ngoài giờ</div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r12 / "Scene2.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene2: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[1];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 105 } });

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-11 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/apple-pay-sound.mp3")} volume={0.22} />
      <h2 className="text-center text-[50px] font-black leading-tight text-[#87ff00] drop-shadow">
        XÂY DỰNG 4 PHÒNG BAN<br />SUBAGENT TỰ HÀNH 24/7
      </h2>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 flex w-full max-w-[900px] flex-col gap-4 rounded-3xl border border-white/30 bg-white/[0.08] p-8 backdrop-blur-md">
        <div className="flex items-center justify-between rounded-2xl border-r-4 border-[#87ff00] bg-white/10 px-7 py-4 text-[27px] font-extrabold"><span>01 • Phòng Marketing Đa Kênh</span><span className="text-[#87ff00]">24/7</span></div>
        <div className="flex items-center justify-between rounded-2xl border-r-4 border-cyan-300 bg-white/10 px-7 py-4 text-[27px] font-extrabold"><span>02 • Phòng Sales &amp; CSKH Tức Thì</span><span className="text-cyan-300">3 Giây</span></div>
        <div className="flex items-center justify-between rounded-2xl border-r-4 border-emerald-300 bg-white/10 px-7 py-4 text-[27px] font-extrabold"><span>03 • Phòng Tài Chính &amp; Đối Soát</span><span className="text-emerald-300">100%</span></div>
        <div className="flex items-center justify-between rounded-2xl border-r-4 border-amber-300 bg-white/10 px-7 py-4 text-[27px] font-extrabold"><span>04 • Phòng Nhân Sự Đào Tạo SOP</span><span className="text-amber-300">Tự Động</span></div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r12 / "Scene3.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene3: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[2];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 105 } });
  const pulse = 1 + Math.sin(frame / 5) * 0.06;

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-10 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/discord-notification.mp3")} volume={0.22} />
      <h2 className="text-center text-[49px] font-black leading-tight text-[#87ff00] drop-shadow">
        SẢN XUẤT ĐA KÊNH &amp;<br />PHẢN HỒI KHÁCH TRONG 3 GIÂY
      </h2>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 grid w-full max-w-[900px] grid-cols-5 gap-5 rounded-3xl border border-white/30 bg-white/[0.08] p-8 backdrop-blur-md">
        <div className="col-span-2 flex flex-col items-center justify-center rounded-2xl bg-[#87ff00] p-6 text-slate-950" style={{ transform: `scale(${pulse})` }}>
          <span className="text-[64px] font-black leading-none">3s</span>
          <span className="mt-2 text-center text-[23px] font-black">TỐC ĐỘ CHỐT ĐƠN</span>
        </div>
        <div className="col-span-3 flex flex-col justify-center gap-4">
          <svg width="460" height="70" viewBox="0 0 460 70">
            <path d="M 15 55 L 145 42 L 290 22 L 440 8" fill="none" stroke="#87ff00" strokeWidth="6" strokeLinecap="round" />
          </svg>
          <div className="rounded-xl bg-white/10 p-4 text-[25px] font-bold">Không rớt khách nhắn lúc 23h đêm</div>
          <div className="rounded-xl bg-white/10 p-4 text-[25px] font-bold">Tự động ghim link &amp; phân loại nhu cầu</div>
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r12 / "Scene4.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene4: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[3];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 100 } });

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-11 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/apple-pay-sound.mp3")} volume={0.22} />
      <h2 className="text-center text-[48px] font-black leading-tight text-[#87ff00] drop-shadow">
        ĐỐI SOÁT SỐ LIỆU 100%<br />&amp; MENTOR ĐÀO TẠO NỘI BỘ
      </h2>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 w-full max-w-[900px] rounded-3xl border border-white/30 bg-white/[0.08] p-8 backdrop-blur-md">
        <table className="w-full text-left text-[25px]">
          <thead>
            <tr className="border-b border-white/30 text-[#87ff00]">
              <th className="pb-4 font-black">PHÒNG BAN AI</th>
              <th className="pb-4 font-black">HIỆU QUẢ THỰC TẾ</th>
            </tr>
          </thead>
          <tbody>
            <tr className="border-b border-white/15">
              <td className="py-5 font-extrabold">Subagent Kế Toán</td>
              <td className="py-5">Khớp 5.000 dòng đơn hàng không lệch số lẻ</td>
            </tr>
            <tr>
              <td className="pt-5 font-extrabold">Subagent Đào Tạo SOP</td>
              <td className="pt-5">Giảm 90% thời gian kèm nhân sự mới</td>
            </tr>
          </tbody>
        </table>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r12 / "Scene5.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene5: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[4];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 105 } });
  const glow = 1 + Math.sin(frame / 6) * 0.04;

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-10 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/discord-notification.mp3")} volume={0.20} />
      <h2 className="text-center text-[50px] font-black leading-tight text-[#87ff00] drop-shadow">
        BẢO MẬT DỮ LIỆU NỘI BỘ<br />&amp; CỔNG DUYỆT CHẤT LƯỢNG
      </h2>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 flex w-full max-w-[880px] items-center gap-8 rounded-3xl border border-white/30 bg-white/[0.08] p-9 backdrop-blur-md">
        <svg width="210" height="220" viewBox="0 0 210 220" style={{ transform: `scale(${glow})` }}>
          <polygon points="105,12 195,54 172,168 105,208 38,168 15,54" fill="rgba(135,255,0,0.18)" stroke="#87ff00" strokeWidth="6" />
          <path d="M 74 112 L 98 136 L 142 86" fill="none" stroke="#ffffff" strokeWidth="10" strokeLinecap="round" />
        </svg>
        <div className="flex flex-1 flex-col gap-4">
          <div className="rounded-2xl bg-white/10 p-5 text-[26px] font-bold">✔ Lưu trữ trên hạ tầng riêng doanh nghiệp</div>
          <div className="rounded-2xl bg-white/10 p-5 text-[26px] font-bold">✔ Cổng Hard Gate ≥ 9.0/10 trước khi đăng</div>
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    # =========================================================================
    # REEL 13: Meeting Secretary & Project Manager
    # =========================================================================
    r13 = SRC_DIR / "ReelSub13MeetingSecretary"
    r13.mkdir(parents=True, exist_ok=True)

    (r13 / "Scene1.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene1: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[0];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 105 } });

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-11 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/discord-notification.mp3")} volume={0.22} />
      <h1 className="text-center text-[51px] font-black leading-tight text-[#87ff00] drop-shadow">
        HỌP CẢ TIẾNG XONG<br />ĐẦU VIỆC TRÔI VÀO QUÊN LÃNG?
      </h1>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 flex w-full max-w-[900px] flex-col gap-5 rounded-3xl border border-white/30 bg-white/[0.08] p-9 backdrop-blur-md">
        <div className="flex items-center justify-between rounded-2xl bg-white/10 px-7 py-5">
          <span className="text-[28px] font-black text-[#87ff00]">THỨ HAI</span>
          <span className="text-[26px] font-bold">Họp giao ban 60 phút sôi nổi</span>
        </div>
        <svg width="780" height="46" viewBox="0 0 780 46">
          <path d="M 390 4 L 390 40 M 374 26 L 390 42 L 406 26" stroke="#87ff00" strokeWidth="6" fill="none" />
        </svg>
        <div className="flex items-center justify-between rounded-2xl border border-rose-300/50 bg-white/10 px-7 py-5">
          <span className="text-[28px] font-black text-rose-300">THỨ NĂM</span>
          <span className="text-[26px] font-bold">Không ai nhớ rõ deadline của mình!</span>
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r13 / "Scene2.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene2: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[1];
  const pop = spring({ frame, fps, config: { damping: 13, stiffness: 100 } });
  const barH = 35 + Math.abs(Math.sin(frame / 4)) * 55;

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-10 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/apple-pay-sound.mp3")} volume={0.22} />
      <h2 className="text-center text-[49px] font-black leading-tight text-[#87ff00] drop-shadow">
        GHI TAY THÌ SÓT Ý,<br />NGHE LẠI BĂNG THÌ MẤT GIỜ!
      </h2>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 flex w-full max-w-[880px] items-center gap-7 rounded-3xl border border-white/30 bg-white/[0.08] p-9 backdrop-blur-md">
        <svg width="260" height="170" viewBox="0 0 260 170">
          <rect x="20" y={85 - barH / 2} width="26" height={barH} rx="12" fill="#87ff00" />
          <rect x="68" y="25" width="26" height="120" rx="12" fill="#38bdf8" />
          <rect x="116" y={85 - barH * 0.7} width="26" height={barH * 1.4} rx="12" fill="#87ff00" />
          <rect x="164" y="40" width="26" height="90" rx="12" fill="#38bdf8" />
          <rect x="212" y="55" width="26" height="60" rx="12" fill="#87ff00" />
        </svg>
        <div className="flex flex-1 flex-col gap-4">
          <div className="rounded-2xl bg-white/10 p-5 text-[25px] font-bold">File ghi âm 60 phút không ai mở lại</div>
          <div className="rounded-2xl bg-white/10 p-5 text-[25px] font-bold">Sếp phải tự nhắn hỏi tiến độ từng người</div>
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r13 / "Scene3.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene3: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[2];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 105 } });

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-12 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/discord-notification.mp3")} volume={0.22} />
      <h2 className="text-center text-[50px] font-black leading-tight text-[#87ff00] drop-shadow">
        SUBAGENT THƯ KÝ ĐIỀU HÀNH<br />BÓC TÁCH TRONG 45 GIÂY
      </h2>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 grid w-full max-w-[900px] grid-cols-4 gap-5 rounded-3xl border border-white/30 bg-white/[0.08] p-8 backdrop-blur-md">
        <div className="col-span-4 flex items-center justify-between rounded-2xl bg-[#87ff00] px-8 py-5 text-slate-950">
          <span className="text-[30px] font-black">🎙️ 60 PHÚT HỌP</span>
          <span className="text-[30px] font-black">➔ 5 KẾT LUẬN CỐT LÕI (45s)</span>
        </div>
        <div className="col-span-2 rounded-2xl bg-white/10 p-6 text-[25px] font-bold">Lọc bỏ 100% trao đổi lan man</div>
        <div className="col-span-2 rounded-2xl bg-white/10 p-6 text-[25px] font-bold">Chuẩn hóa biên bản chuyên nghiệp</div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r13 / "Scene4.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene4: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[3];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 100 } });

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-10 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/apple-pay-sound.mp3")} volume={0.22} />
      <h2 className="text-center text-[49px] font-black leading-tight text-[#87ff00] drop-shadow">
        CHIA ĐẦU VIỆC RÕ NGƯỜI,<br />LƯU THẲNG VÀO BỘ NÃO #2
      </h2>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 flex w-full max-w-[900px] flex-col gap-5 rounded-3xl border border-white/30 bg-white/[0.08] p-8 backdrop-blur-md">
        <div className="grid grid-cols-3 gap-4 rounded-2xl bg-white/15 p-5 text-center text-[24px] font-black text-[#87ff00]">
          <span>NHÂN SỰ</span><span>NHIỆM VỤ</span><span>DEADLINE</span>
        </div>
        <div className="grid grid-cols-3 gap-4 rounded-2xl bg-white/10 p-5 text-center text-[24px] font-bold">
          <span>Trưởng nhóm MKT</span><span>Lên chiến dịch mới</span><span>17:00 Thứ 4</span>
        </div>
        <div className="grid grid-cols-3 gap-4 rounded-2xl bg-white/10 p-5 text-center text-[24px] font-bold">
          <span>Phòng Kinh doanh</span><span>Gửi báo giá đối tác</span><span>11:00 Thứ 5</span>
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r13 / "Scene5.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene5: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[4];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 105 } });
  const bob = Math.sin(frame / 7) * 7;

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-12 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/discord-notification.mp3")} volume={0.22} />
      <h2 className="text-center text-[49px] font-black leading-tight text-[#87ff00] drop-shadow">
        TỰ NHẮC DEADLINE ZALO<br />&amp; BÁO CÁO 6 DÒNG CHO SẾP
      </h2>
      <div style={{ transform: `scale(${pop}) translateY(${bob}px)` }} className="mt-8 flex w-full max-w-[880px] flex-col gap-5 rounded-3xl border border-white/30 bg-white/[0.08] p-9 backdrop-blur-md">
        <svg width="760" height="84" viewBox="0 0 760 84">
          <rect x="10" y="14" width="210" height="56" rx="28" fill="#87ff00" />
          <path d="M 235 42 L 515 42" stroke="#87ff00" strokeWidth="5" strokeDasharray="12 8" />
          <rect x="530" y="14" width="220" height="56" rx="28" fill="#38bdf8" />
        </svg>
        <div className="rounded-2xl border-l-4 border-[#87ff00] bg-white/10 p-6 text-[26px] font-bold">
          📲 08:00 Sáng: Gửi báo cáo tổng hợp tiến độ thẳng về điện thoại CEO!
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    # =========================================================================
    # REEL 14: 7-Day Custom Subagent Handover Service
    # =========================================================================
    r14 = SRC_DIR / "ReelSub14CustomHandover"
    r14.mkdir(parents=True, exist_ok=True)

    (r14 / "Scene1.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene1: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[0];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 105 } });

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-12 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/discord-notification.mp3")} volume={0.22} />
      <div className="rounded-full bg-[#87ff00] px-8 py-2.5 text-2xl font-black text-slate-950">KHÔNG CẦN BIẾT LẬP TRÌNH</div>
      <h1 className="mt-6 text-center text-[51px] font-black leading-tight text-[#87ff00] drop-shadow">
        MUỐN CÓ ĐỘI NHÂN SỰ AI<br />NHƯNG NGẠI KỸ THUẬT?
      </h1>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 grid w-full max-w-[880px] grid-cols-2 gap-6 rounded-3xl border border-white/30 bg-white/[0.08] p-9 backdrop-blur-md">
        <div className="rounded-2xl border-b-4 border-cyan-300 bg-white/10 p-6 text-[26px] font-bold">Bạn giỏi kinh doanh &amp; chuyên môn</div>
        <div className="rounded-2xl border-b-4 border-[#87ff00] bg-white/10 p-6 text-[26px] font-bold">AI Players lo trọn gói phần kỹ thuật!</div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r14 / "Scene2.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene2: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[1];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 100 } });

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-11 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/apple-pay-sound.mp3")} volume={0.22} />
      <h2 className="text-center text-[49px] font-black leading-tight text-[#87ff00] drop-shadow">
        ĐỪNG TỐN HÀNG THÁNG TRỜI<br />MÀY MÒ CÔNG CỤ RỜI RẠC!
      </h2>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 flex w-full max-w-[900px] flex-col items-center gap-6 rounded-3xl border border-white/30 bg-white/[0.08] p-9 backdrop-blur-md">
        <svg width="680" height="110" viewBox="0 0 680 110">
          <circle cx="95" cy="55" r="36" fill="none" stroke="#fb7185" strokeWidth="6" />
          <circle cx="255" cy="55" r="36" fill="none" stroke="#fb7185" strokeWidth="6" />
          <circle cx="415" cy="55" r="36" fill="none" stroke="#fb7185" strokeWidth="6" />
          <path d="M 520 20 L 640 90 M 640 20 L 520 90" stroke="#87ff00" strokeWidth="8" strokeLinecap="round" />
        </svg>
        <div className="w-full rounded-2xl bg-white/10 p-5 text-center text-[27px] font-extrabold">
          10 công cụ không nối nhau = Tốn phí thuê bao mà vẫn làm thủ công!
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r14 / "Scene3.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene3: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[2];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 105 } });
  const glow = 1 + Math.sin(frame / 6) * 0.04;

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-10 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/discord-notification.mp3")} volume={0.22} />
      <h2 className="text-center text-[50px] font-black leading-tight text-[#87ff00] drop-shadow">
        DỊCH VỤ XÂY SUBAGENT MAY ĐO<br />CHÌA KHÓA TRAO TAY 7 NGÀY
      </h2>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 flex w-full max-w-[880px] items-center justify-around rounded-3xl border border-white/30 bg-white/[0.08] p-10 backdrop-blur-md">
        <div style={{ transform: `scale(${glow})` }} className="flex h-44 w-44 flex-col items-center justify-center rounded-full bg-[#87ff00] text-slate-950 shadow-xl">
          <span className="text-[66px] font-black leading-none">7</span>
          <span className="text-[24px] font-black">NGÀY</span>
        </div>
        <div className="flex w-[470px] flex-col gap-4">
          <div className="rounded-2xl border-l-4 border-[#87ff00] bg-white/10 p-5 text-[26px] font-bold">Thiết kế riêng 1:1 theo ngành nghề</div>
          <div className="rounded-2xl border-l-4 border-cyan-300 bg-white/10 p-5 text-[26px] font-bold">Dành cho cả Cá nhân &amp; Doanh nghiệp</div>
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r14 / "Scene4.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene4: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[3];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 100 } });

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-12 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/apple-pay-sound.mp3")} volume={0.22} />
      <h2 className="text-center text-[49px] font-black leading-tight text-[#87ff00] drop-shadow">
        LỘ TRÌNH KỸ SƯ AI PLAYERS<br />THIẾT KẾ HỆ THỐNG CHO BẠN
      </h2>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 grid w-full max-w-[900px] grid-cols-3 gap-5 rounded-3xl border border-white/30 bg-white/[0.08] p-8 backdrop-blur-md">
        <div className="flex flex-col justify-between rounded-2xl bg-white/10 p-6">
          <span className="text-[24px] font-black text-[#87ff00]">NGÀY 1 – 2</span>
          <span className="mt-3 text-[26px] font-extrabold">Khảo sát quy trình &amp; bài toán thực tế</span>
        </div>
        <div className="flex flex-col justify-between rounded-2xl bg-white/10 p-6">
          <span className="text-[24px] font-black text-cyan-300">NGÀY 3 – 4</span>
          <span className="mt-3 text-[26px] font-extrabold">Dựng Tổng quản Mama &amp; Đội Subagent</span>
        </div>
        <div className="flex flex-col justify-between rounded-2xl bg-white/10 p-6">
          <span className="text-[24px] font-black text-emerald-300">NGÀY 5 – 6</span>
          <span className="mt-3 text-[26px] font-extrabold">Nạp Bộ não thứ 2 &amp; nối kênh tự động</span>
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")

    (r14 / "Scene5.tsx").write_text("""import React from "react";
import { AbsoluteFill, Audio, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SubtitleBox } from "../AiAgentVsChatbotShort/SubtitleBox";
import { audioManifest } from "./audioData";

export const Scene5: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sc = audioManifest.scenes[4];
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 105 } });

  return (
    <AbsoluteFill className="flex flex-col items-center justify-center px-11 text-white">
      <Audio src={staticFile(sc.audioFile)} />
      <Audio src={staticFile("brand-kit/sfx/discord-notification.mp3")} volume={0.22} />
      <h2 className="text-center text-[50px] font-black leading-tight text-[#87ff00] drop-shadow">
        NGÀY 7: BÀN GIAO VĨNH VIỄN<br />&amp; CẦM TAY CHỈ VIỆC 1:1
      </h2>
      <div style={{ transform: `scale(${pop})` }} className="mt-8 flex w-full max-w-[900px] flex-col items-center gap-6 rounded-3xl border border-white/30 bg-white/[0.08] p-9 backdrop-blur-md">
        <svg width="640" height="95" viewBox="0 0 640 95">
          <path d="M 40 78 L 210 55 L 410 34 L 600 14" fill="none" stroke="#87ff00" strokeWidth="8" strokeLinecap="round" />
          <circle cx="600" cy="14" r="12" fill="#87ff00" />
        </svg>
        <div className="grid w-full grid-cols-2 gap-5">
          <div className="rounded-2xl bg-[#87ff00] p-5 text-center text-[25px] font-black text-slate-950">100% Sở Hữu Mã Nguồn</div>
          <div className="rounded-2xl border border-white/30 bg-white/10 p-5 text-center text-[25px] font-black">Điều Khiển Trên Điện Thoại</div>
        </div>
      </div>
      <SubtitleBox text={sc.text} durationInFrames={sc.durationInFrames} highlightKeyword={sc.highlightKeyword} highlightWords={sc.highlightWords} className="mt-52" />
    </AbsoluteFill>
  );
};
""", encoding="utf-8")


def update_root_tsx() -> None:
    root_tsx = """import "./index.css";
import React from "react";
import { Composition } from "remotion";
import { AiHallucination45s } from "./AiHallucinationShort";
import { aiHallucinationSchema } from "./AiHallucinationShort/types";
import { TOTAL_DURATION_FRAMES as AI_HALLUCINATION_FRAMES } from "./AiHallucinationShort/audioData";
import { AiAgentVsChatbotShort } from "./AiAgentVsChatbotShort";
import { aiAgentVsChatbotSchema } from "./AiAgentVsChatbotShort/types";
import { TOTAL_DURATION_FRAMES as AI_AGENT_VS_CHATBOT_FRAMES } from "./AiAgentVsChatbotShort/audioData";
import { AiMapPillarsShort } from "./AiMapPillarsShort";
import { aiMapPillarsSchema } from "./AiMapPillarsShort/types";
import { TOTAL_DURATION_FRAMES as AI_MAP_PILLARS_FRAMES } from "./AiMapPillarsShort/audioData";
import { ReelSub11PersonalTeam } from "./ReelSub11PersonalTeam";
import { TOTAL_DURATION_FRAMES as F_REEL11 } from "./ReelSub11PersonalTeam/audioData";
import { ReelSub12EnterpriseDepts } from "./ReelSub12EnterpriseDepts";
import { TOTAL_DURATION_FRAMES as F_REEL12 } from "./ReelSub12EnterpriseDepts/audioData";
import { ReelSub13MeetingSecretary } from "./ReelSub13MeetingSecretary";
import { TOTAL_DURATION_FRAMES as F_REEL13 } from "./ReelSub13MeetingSecretary/audioData";
import { ReelSub14CustomHandover } from "./ReelSub14CustomHandover";
import { TOTAL_DURATION_FRAMES as F_REEL14 } from "./ReelSub14CustomHandover/audioData";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="AiHallucination45s"
        component={AiHallucination45s}
        durationInFrames={AI_HALLUCINATION_FRAMES}
        fps={30}
        width={1080}
        height={1920}
        schema={aiHallucinationSchema}
        defaultProps={{
          title: "Căn Bệnh Ảo Giác Của Trí Tuệ Nhân Tạo",
          subtitle: "Tại Sao Nó Hay Bịa Số Liệu",
        }}
      />
      <Composition
        id="AiAgentVsChatbotShort"
        component={AiAgentVsChatbotShort}
        durationInFrames={AI_AGENT_VS_CHATBOT_FRAMES}
        fps={30}
        width={1080}
        height={1920}
        schema={aiAgentVsChatbotSchema}
        defaultProps={{
          title: "AI Agent Tự Hành Khác Gì Chatbot?",
          subtitle: "Hệ Thống AI Tự Động Hóa",
        }}
      />
      <Composition
        id="AiMapPillarsShort"
        component={AiMapPillarsShort}
        durationInFrames={AI_MAP_PILLARS_FRAMES}
        fps={30}
        width={1080}
        height={1920}
        schema={aiMapPillarsSchema}
        defaultProps={{
          title: "Bản Đồ AI Hiện Tại & Tương Lai",
          subtitle: "4 Trụ Cột Hiện Tại",
        }}
      />
      <Composition id="ReelSub11PersonalTeam" component={ReelSub11PersonalTeam} durationInFrames={F_REEL11} fps={30} width={1080} height={1920} />
      <Composition id="ReelSub12EnterpriseDepts" component={ReelSub12EnterpriseDepts} durationInFrames={F_REEL12} fps={30} width={1080} height={1920} />
      <Composition id="ReelSub13MeetingSecretary" component={ReelSub13MeetingSecretary} durationInFrames={F_REEL13} fps={30} width={1080} height={1920} />
      <Composition id="ReelSub14CustomHandover" component={ReelSub14CustomHandover} durationInFrames={F_REEL14} fps={30} width={1080} height={1920} />
    </>
  );
};
"""
    (SRC_DIR / "Root.tsx").write_text(root_tsx, encoding="utf-8")


def build_reels_qa_grid(mp4_paths: list[Path], out_grid: Path) -> None:
    """Trích xuất 3 khung hình (t=2.5s, 12s, 25s) cho mỗi Video Reel tạo QA Grid 4×3 để kiểm tra bằng mắt."""
    import tempfile
    cols, rows = 3, 4
    cw, ch = 270, 480
    canvas = Image.new("RGB", (cols * cw, rows * ch), (8, 12, 22))
    with tempfile.TemporaryDirectory(dir=str(OUT_DIR)) as tmpd:
        for r_idx, mp4 in enumerate(mp4_paths[:4]):
            for c_idx, ts in enumerate(("2.5", "12.0", "24.0")):
                jpg = Path(tmpd) / f"r{r_idx}_c{c_idx}.jpg"
                subprocess.run(
                    [FFMPEG_EXE, "-y", "-ss", ts, "-i", str(mp4), "-frames:v", "1", "-q:v", "2", str(jpg)],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                if jpg.exists():
                    with Image.open(jpg) as im:
                        thumb = im.convert("RGB").resize((cw - 8, ch - 8), Image.Resampling.LANCZOS)
                        canvas.paste(thumb, (c_idx * cw + 4, r_idx * ch + 4))
    canvas.save(out_grid, format="JPEG", quality=92, optimize=True)


def step_tsx_bundle_and_render() -> list[dict]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    write_bespoke_scenes_all_4_reels()
    for reel in FOUR_REELS_SPEC:
        tot = _write_reel_audio_and_index(reel)
        print(f"  ✔ Đã ghi TSX & audioData cho `{reel['comp_id']}` ({tot} frames = {round(tot/30, 1)}s)", flush=True)
    update_root_tsx()

    ok_zc, msg_zc = verify_zero_clone_tsx(SRC_DIR)
    print(("🛡️ " if ok_zc else "❌ ") + msg_zc, flush=True)
    if not ok_zc:
        sys.exit(1)

    import os
    remotion_tmp = REMOTION_DIR / ".tmp_remotion"
    remotion_tmp.mkdir(parents=True, exist_ok=True)
    sub_env = os.environ.copy()
    sub_env["TEMP"] = str(remotion_tmp)
    sub_env["TMP"] = str(remotion_tmp)

    cli_js = str(REMOTION_DIR / "node_modules" / "@remotion" / "cli" / "remotion-cli.js")
    print("📦 Đang đóng gói Bundle Remotion (`build-subagent-nov11`)...", flush=True)
    b_res = subprocess.run(
        [NODE_EXE, cli_js, "bundle", "src/index.ts", "--out-dir", str(BUNDLE_DIR)],
        cwd=str(REMOTION_DIR),
        env=sub_env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore",
    )
    if b_res.returncode != 0:
        print("❌ Lỗi Bundle Remotion:\n" + (b_res.stderr or b_res.stdout)[-1200:], flush=True)
        sys.exit(1)
    print("✅ Bundle Remotion hoàn tất!", flush=True)

    mp4_paths = []
    manifest_items = []
    for idx, reel in enumerate(FOUR_REELS_SPEC, 1):
        cid = reel["comp_id"]
        mp4_path = OUT_DIR / f"subagent_golden_{idx:02d}_{cid}.mp4"
        t0 = time.time()
        print(f"🎬 [{idx}/4] Đang render `{cid}` -> {mp4_path.name} ...", flush=True)
        r_proc = subprocess.run(
            [
                NODE_EXE,
                cli_js,
                "render",
                str(BUNDLE_DIR),
                cid,
                str(mp4_path),
                "--concurrency=4",
                "--crf=23",
                "--gl=angle",
                "--enable-multiprocess-on-linux",
                "--overwrite",
            ],
            cwd=str(REMOTION_DIR),
            env=sub_env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore",
        )
        if r_proc.returncode != 0 or not mp4_path.exists():
            # Retry without extra flags if needed
            r_proc = subprocess.run(
                [NODE_EXE, cli_js, "render", str(BUNDLE_DIR), cid, str(mp4_path), "--concurrency=2", "--crf=23", "--overwrite"],
                cwd=str(REMOTION_DIR),
                env=sub_env,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="ignore",
            )
        if r_proc.returncode != 0 or not mp4_path.exists():
            print(f"❌ Lỗi render `{cid}`:\n{(r_proc.stderr or r_proc.stdout)[-1200:]}", flush=True)
            sys.exit(1)

        elapsed = round(time.time() - t0, 1)
        mb = round(mp4_path.stat().st_size / (1024 * 1024), 2)
        ok_b, msg_b = verify_video_slide_brandkit_compliance(mp4_path)
        print(f"  ✔ [{idx}/4] {mp4_path.name} ({mb} MB in {elapsed}s) | 🛡️ {msg_b}", flush=True)
        if not ok_b:
            sys.exit(1)

        mp4_paths.append(mp4_path)
        manifest_items.append({
            "index": idx,
            "comp_id": cid,
            "schedule_vn": reel["schedule_vn"],
            "keyword": reel["keyword"],
            "title": reel["title"],
            "caption": reel["caption"],
            "mp4_path": str(mp4_path),
        })

    build_reels_qa_grid(mp4_paths, QA_GRID_PATH)
    MANIFEST_PATH.write_text(json.dumps(manifest_items, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"🖼️ Đã xuất bảng QA Grid 4 Video Reels tại: {QA_GRID_PATH}", flush=True)
    return manifest_items


def step_publish_reels() -> None:
    from fix_and_publish_21_reels_now import (
        get_ai_players_credentials,
        parse_vn_schedule_time,
        upload_video_to_meta,
        post_comment_on_video,
    )
    items = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    page_id, page_token, page_name = get_ai_players_credentials()
    print(f"🔑 Đã kết nối Fanpage: {page_name} ({page_id})", flush=True)

    for item in items:
        mp4_path = Path(item["mp4_path"])
        ok_fresh, reason = verify_fresh_content(page_id, mp4_path, item["caption"], item["title"])
        if not ok_fresh:
            print(f"🛑 [Zero-Repost] Chặn `{item['comp_id']}`: {reason}", flush=True)
            item["status"] = "BLOCKED_ZERO_REPOST"
            item["error"] = reason
            continue

        sched_ts = parse_vn_schedule_time(item["schedule_vn"])
        now_ts = int(time.time())
        if sched_ts <= now_ts + 900:
            sched_ts = now_ts + 1200

        pinned_text = (
            f"🚀 [ĐẶT LỊCH XÂY DỰNG ĐỘI NGŨ SUBAGENT CÁ NHÂN & DOANH NGHIỆP TRỌN GÓI — MÃ: {item['keyword']}]\n"
            f"1️⃣ Đăng ký Khảo sát & Thiết kế Đội ngũ Subagent may đo 1:1: Nhắn trực tiếp vào Fanpage hoặc vào Nhóm Zalo VIP bên dưới để đội ngũ Kiến trúc sư AI Players tư vấn trực tiếp.\n"
            f"2️⃣ Tải miễn phí Bộ Khung 10 Subagent (.MD) & Xem Demo tại Nhóm Zalo Cộng Đồng VIP:\n"
            f"🔗 {ZALO_VIP_URL}"
        )
        print(f"☁️ Đang tải lên & hẹn giờ Video Reel `{item['comp_id']}` ({item['schedule_vn']})...", flush=True)
        up = upload_video_to_meta(page_id, page_token, mp4_path, item["title"], item["caption"], published=False, schedule_ts=sched_ts)
        if "error" in up:
            item["status"] = "ERROR"
            item["error"] = up["error"]
            print(f"❌ Lỗi upload `{item['comp_id']}`: {up['error']}", flush=True)
            continue

        vid = up["video_id"]
        pid = up["post_id"]
        cmt = post_comment_on_video(page_id, vid, pid, page_token, pinned_text)
        cmt_id = cmt.get("id", "")
        record_published_content(page_id, mp4_path, item["caption"], post_id=str(pid or vid))
        item["status"] = "SCHEDULED"
        item["fb_video_id"] = vid
        item["fb_post_id"] = pid
        item["fb_comment_id"] = cmt_id
        MANIFEST_PATH.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"✅ [{item['comp_id']}] SCHEDULED ({item['schedule_vn']}) -> video_id={vid} | cmt_id={cmt_id}", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--step", choices=["audio", "render", "publish", "all"], default="render")
    args = parser.parse_args()

    if args.step in ("audio", "all"):
        step_generate_audio()
    if args.step in ("render", "all"):
        step_tsx_bundle_and_render()
    if args.step in ("publish", "all"):
        step_publish_reels()


if __name__ == "__main__":
    main()

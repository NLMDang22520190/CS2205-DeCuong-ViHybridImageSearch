import os, subprocess
OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
BLUE = "#4285F4"; TEAL = "#1A56C4"; ORG = "#E8710A"; INK = "#1F2937"; MUT = "#6B7280"; LIGHT = "#EAF1FE"; LINE = "#C9D6E8"
FONT = "font-family:'Roboto','Segoe UI',Arial,sans-serif"


def box(x, y, w, h, t, fill="#fff", stroke=BLUE, fs=26, col=INK, bold=True, sw=3, rx=14):
    lines = t.split("\n"); n = len(lines)
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    for i, l in enumerate(lines):
        yy = y + h / 2 + (i - (n - 1) / 2) * (fs * 1.25) + fs * 0.35
        out += f'<text x="{x + w / 2}" y="{yy}" text-anchor="middle" font-size="{fs}" fill="{col}" font-weight="{700 if bold else 400}">{l}</text>'
    return out


def arrow(x1, y1, x2, y2, col=MUT):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2 - 12}" y2="{y2}" stroke="{col}" stroke-width="4"/>'
            f'<polygon points="{x2},{y2} {x2 - 16},{y2 - 9} {x2 - 16},{y2 + 9}" fill="{col}"/>')


def tiles(x, y, n=6, cols=3, s=64, gap=10):
    o = ""
    for i in range(n):
        cx = x + (i % cols) * (s + gap); cy = y + (i // cols) * (s + gap)
        o += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" rx="8" fill="#D6E6FA" stroke="{LINE}" stroke-width="2"/>'
        o += (f'<polygon points="{cx + 10},{cy + s - 12} {cx + 26},{cy + s - 34} {cx + 38},{cy + s - 20} {cx + 46},{cy + s - 28} {cx + s - 10},{cy + s - 12}" fill="{BLUE}" opacity=".35"/>'
              f'<circle cx="{cx + s - 20}" cy="{cy + 18}" r="7" fill="{ORG}" opacity=".6"/>')
        o += f'<text x="{cx + 8}" y="{cy + 16}" font-size="14" fill="{MUT}" font-weight="700">{i + 1}</text>'
    return o


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="{FONT}"><rect width="{w}" height="{h}" fill="#fff"/>{body}</svg>'


def title(t):
    return f'<text x="20" y="40" font-size="30" font-weight="700" fill="{TEAL}">{t}</text>'


# 1 search
b = title("A. Tìm kiếm ảnh bằng truy vấn tiếng Việt")
b += box(20, 120, 300, 330, "Truy vấn\nngắn, có dấu\nhoặc không dấu\n+ bản tiếng Anh", LIGHT, TEAL, 26)
b += arrow(325, 285, 400, 285)
cfg = [("S1  BM25 trên thẻ", BLUE), ("S2  Embedding đa ngữ", BLUE), ("S3  Dịch rồi tìm", BLUE), ("S4  Lai: RRF, tuyến tính", ORG)]
for i, (t, c) in enumerate(cfg):
    b += box(410, 80 + i * 105, 480, 90, t, "#fff", c, 26)
    b += f'<line x1="890" y1="{125 + i * 105}" x2="960" y2="285" stroke="{MUT}" stroke-width="3"/>'
b += arrow(955, 285, 1000, 285)
b += (f'<rect x="1010" y="150" width="270" height="270" rx="14" fill="{LIGHT}" stroke="{TEAL}" stroke-width="3"/>'
      f'<text x="1145" y="185" text-anchor="middle" font-size="24" font-weight="700" fill="{INK}">Danh sách xếp hạng</text>' + tiles(1030, 205, 6, 3, 74, 12))
b += arrow(1285, 285, 1330, 285)
b += box(1340, 170, 240, 230, "nDCG@10\nRecall@k\nMRR\nđộ trễ", LIGHT, TEAL, 26)
open(f"{OUT}/fig_search.svg", "w", encoding="utf8").write(svg(1600, 500, b))

# 2 tagging
b = title("B. Gắn thẻ tự động và hàng đợi duyệt")
b += box(20, 100, 300, 250, "Ảnh mới +\ntừ vựng ~200 thẻ\nsong ngữ", LIGHT, TEAL, 26)
b += arrow(325, 225, 390, 225)
b += box(400, 100, 330, 250, "Mô hình gắn thẻ\nzero-shot\n+ điểm tin cậy\n(hiệu chuẩn)", "#fff", BLUE, 26)
b += arrow(735, 225, 800, 225)
b += (f'<polygon points="900,95 1000,225 900,355 800,225" fill="#FFF4E5" stroke="{ORG}" stroke-width="3"/>'
      f'<text x="900" y="222" text-anchor="middle" font-size="28" font-weight="700" fill="{INK}">điểm ≥ τ ?</text>'
      f'<text x="900" y="256" text-anchor="middle" font-size="20" fill="{MUT}">τ quét toàn dải</text>')
b += (f'<line x1="1000" y1="225" x2="1070" y2="150" stroke="{MUT}" stroke-width="3"/>'
      f'<line x1="1000" y1="225" x2="1070" y2="300" stroke="{MUT}" stroke-width="3"/>')
b += box(1080, 100, 300, 100, "Có: tự áp dụng thẻ", "#E8F5EE", "#2E8B57", 24)
b += box(1080, 250, 300, 100, "Không: hàng đợi duyệt", "#FFF4E5", ORG, 24)
b += box(1410, 100, 180, 250, "Đo theo\nmỗi τ:\nchính xác,\nđộ phủ,\nkhối lượng\nduyệt", LIGHT, TEAL, 22)
open(f"{OUT}/fig_tag.svg", "w", encoding="utf8").write(svg(1600, 400, b))

# 3 tradeoff (schematic)
b = f'<line x1="110" y1="60" x2="110" y2="440" stroke="{INK}" stroke-width="3"/><line x1="110" y1="440" x2="860" y2="440" stroke="{INK}" stroke-width="3"/>'
for gy in (140, 240, 340):
    b += f'<line x1="110" y1="{gy}" x2="860" y2="{gy}" stroke="#E5E7EB" stroke-width="2"/>'
b += f'<path d="M110 360 C300 340 450 240 620 150 S800 110 860 105" fill="none" stroke="{BLUE}" stroke-width="6"/>'
b += f'<path d="M110 90 C300 100 450 190 620 290 S800 400 860 420" fill="none" stroke="{ORG}" stroke-width="6"/>'
b += (f'<line x1="520" y1="60" x2="520" y2="440" stroke="{MUT}" stroke-width="3" stroke-dasharray="10 8"/>'
      f'<text x="520" y="50" text-anchor="middle" font-size="22" fill="{INK}" font-weight="700">τ cần chọn</text>')
b += f'<text x="485" y="485" font-size="24" fill="{INK}" text-anchor="middle">Ngưỡng tin cậy τ (thấp → cao)</text>'
b += f'<text transform="translate(50,250) rotate(-90)" font-size="24" fill="{INK}" text-anchor="middle">mức tương đối</text>'
b += (f'<text x="130" y="418" font-size="24" fill="{BLUE}" font-weight="700">Độ chính xác thẻ tự áp dụng</text>'
      f'<text x="130" y="238" font-size="24" fill="{ORG}" font-weight="700">Khối lượng duyệt</text>')
b += f'<text x="485" y="530" font-size="20" fill="{MUT}" text-anchor="middle">Hình minh họa giả định, không phải kết quả thực nghiệm</text>'
open(f"{OUT}/fig_tradeoff.svg", "w", encoding="utf8").write(svg(900, 560, b))

# 4 query variants
b = title("Một truy vấn, ba biến thể")
rows = [("Có dấu", "áo dài đỏ trước chùa"), ("Không dấu", "ao dai do truoc chua"), ("Tiếng Anh", "red ao dai in front of a pagoda")]
for i, (k, v) in enumerate(rows):
    y = 80 + i * 110
    b += box(20, y, 170, 80, k, LIGHT, TEAL, 24) + box(200, y, 560, 80, v, "#fff", BLUE, 26, bold=False)
b += f'<text x="20" y="440" font-size="22" fill="{INK}">Cùng một nhãn đúng, so sánh S1 đến S4</text>'
open(f"{OUT}/fig_query.svg", "w", encoding="utf8").write(svg(780, 470, b))


import time
for n, (w, h) in {"fig_search": (1600, 500), "fig_tag": (1600, 400), "fig_tradeoff": (900, 560), "fig_query": (780, 470)}.items():
    hp = os.path.join(OUT, n + ".html"); png = os.path.join(OUT, n + ".png")
    open(hp, "w").write(f'<html><body style="margin:0"><img src="{n}.svg" style="display:block"></body></html>')
    if os.path.exists(png): os.remove(png)
    subprocess.run([EDGE, "--user-data-dir=" + os.path.join(OUT, "prof_" + n), "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                    f"--window-size={w},{h}", "--screenshot=" + png, "file:///" + hp.replace("\\", "/")], timeout=120, capture_output=True)
    for _ in range(30):
        if os.path.exists(png): break
        time.sleep(1)
    print(n, os.path.exists(png))

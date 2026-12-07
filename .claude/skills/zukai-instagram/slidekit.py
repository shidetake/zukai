"""zukai のインスタ用スライド(1080x1350)を mxfile(.drawio)で書くための小さな部品集。

使い方(投稿フォルダの build.py から):
    import sys; sys.path.insert(0, ".claude/skills/zukai-instagram")
    from slidekit import Slide, PALETTE
    s = Slide("01 全体図")
    s.frame("タイトル", "サブタイトル", page=1, total=5, series="図解｜シリーズ名")
    a = s.node("名前", "1行目<br>2行目", x=60, y=270, w=300, h=160, role="a")
    b = s.node(...)
    s.edge(a, b, role="a", exit=(1, .5), entry=(0, .5))
    s.write("posts/<slug>/01-overview.drawio")
その後、汎用スキル drawio-svg の drawio2svg.mjs で .drawio.svg と PNG にする。
"""
import html
import os

W, H = 1080, 1350
MARGIN = 60
FONT = "Hiragino Sans,Noto Sans JP,IPAGothic,sans-serif"
BG = "#FFFBF5"   # 背景(生成り)
INK = "#1F2937"  # 本文・タイトル
SUB = "#6B7280"  # サブタイトル・フッター

# 役割ごとの色 (塗り, 枠, 文字)。1投稿で使うアクセントは3色まで。
# 投稿ごとに役割名を決めて上書きしてよい(例: PALETTE["lager"] = PALETTE["yellow"])。
PALETTE = {
    "yellow": ("#FEF3C7", "#D97706", "#78350F"),
    "orange": ("#FFEDD5", "#C2410C", "#7C2D12"),
    "brown":  ("#EDE4DA", "#6B4226", "#3B2412"),
    "blue":   ("#DBEAFE", "#2563EB", "#1E3A8A"),
    "green":  ("#DCFCE7", "#16A34A", "#14532D"),
    "purple": ("#EDE9FE", "#7C3AED", "#4C1D95"),
    "note":   ("#F3F4F6", "#9CA3AF", "#374151"),  # 補足・豆知識
}

# 文字サイズ(px)。スマホで読める下限は22。
TITLE, SUBTITLE, SECTION, NAME, BODY, FOOT = 60, 30, 28, 30, 22, 22


class Slide:
    def __init__(self, name):
        self.name, self.cells, self.n = name, [], 0

    def _id(self):
        self.n += 1
        return f"c{self.n}"

    def vertex(self, value, style, x, y, w, h, cid=None):
        cid = cid or self._id()
        self.cells.append(
            f'<mxCell id="{cid}" value="{html.escape(value, quote=True)}" style="{style}" vertex="1" parent="1">'
            f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        return cid

    def text(self, t, x, y, w, h, size=BODY, color=INK, bold=False, align="left"):
        return self.vertex(t, f"text;html=1;whiteSpace=wrap;fillColor=none;strokeColor=none;align={align};"
                              f"verticalAlign=middle;fontFamily={FONT};fontSize={size};fontColor={color};"
                              f"fontStyle={1 if bold else 0};", x, y, w, h)

    def frame(self, title, subtitle, page, total, series):
        """全スライド共通の枠: 背景・タイトル・サブタイトル・下線・フッター(シリーズ名とページ番号)。
        本文に使えるのは y=250〜1240。"""
        self.vertex("", f"rounded=0;whiteSpace=wrap;html=1;fillColor={BG};strokeColor=none;", 0, 0, W, H, "bg")
        self.text(title, MARGIN, 60, W - 2 * MARGIN, 90, TITLE, INK, True)
        self.text(subtitle, MARGIN, 150, W - 2 * MARGIN, 60, SUBTITLE, SUB)
        self.vertex("", f"line;html=1;strokeColor={INK};strokeWidth=3;fillColor=none;", MARGIN, 222, 120, 6)
        self.text(series, MARGIN, 1270, 700, 40, FOOT, SUB)
        self.text(f"{page} / {total}", W - MARGIN - 200, 1270, 200, 40, FOOT, SUB, align="right")

    def section(self, label, y, role="note"):
        """区切り見出し(箱の上に置く小見出し)。高さ50。"""
        return self.text(label, MARGIN, y, W - 2 * MARGIN, 50, SECTION, PALETTE[role][2], True)

    def node(self, name, desc, x, y, w, h, role, strong=False):
        """名前(太字30px)+説明(22px)の角丸の箱。strong=True で濃い塗り・白文字(強調は1枚に1つまで)。"""
        fill, stroke, fc = PALETTE[role]
        if strong:
            fill, fc = stroke, "#FFFFFF"
        val = f'<b style="font-size:{NAME}px">{name}</b>'
        if desc:
            val += f'<br><span style="font-size:{BODY}px">{desc}</span>'
        return self.vertex(val, f"rounded=1;arcSize=12;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};"
                                f"strokeWidth=3;fontColor={fc};fontFamily={FONT};fontSize={BODY};align=center;"
                                f"verticalAlign=middle;spacing=12;", x, y, w, h)

    def edge(self, src, dst, role="note", exit=None, entry=None, points=None, dashed=False):
        """矢印。exit/entry は (x, y) の相対位置(0〜1)。points は曲がり角の絶対座標のリスト。
        枝分かれ(1→多)は points で「バス線」を明示する。自動ルーティングに任せると箱や文字を横切る。"""
        color = PALETTE[role][1] if role != "note" else SUB
        st = (f"edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;endArrow=block;endFill=1;endSize=10;"
              f"strokeColor={color};strokeWidth=3;{'dashed=1;' if dashed else ''}")
        if exit:
            st += f"exitX={exit[0]};exitY={exit[1]};exitDx=0;exitDy=0;"
        if entry:
            st += f"entryX={entry[0]};entryY={entry[1]};entryDx=0;entryDy=0;"
        pts = ""
        if points:
            pts = '<Array as="points">' + "".join(f'<mxPoint x="{px}" y="{py}"/>' for px, py in points) + "</Array>"
        self.cells.append(f'<mxCell id="{self._id()}" style="{st}" edge="1" parent="1" source="{src}" target="{dst}">'
                          f'<mxGeometry relative="1" as="geometry">{pts}</mxGeometry></mxCell>')

    def write(self, path):
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        xml = (f'<mxfile host="Claude"><diagram id="p1" name="{html.escape(self.name, quote=True)}">'
               f'<mxGraphModel grid="1" gridSize="10" page="1" pageWidth="{W}" pageHeight="{H}" background="{BG}">'
               f'<root><mxCell id="0"/><mxCell id="1" parent="0"/>{"".join(self.cells)}</root>'
               f'</mxGraphModel></diagram></mxfile>')
        with open(path, "w", encoding="utf-8") as f:
            f.write(xml)


def columns(n, gap=30):
    """横に n 列並べるときの (xのリスト, 幅)。外周は MARGIN。"""
    w = (W - 2 * MARGIN - gap * (n - 1)) // n
    return [MARGIN + i * (w + gap) for i in range(n)], w


def contact_sheet(pngs, out, cols=2, width=1440):
    """確認用に複数枚のPNGを1枚に並べる(Pillowが必要)。スマホで一覧を見せるとき用。"""
    from PIL import Image
    ims = [Image.open(p) for p in pngs]
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (W * cols, H * rows), "white")
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % cols) * W, (i // cols) * H))
    sheet.resize((width, int(width * H * rows / (W * cols)))).save(out)

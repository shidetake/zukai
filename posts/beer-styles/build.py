"""ビールのスタイルマップ(5枚)を生成する。リポジトリのルートで: python3 posts/beer-styles/build.py"""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "..", "..", ".claude", "skills", "zukai-instagram"))
from slidekit import Slide, PALETTE, INK, columns

# 役割と色: 黄=ラガー、橙=エール、茶=黒ビール、紫=自然発酵、灰=補足
PAL = PALETTE
PAL["lager"], PAL["ale"], PAL["dark"], PAL["wild"] = PAL["yellow"], PAL["orange"], PAL["brown"], PAL["purple"]
OUT = ROOT
T = 5
SER = "図解｜ビールのスタイルマップ"

# 1 cover
s=Slide("01 全体図"); s.frame("ビールのスタイルマップ","まずは「ラガー」と「エール」の2つに分かれる",1,T,SER)
root=s.node("ビール","酵母の種類で大きく分かれる",340,270,400,110,'note')
la=s.node("ラガー","下面発酵<br>（酵母がタンクの底に沈む）<br>10℃前後の低温でじっくり<br><br><b>スッキリ・キレ</b>",60,470,460,330,'lager')
al=s.node("エール","上面発酵<br>（酵母が液面に浮く）<br>20℃前後で短期間<br><br><b>フルーティー・香り豊か</b>",560,470,460,330,'ale')
s.edge(root,la,'note',exit=(0.5,1),entry=(0.5,0)); s.edge(root,al,'note',exit=(0.5,1),entry=(0.5,0))
s.text("例：ピルスナー、ヘレス、ボック",60,810,460,50,24,PAL['lager'][2],align='center')
s.text("例：ペールエール、IPA、スタウト",560,810,460,50,24,PAL['ale'][2],align='center')
s.node("番外：自然発酵","野生の酵母や菌で発酵。酸っぱいビール（ランビックなど）",60,890,960,110,'wild')
s.text("日本の大手ビールの多くは<b>ラガー（ピルスナー系）</b>",60,1030,960,60,28,INK,align='center')
s.text("スワイプして系統をたどる →",60,1150,960,60,30,PAL['ale'][1],True,'center')
s.write(f"{OUT}/01-overview.drawio")

# 2 lager
s=Slide("02 ラガー"); s.frame("ラガーの系統","低温でじっくり。スッキリ系の一族",2,T,SER)
r=s.node("ラガー","下面発酵・低温熟成",60,260,960,90,'lager',True)
C1,C2,BW,BH=130,600,400,115
ys=[390,535,680,825,970,1115]
def row(i): return ys[i]
p=s.node("ピルスナー","1842年チェコ生まれ。<br>黄金色ビールの元祖",C1,row(0),BW,BH,'lager')
g=s.node("ジャーマンピルスナー","よりドライで苦味シャープ",C2,row(0),420,BH,'lager')
a=s.node("アメリカンラガー","米やコーンで軽くゴクゴク",C2,row(1),420,BH,'lager')
h=s.node("ヘレス","ピルスナー人気に対抗して<br>ミュンヘンで。麦の甘み",C2,row(2),420,BH,'lager')
v=s.node("ウィンナーラガー","赤銅色。香ばしいモルト",C1,row(3),BW,BH,'lager')
m=s.node("メルツェン","オクトーバーフェストの<br>定番。コクのある琥珀色",C2,row(3),420,BH,'lager')
b=s.node("ボック","強くて濃厚な<br>ドイツの伝統ラガー",C1,row(4),BW,BH,'lager')
d=s.node("ドッペルボック","ボックをさらに強く。<br>修道士の「液体のパン」",C2,row(4),420,BH,'lager')
k=s.node("デュンケル","ミュンヘン伝統の濃色。<br>パンのような香ばしさ",C1,row(5),BW,BH,'lager')
for n,yy in zip([p,v,b,k],[ys[0],ys[3],ys[4],ys[5]]): s.edge(r,n,'lager',exit=(0.03125,1),entry=(0,0.5),points=[(90,yy+BH/2)])
s.edge(p,g,'lager',exit=(1,0.5),entry=(0,0.5))
for n,yy in [(a,ys[1]),(h,ys[2])]: s.edge(p,n,'lager',exit=(0.5,1),entry=(0,0.5),points=[(330,yy+BH/2)])
s.edge(v,m,'lager',exit=(1,0.5),entry=(0,0.5)); s.edge(b,d,'lager',exit=(1,0.5),entry=(0,0.5))
s.write(f"{OUT}/02-lager.drawio")

# 3 ale: pale ale & IPA
s=Slide("03 エール① IPA"); s.frame("エール① ペールエールとIPA","ホップの香りを追い求めた系統",3,T,SER)
X, W3 = columns(3); H3 = 160
pa=s.node("ペールエール","イギリス生まれ。<br>麦とホップの<br>バランス型",X[0],270,W3,H3,'ale')
ei=s.node("イングリッシュIPA","インド向けに<br>ホップを強めた<br>とされる",X[1],270,W3,H3,'ale')
ai=s.node("アメリカンIPA","柑橘・松の香りと<br>強い苦味<br>（ウエストコースト）",X[2],270,W3,H3,'ale')
apa=s.node("アメリカン<br>ペールエール","アメリカ産ホップで<br>柑橘の香り",X[0],490,W3,H3,'ale')
s.edge(pa,ei,'ale',exit=(1,0.5),entry=(0,0.5)); s.edge(ei,ai,'ale',exit=(1,0.5),entry=(0,0.5)); s.edge(pa,apa,'ale',exit=(0.5,1),entry=(0.5,0))
s.text("アメリカンIPAから<br>さらに枝分かれ",X[1],520,W3+20,100,28,PAL['ale'][2],True,'center')
hz=s.node("ヘイジーIPA","にごり・ジューシー。<br>苦味はおだやか",X[0],740,W3,H3,'ale',True)
di=s.node("ダブルIPA","ホップも<br>アルコールも増量",X[1],740,W3,H3,'ale')
se=s.node("セッションIPA","アルコール低めで<br>香りはIPA",X[2],740,W3,H3,'ale')
for n,cx in [(hz,210),(di,540)]: s.edge(ai,n,'ale',exit=(0.5,1),entry=(0.5,0),points=[(870,700),(cx,700)])
s.edge(ai,se,'ale',exit=(0.5,1),entry=(0.5,0))
ms=s.node("ミルクシェイクIPA","乳糖を加えて<br>まろやかで甘い",X[0],990,W3,H3,'ale')
s.edge(hz,ms,'ale',exit=(0.5,1),entry=(0.5,0))
s.node("IPAとは？","India Pale Ale の略。<br>ペールエールの一種",X[1],990,630,H3,'note')
s.write(f"{OUT}/03-ipa.drawio")

# 4 dark & german ale
s=Slide("04 エール② 黒ビールとドイツ"); s.frame("エール② 黒ビールとドイツ","焦がした麦の黒ビールと、小麦や個性派",4,T,SER)
s.text("イギリス・アイルランドの黒ビール",60,250,960,50,28,PAL['dark'][2],True)
po=s.node("ポーター","ロンドンの<br>労働者に人気。<br>ローストの香り",X[0],310,W3,H3,'dark')
st=s.node("スタウト","ポーターの<br>強い版<br>（stout＝強い）",X[1],310,W3,H3,'dark')
im=s.node("インペリアル<br>スタウト","ロシア宮廷向けに<br>濃厚・高アルコール",X[2],310,W3,H3,'dark')
ds=s.node("ドライスタウト","アイルランド流。<br>軽めで苦味ドライ",X[1],530,W3,H3,'dark')
s.edge(po,st,'dark',exit=(1,0.5),entry=(0,0.5)); s.edge(st,im,'dark',exit=(1,0.5),entry=(0,0.5)); s.edge(st,ds,'dark',exit=(0.5,1),entry=(0.5,0))
s.text("ドイツのエール",60,750,960,50,28,PAL['ale'][2],True)
wz=s.node("ヴァイツェン","小麦たっぷり。<br>バナナと<br>クローブの香り",X[0],810,W3,H3,'ale')
ko=s.node("ケルシュ","ケルン生まれ。<br>エールなのに<br>スッキリ",X[1],810,W3,H3,'ale')
at=s.node("アルト","デュッセルドルフ。<br>銅色で香ばしい",X[2],810,W3,H3,'ale')
s.node("ケルシュとアルト","エール酵母で発酵させたあと、<br>ラガーのように低温で熟成する",60,1040,960,140,'note')
s.write(f"{OUT}/04-dark-german.drawio")

# 5 belgian & wild
s=Slide("05 ベルギーと自然発酵"); s.frame("エール③ ベルギーと自然発酵","スパイス、修道院、そして酸っぱいビール",5,T,SER)
s.text("ベルギーのエール",60,250,960,50,28,PAL['ale'][2],True)
wh=s.node("ベルジャン<br>ホワイト","コリアンダーと<br>オレンジピール",X[0],310,W3,H3,'ale')
sa=s.node("セゾン","農家の夏向け。<br>ドライでスパイシー",X[1],310,W3,H3,'ale')
ab=s.node("修道院ビール","トラピスト修道院<br>などの伝統",X[2],310,W3,H3,'ale')
du=s.node("ダブル","濃色。ドライ<br>フルーツの甘い香り",X[1],540,W3,H3,'ale')
tr=s.node("トリペル","淡色で強い。<br>華やかな香り",X[2],540,W3,H3,'ale')
s.edge(ab,tr,'ale',exit=(0.5,1),entry=(0.5,0)); s.edge(ab,du,'ale',exit=(0.5,1),entry=(0.5,0),points=[(870,505),(540,505)])
s.text("番外：自然発酵",60,760,960,50,28,PAL['wild'][2],True)
la=s.node("ランビック","ブリュッセル周辺。<br>野生の酵母で<br>発酵。酸っぱい",X[0],860,W3,H3,'wild')
gu=s.node("グーズ","若いものと熟成<br>したものを混ぜる。<br>シャンパン風",X[1],860,W3,H3,'wild')
kr=s.node("クリーク","サクランボを<br>漬け込む",X[2],860,W3,H3,'wild')
s.edge(la,gu,'wild',exit=(1,0.5),entry=(0,0.5))
s.edge(la,kr,'wild',exit=(0.5,0),entry=(0.5,0),points=[(210,830),(870,830)])
s.text("迷ったら、ラガー派はピルスナー、<br>エール派はペールエールから",60,1080,960,120,30,INK,True,'center')
s.write(f"{OUT}/05-belgian-wild.drawio")

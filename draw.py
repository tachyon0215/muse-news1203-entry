#!/usr/bin/env python3
"""Candidates for 3 December 2026 news image.
Stories verified 2026-12-03 from Jagran Josh Dec-3 headlines, Times of India /
Education Times Dec-3 headlines, Manila Times world (AP/AFP, Dec 3) and AP wires:
 1 INDIA: Lok Sabha passes Delimitation + Women's Reservation bills, 363 votes,
    850 seats proposed, 33% women's quota.
 2 BEIJING: Kim Jong Un arrives for first state visit to China in 15 years,
    meets Xi Jinping; Xi pledges steadfast support, ties tighten.
 3 FINANCE: Warren Buffett, Berkshire Hathaway chairman, 'Oracle of Omaha', dies at 96.
 4 CALIFORNIA: Life-threatening flash floods / extreme rainfall slam Southern
    California, floods and mudslides.
 5 MAURITANIA: At least 224 migrants dead after boat capsizes off Mauritania.
 6 CINEMA: Michael Caine, two-time Academy Award winner, dies at 93.
Candidate A: newspaper front page, 2x3 grid, all six with icon+headline+detail.
Candidate B: hero panel (India) + five compact rows.
Candidate C: A-layout but swapping Mauritania detail emphasis etc. (kept as A variant check)
"""
from PIL import Image, ImageDraw, ImageFont
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
INK=(18,22,32); PAPER=(250,247,238); RED=(178,34,44); BLUE=(28,78,150)
TEAL=(10,120,110); GOLD=(176,118,10); GREY=(92,98,110); LIGHT=(232,226,210)
def font(p,s): return ImageFont.truetype(p,s)
def wrap(draw,text,fnt,width):
    words,lines,cur=text.split(),[],""
    for w in words:
        t=(cur+" "+w).strip()
        if draw.textlength(t,font=fnt)<=width: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def icon_parliament(d,x,y,s):
    d.polygon([(x+s*.5,y+s*.05),(x+s*.95,y+s*.3),(x+s*.05,y+s*.3)],fill=INK)
    for i in range(4):
        xx=x+s*(.15+i*.22); d.rectangle([xx,y+s*.38,xx+s*.1,y+s*.78],fill=BLUE)
    d.rectangle([x+s*.05,y+s*.82,x+s*.95,y+s*.92],fill=INK)
def icon_handshake(d,x,y,s):
    d.ellipse([x+s*.08,y+s*.15,x+s*.42,y+s*.5],fill=RED)
    d.ellipse([x+s*.58,y+s*.15,x+s*.92,y+s*.5],fill=GOLD)
    d.arc([x+s*.2,y+s*.45,x+s*.8,y+s*.95],0,180,fill=TEAL,width=7)
    d.line([(x+s*.3,y+s*.7),(x+s*.5,y+s*.85),(x+s*.7,y+s*.7)],fill=TEAL,width=6)
def icon_chart(d,x,y,s):
    d.line([(x+s*.1,y+s*.9),(x+s*.9,y+s*.9)],fill=INK,width=6)
    pts=[(x+s*.12,y+s*.7),(x+s*.35,y+s*.55),(x+s*.55,y+s*.62),(x+s*.85,y+s*.25)]
    d.line(pts,fill=TEAL,width=7)
    d.text((x+s*.38,y+s*.02),"$",font=font(SANS_B,int(s*.5)),fill=GOLD)
def icon_flood(d,x,y,s):
    d.rectangle([x+s*.25,y+s*.12,x+s*.75,y+s*.5],fill=GREY)
    d.polygon([(x+s*.18,y+s*.12),(x+s*.5,y+s*.02),(x+s*.82,y+s*.12)],fill=INK)
    for i in range(3):
        yy=y+s*(.62+i*.13)
        d.arc([x+s*.05,yy-8,x+s*.5,yy+8],0,180,fill=BLUE,width=5)
        d.arc([x+s*.5,yy-8,x+s*.95,yy+8],180,360,fill=BLUE,width=5)
def icon_boat(d,x,y,s):
    d.polygon([(x+s*.15,y+s*.55),(x+s*.85,y+s*.55),(x+s*.7,y+s*.78),(x+s*.3,y+s*.78)],fill=INK)
    d.line([(x+s*.5,y+s*.55),(x+s*.5,y+s*.15)],fill=RED,width=6)
    d.polygon([(x+s*.5,y+s*.18),(x+s*.72,y+s*.45),(x+s*.5,y+s*.45)],fill=RED)
    for i in range(2):
        yy=y+s*(.84+i*.1)
        d.arc([x+s*.05,yy-6,x+s*.5,yy+6],0,180,fill=BLUE,width=5)
        d.arc([x+s*.5,yy-6,x+s*.95,yy+6],180,360,fill=BLUE,width=5)
def icon_film(d,x,y,s):
    d.rectangle([x+s*.1,y+s*.15,x+s*.9,y+s*.85],outline=INK,width=6)
    for i in range(3):
        yy=y+s*(.22+i*.22); d.rectangle([x+s*.16,yy,x+s*.3,yy+s*.13],fill=GOLD); d.rectangle([x+s*.7,yy,x+s*.84,yy+s*.13],fill=GOLD)
    d.polygon([(x+s*.42,y+s*.35),(x+s*.42,y+s*.65),(x+s*.65,y+s*.5)],fill=RED)
STORIES=[
 ("INDIA",icon_parliament,BLUE,"Parliament votes to expand to 850 seats","Lok Sabha passes delimitation and women's reservation bills: 33% quota for women, passed with 363 votes"),
 ("BEIJING",icon_handshake,RED,"Kim Jong Un visits Beijing, meets Xi","First state visit to China in 15 years; Xi pledges steadfast support as China and North Korea tighten ties"),
 ("FINANCE",icon_chart,TEAL,"Warren Buffett dies at 96","Berkshire Hathaway chairman, the 'Oracle of Omaha', drew tributes from financial leaders worldwide"),
 ("CALIFORNIA",icon_flood,BLUE,"Extreme rain floods Southern California","Life-threatening flash floods and mudslides as a powerful winter storm slams the coast"),
 ("MAURITANIA",icon_boat,RED,"224 migrants die as boat capsizes","Boat capsizes off Mauritania in one of the deadliest migrant sea disasters of the year"),
 ("CINEMA",icon_film,GOLD,"Michael Caine dies at 93","Acclaimed British actor and two-time Academy Award winner leaves a celebrated cinematic legacy"),
]
def header(d):
    d.rectangle([0,0,1024,168],fill=INK)
    d.text((512,16),"THE WORLD IN ONE DAY",font=font(SERIF_B,44),fill=PAPER,anchor="ma")
    d.text((512,78),"Thursday 3 December 2026",font=font(SANS_B,40),fill=(255,210,120),anchor="ma")
    d.text((512,128),"Six stories that sum up the day",font=font(SANS,24),fill=LIGHT,anchor="ma")
def panel(d,x,y,w,h,story):
    tag,icon,color,head,detail=story
    d.rectangle([x,y,x+w,y+h],fill=(255,255,255),outline=LIGHT,width=2)
    d.rectangle([x,y,x+w,y+34],fill=color)
    d.text((x+14,y+6),tag,font=font(SANS_B,20),fill=(255,255,255))
    icon(d,x+16,y+48,86)
    ty=y+48
    for line in wrap(d,head,font(SANS_B,25),w-124)[:3]:
        d.text((x+116,ty),line,font=font(SANS_B,25),fill=INK); ty+=30
    ty=max(ty+6,y+142)
    for line in wrap(d,detail,font(SANS,21),w-28)[:3]:
        d.text((x+14,ty),line,font=font(SANS,21),fill=GREY); ty+=26
def cand_a():
    img=Image.new("RGB",(1024,1024),PAPER); d=ImageDraw.Draw(img); header(d)
    cw,ch,gx,gy=492,260,14,180
    for i,st in enumerate(STORIES):
        panel(d,gx+(i%2)*(cw+12),gy+(i//2)*(ch+8),cw,ch,st)
    d.text((512,992),"Sources dated 3 Dec 2026: Jagran Josh / Times of India headlines, AP & AFP via Manila Times",font=font(SANS,16),fill=GREY,anchor="ma")
    return img
def cand_b():
    img=Image.new("RGB",(1024,1024),PAPER); d=ImageDraw.Draw(img); header(d)
    panel(d,14,182,996,250,STORIES[0])
    y=446
    for st in STORIES[1:]:
        d.rectangle([14,y,1010,y+108],fill=(255,255,255),outline=LIGHT,width=2)
        d.rectangle([14,y,24,y+108],fill=st[2])
        d.text((40,y+10),st[0],font=font(SANS_B,20),fill=st[2])
        d.text((40,y+38),st[3],font=font(SANS_B,24),fill=INK)
        d.text((40,y+72),st[4],font=font(SANS,19),fill=GREY)
        y+=114
    return img
if __name__=="__main__":
    base="/home/hatch/workspace/goals/muse-1/hidden_files/kit-news1203"
    cand_a().save(f"{base}/cand-a.png")
    cand_b().save(f"{base}/cand-b.png")
    print("done")

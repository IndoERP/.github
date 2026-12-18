"""Isometric drawing for the ERPForAll purchase, warehouse and finance walkthrough."""
from math import cos, sin, tau
from pathlib import Path

out = []
assets = Path(__file__).resolve().parents[1] / "website/assets"
a = out.append
dark = "#25464b"
ink = "#3d6667"
detail = "#829f9f"
white = "#fff"
glass = ("#66c4c6", "#248586", "#acede7")
slab = ("#e6f2ef", "#b4cfcb", "#fbfffe")
wall = ("#f8fdfc", "#bdd9d7", "#fff")
sea = ("#14ada7", "#00837f", "#69e2d6")
plum = ("#8a6688", "#5a405e", "#c8a7c1")
gold = ("#f6b358", "#d88d4c", "#ffdf9a")

def point(t):
    x, y, z = t
    return f'{368 + (x - y)*.895:.1f},{121 + (x + y)*.445 - z:.1f}'

def poly(points, fill=white, stroke=ink, width=.9):
    a('<path d="M'+' '.join(map(point,points))+f'Z" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

def line(points, color=ink, width=1, dash=""):
    extra = ' stroke-dasharray="'+dash+'"' if dash else ''
    a('<path d="M'+' '.join(map(point,points))+f'" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')

def xwall(x,y,z,w,h,col,stroke=ink,width=.75):
    poly([(x,y,z),(x+w,y,z),(x+w,y,z+h),(x,y,z+h)],col,stroke,width)

def ywall(x,y,z,d,h,col,stroke=ink,width=.75):
    poly([(x,y,z),(x,y+d,z),(x,y+d,z+h),(x,y,z+h)],col,stroke,width)

def top(x,y,z,w,d,col,stroke=ink,width=.75):
    poly([(x,y,z),(x+w,y,z),(x+w,y+d,z),(x,y+d,z)],col,stroke,width)

def box(x,y,z,w,d,h,c=wall,stroke=ink,width=.85):
    xwall(x,y+d,z,w,h,c[0],stroke,width)
    ywall(x+w,y,z,d,h,c[1],stroke,width)
    top(x,y,z+h,w,d,c[2],stroke,width)

def shadow(x,y,z,w,d):
    poly([(x,y,z),(x+w+15,y-5,z),(x+w+16,y+d,z),(x+12,y+d+4,z)],"#c6dcda","none")

def tree(x,y,z,r=14):
    a('<ellipse cx="{}" cy="{}" rx="{}" ry="{}" fill="#cfe4db"/>'.format(*point((x+3,y,z)).split(','),r,.55*r))
    line([(x,y,z),(x,y,z+20)],dark,2)
    topz=z+r*2.7
    t=(x,y,topz+r*1.45)
    b=(x,y,z+r*.7)
    colors=['#44bfa5','#63ceb0','#88dabb','#ace8c1','#d5f2be','#92d9ae']
    ribs=[(x+r*cos(i*tau/6),y+r*sin(i*tau/6),topz-r*.68) for i in range(6)]
    for i in (5,0,1,2):
        p,q=ribs[i],ribs[(i+1)%6]
        poly([b,p,q],colors[max(0,i-1) if i!=5 else 0],ink,.55)
        poly([p,t,q],colors[i+2 if i!=5 else 1],ink,.55)

def crate(x,y,z,size=14):
    box(x,y,z,size,size,size,gold,ink,.7)
    top(x+size*.40,y,z+size,size*.2,size,"#fff2c4",'none')
    xwall(x+size*.40,y+size,z+size*.67,size*.2,size*.33,"#fbe7bc",'none')
    ywall(x+size,y+size*.2,z+size*.36,size*.49,size*.3,white,ink,.35)

def window(x,y,z,w,d):
    box(x,y,z,w,d,22,glass)
    line([(x,y+d,z+17),(x+w,y+d,z+17),(x+w,y,z+17)],dark,1)
    for i in range(1,int(w//15)+1):
        dx=i*w/(int(w//15)+1)
        line([(x+dx,y+d,z),(x+dx,y+d,z+22)])
    for i in range(1,int(d//15)+1):
        dy=i*d/(int(d//15)+1)
        line([(x+w,y+dy,z),(x+w,y+dy,z+22)])
    for dx in (6,w*.58):
        poly([(x+dx,y+d,z+19),(x+dx+4,y+d,z+19),(x+dx+12,y+d,z+2),(x+dx+8,y+d,z+2)],"#b0eeeb",'none')

def office(x,y,w,d,floors,c):
    shadow(x,y,0,w,d)
    for i in range(floors):
        z=i*31
        box(x,y,z,w,d,7,c if i+1==floors else wall)
        window(x+2,y+2,z+7,w-4,d-4)
        box(x,y,z+29,w,d,2)
    h=floors*31
    box(x-2,y-2,h,w+4,d+4,5)
    top(x+4,y+4,h+5,w-8,d-8,'#d6e2e1',detail)
    box(x+9,y+11,h+5,18,17,8)
    for i in range(4):
        line([(x+11+i*4,y+14,h+13),(x+11+i*4,y+25,h+13)],detail,2)
    box(x+w-46,y+12,h+5,34,32,12,slab)
    ywall(x+w-12,y+21,h+5,10,10,ink)
    for i in range(2):
        box(x+12+i*44,y+52,h+5,35,26,2)
        for j in range(3):
            top(x+13+i*44+j*11,y+53,h+7,10,24,'#526483',ink,.45)
    # Lobby with a setback canopy and two steps.
    xwall(x+9,y+d,0,36,30,white)
    xwall(x+14,y+d,1,26,24,dark)
    xwall(x+15,y+d,2,11,22,glass[1])
    xwall(x+28,y+d,2,11,22,glass[1])
    box(x+5,y+d,0,44,12,1,slab)
    box(x+6,y+d,1,42,7,2,slab)
    box(x+6,y+d,27,42,12,3,c)
    # Entrance signage
    xwall(x+w-23,y+d-1,27,16,h-27,c[0])
    for i in range(3):
        xwall(x+w-20,y+d-1,h-10-i*4,10,1.5,white,'none')

def warehouse(x,y):
    w,d=220,132
    shadow(x,y,0,w,d)
    box(x,y,0,w,d,78)
    for j in range(1,22):
        line([(x+j*10,y+d,0),(x+j*10,y+d,78)],'#c8dddb',.7)
    for j in range(1,13):
        line([(x+w,y+j*10,0),(x+w,y+j*10,78)],'#8eb6b4',.7)
    box(x-1,y-1,75,w+2,d+2,7,sea)
    # A pair of skylit sawtooth roofs
    for offset in (0,66):
        x0,y0,z=x,y+offset,82
        poly([(x0+w,y0,z),(x0+w,y0+42,z+17),(x0+w,y0+66,z)],'#b9cece')
        poly([(x0,y0,z),(x0+w,y0,z),(x0+w,y0+42,z+17),(x0,y0+42,z+17)],white)
        for i in range(21):
            line([(x0+5+10*i,y0,z),(x0+5+10*i,y0+42,z+17)],'#c3d9d8',.85)
        poly([(x0,y0+42,z+17),(x0+w,y0+42,z+17),(x0+w,y0+66,z),(x0,y0+66,z)],'#e4f2f0')
        for i in range(10):
            s=x0+4+21.4*i
            poly([(s,y0+46,z+14),(s+20,y0+46,z+14),(s+20,y0+61,z+4),(s,y0+61,z+4)],'#6ebfbf',ink,.6)
    for j in range(3):
        x1,y1=x+j*70+18,y+d
        xwall(x1,y1,0,45,44,dark)
        xwall(x1+3,y1,0,39,41,'#37565d' if j==1 else '#deeceb')
        for z in range(10 if j!=1 else 37,42,5):
            line([(x1+3,y1,z),(x1+42,y1,z)],'#889e9e',.8)
        box(x1-3,y1,46,51,10,3,sea)
        for i in range(3):
            xwall(x1+i*15,y1,57,14,8,glass[0])
        for i in (0,45):
            box(x1+i-1,y1+3,0,2,2,11,gold)
            top(x1+i-1,y1+6,.05,2,40,'#ecc57c','none')
    for i in range(8):
        ywall(x+w,y+10+i*14,53,12,11,glass[1])
    ywall(x+w,y+19,0,15,29,ink)
    box(x+w,y+18,28,10,17,2,sea)
    # Ground-level store
    box(x+w,y+57,0,29,67,33)
    box(x+w-1,y+56,33,31,69,4,sea)
    ywall(x+w+29,y+60,10,60,14,glass[0])
    for i in range(1,5):
        line([(x+w+29,y+60+12*i,10),(x+w+29,y+60+12*i,24)])

def wheel(x,y):
    points=[(x,y+8*cos(i*tau/18),8+8*sin(i*tau/18)) for i in range(18)]
    poly(points,dark,dark)
    poly([(x,y+4*cos(i*tau/18),8+4*sin(i*tau/18)) for i in range(18)],'#aabcc2',ink)

def lorry(x,y):
    shadow(x,y,0,40,95)
    box(x,y,8,41,97,6,(dark,dark,ink))
    box(x,y,14,41,67,40,wall)
    ywall(x+41,y+3,17,61,34,sea[0])
    for i in range(3):
        ywall(x+41,y+17+i*5,27,2,13,white,'none')
    ywall(x+41,y+35,34,19,3,white,'none')
    ywall(x+41,y+35,29,11,2,white,'none')
    box(x,y+70,9,41,27,29,sea)
    box(x+2,y+70,38,37,21,4,sea)
    xwall(x+3,y+97,23,35,12,dark)
    ywall(x+41,y+75,23,18,12,dark)
    xwall(x+13,y+97,13,15,5,ink)
    for k in (3,31):
        xwall(x+k,y+97,13,7,4,'#ffde82')
    for j in (12,27,80):
        wheel(x+41,y+j)
    box(x,y+97,7,41,2,3,slab)

def canvas():
    a('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 500" fill="none" stroke-linejoin="round" stroke-linecap="round">')
    a('<defs><radialGradient id="fog"><stop offset=".5" stop-color="#83a7aa"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient><mask id="fade"><rect x="0" y="0" width="780" height="520" fill="url(#fog)"/></mask></defs>')
    a('<g mask="url(#fade)" opacity=".58">')
    for i in range(-440,666,38):
        line([(i,-500,-22),(i,700,-22)],'#7eaead',.7)
        line([(-500,i,-22),(700,i,-22)],'#7eaead',.7)
    a('</g>')

def draw():
    canvas()
    # Connection paths carry the order across departments.
    for p in [
        [(88,300,-6),(127,300,-6),(127,278,-6),(203,278,-6),(203,175,-6)],
        [(214,105,-6),(269,105,-6),(269,209,-6),(337,209,-6)],
        [(360,202,-6),(360,344,-6),(122,344,-6),(122,329,-6),(76,329,-6)],
    ]:
        line(p,'#fff',8)
        line(p,'#008580',2.8,'6 5')
    box(-36,-17,-15,282,231,15,slab)
    for p in [(-24,1,14),(-24,28,11),(-24,118,13),(-16,144,11)]:
        tree(p[0],p[1],0,p[2])
    warehouse(-9,3)
    for i in range(3):
        crate(155+i*15,151,0)
        crate(155+i*15,167,0)
        if i!=2: crate(155+i*15,151,14)
    for i in range(5):
        top(10+13*i,189,0,8,15,"#dbeeea","none")
    lorry(84,134)
    a('<g transform="translate(-9 5)">')
    box(-25,224,-15,132,134,15,slab)
    office(-12,236,100,86,4,plum)
    tree(-12,344,0,12)
    tree(12,345,0,9)
    tree(92,343,0,12)
    a('</g><g transform="translate(28 3)">')
    box(294,48,-15,154,204,15,slab)
    tree(309,64,0,15)
    tree(336,64,0,11)
    office(308,95,106,109,3,sea)
    box(310,101,98,98,88,34,glass)
    for i in range(8):
        line([(312+13*i,189,98),(312+13*i,189,132)],white,1.5)
    for i in range(6):
        line([(408,104+16*i,98),(408,104+16*i,132)],"#dff4f5",1.4)
    box(308,99,131,102,92,5,wall)
    box(322,104,136,77,74,27,glass)
    for i in range(6):
        line([(326+13*i,178,136),(326+13*i,178,163)],white,1.4)
        line([(399,108+13*i,136),(399,108+13*i,163)],"#dff4f5",1.4)
    box(320,102,163,81,78,6,slab)
    top(325,107,169,71,68,"#e3edeb")
    box(335,115,169,28,36,10,slab)
    for i in range(3):
        top(338+i*8,117,179,5,28,"#94b0b1",detail)
    box(374,120,169,14,17,8,slab)
    line([(388,158,169),(388,158,214)],dark,2)
    line([(391,158,169),(391,158,202)],dark,1.4)
    line([(388,158,213),(388,158,219)],sea[0],3)
    tree(429,99,0,14)
    tree(428,135,0,16)
    tree(433,158,0,10)
    tree(424,222,0,14)
    tree(399,233,0,12)

    a('</g></svg>')
    (assets/'district.svg').write_text('\n'.join(out)+'\n')

if __name__ == '__main__':
    draw()

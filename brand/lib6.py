import math, base64, asyncio
from playwright.async_api import async_playwright
BR='/home/claude/pxit-repo/brand/'
SP='/tmp/claude-0/s/929468825361/scratchpad/'
def defs(L,u):
    c1,c2=('#0086a6','#4a63ff') if L else ('#3ddcff','#5b8cff')
    v1,v2=('#4a63ff','#8a4dff') if L else ('#5b8cff','#9b6bff')
    bg=('<stop offset="0" stop-color="#f6f4ff"/><stop offset="1" stop-color="#dcdcf5"/>' if L else '<stop offset="0" stop-color="#232366"/><stop offset=".6" stop-color="#14173a"/><stop offset="1" stop-color="#0b0d1c"/>')
    return f'''<defs><linearGradient id="bg{u}" x1="0" y1="0" x2="1" y2="1">{bg}</linearGradient>
<linearGradient id="g{u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<linearGradient id="v{u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{v1}"/><stop offset="1" stop-color="{v2}"/></linearGradient>
<filter id="b{u}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="22"/></filter>
<filter id="bs{u}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="14"/></filter></defs>'''
def wrap(L,u,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{defs(L,u)}<rect width="512" height="512" rx="112" fill="url(#bg{u})"/>{body}<rect x="1.5" y="1.5" width="509" height="509" rx="110.5" fill="none" stroke="#fff" stroke-opacity="{.7 if L else .10}" stroke-width="3"/></svg>'



import os
LV={'1':.55,'1.5':.775,'2':1.0,'3':1.6}
VAR=os.environ.get('LOGO','2')
def shapes(L,u,lv):
    k=LV[lv]; vio=('#8a8cf0','#5a4bd0') if L else ('#7b7fe8','#6a5bc4')
    c1,c2=('#0086a6','#4a63ff') if L else ('#3ddcff','#5b8cff')
    rimc='#ffffff'
    extra=f"""<linearGradient id="vi{u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{vio[0]}"/><stop offset="1" stop-color="{vio[1]}"/></linearGradient>
<filter id="bc{u}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="13"/></filter>
<filter id="r1{u}" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="1.4"/></filter>
<filter id="r5{u}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="sp{u}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="dsq{u}" x="-30%" y="-30%" width="170%" height="180%"><feDropShadow dx="0" dy="{12*k:.1f}" stdDeviation="{12+4*k:.1f}" flood-color="{c1}" flood-opacity="{min(.6,.32*k):.2f}"/></filter>
<linearGradient id="sh{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="{min(.6,.34*k):.2f}"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>
<radialGradient id="cs{u}" cx=".32" cy=".28" r=".7"><stop offset="0" stop-color="#fff" stop-opacity="{min(.5,.26*k):.2f}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<radialGradient id="tw{u}" cx=".9" cy=".95" r=".75"><stop offset="0" stop-color="{'#d86bb0' if L else '#a23f8f'}" stop-opacity="{min(.5,.26*k):.2f}"/><stop offset="1" stop-color="#a23f8f" stop-opacity="0"/></radialGradient>"""
    X,Y,S,R=84,84,252,64
    sq=f'<rect x="{X}" y="{Y}" width="{S}" height="{S}" rx="{R}"'
    body=f'<rect width="640" height="640" x="-60" y="-60" fill="url(#tw{u})" opacity="0" />'
    # square: shadow + body (slightly translucent) + inner glow + rim + sheen + specular
    body+=f'<g filter="url(#dsq{u})">{sq} fill="url(#g{u})" opacity="{1-.06*k:.2f}"/></g>'
    body+=f'<clipPath id="cq{u}">{sq}/></clipPath>'
    body+=f'<g clip-path="url(#cq{u})"><rect x="{X}" y="{Y}" width="{S}" height="{S}" fill="url(#sh{u})"/>'
    body+=f'<rect x="{X+2}" y="{Y+2}" width="{S-4}" height="{S-4}" rx="{R-2}" fill="none" stroke="#fff" stroke-width="{10+4*k:.0f}" stroke-opacity="{min(.5,.2*k):.2f}" filter="url(#r5{u})"/></g>'
    body+=f'<rect x="{X+2.5}" y="{Y+2.5}" width="{S-5}" height="{S-5}" rx="{R-2.5}" fill="none" stroke="{rimc}" stroke-width="3" stroke-opacity="{min(.85,.42*k):.2f}" filter="url(#r1{u})"/>'
    body+=f'<ellipse cx="{X+40}" cy="{Y+26}" rx="{18+3*k:.0f}" ry="{6+1.5*k:.1f}" fill="#fff" opacity="{min(.95,.5*k):.2f}" transform="rotate(-24 {X+40} {Y+26})" filter="url(#sp{u})"/>'
    # lens: square softened inside the circle
    body+=f'<clipPath id="cp{u}"><circle cx="322" cy="332" r="126"/></clipPath><g clip-path="url(#cp{u})"><rect x="{X}" y="{Y}" width="{S}" height="{S}" rx="{R}" fill="url(#g{u})" filter="url(#bs{u})"/></g>'
    # blurred violet circle: soft glass body + upper-left sheen
    body+=f'<circle cx="322" cy="332" r="122" fill="url(#vi{u})" filter="url(#bc{u})" opacity=".88"/>'
    body+=f'<circle cx="322" cy="332" r="116" fill="url(#cs{u})" filter="url(#bs{u})"/>'
    return f'<g transform="translate(-10,-10)">{body}</g>',extra
def J(L,u,lv):
    b,extra=shapes(L,u,lv); w=wrap(L,u,b).replace('</defs>',extra+'</defs>',1)
    # tile warm corner like ONIT
    w=w.replace('<g transform="translate(-10,-10)">',f'<rect width="512" height="512" rx="112" fill="url(#tw{u})"/><g transform="translate(-10,-10)">',1)
    return w
def mark(L,u,lv):
    w=J(L,u,lv); w=w.replace('viewBox="0 0 512 512"','viewBox="52 52 392 392"',1)
    w=re.sub(r'<rect width="512" height="512" rx="112" fill="url\(#bg[^"]*\)"/>','',w,1)
    w=re.sub(r'<rect width="512" height="512" rx="112" fill="url\(#tw[^"]*\)"/>','',w,1)
    return w.split('<rect x="1.5"')[0]+'</svg>'
import re

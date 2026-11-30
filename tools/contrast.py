def lum(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c:c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def cr(a,b):
    la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+0.05)/(lb+0.05)
T={
 'light':dict(bg='#F4F6F8',surface='#FBFCFD',ink='#141A22',muted='#566170',line='#DADFE6',accent='#0B6B63',accent_soft='#E2F0EE',signal='#9C4A1E',crit='#8C3B3B',warn='#7F5E12',ok='#2E6646',sunken='#EBEEF2'),
 'dark':dict(bg='#0D1015',surface='#151920',ink='#E4E8EE',muted='#98A2B0',line='#28303B',accent='#4FC1B2',accent_soft='#11302C',signal='#EE9A6C',crit='#E09A9A',warn='#D6B465',ok='#83C59F',sunken='#1C212A'),
}
import sys
bad=0
for th,t in T.items():
    for fg in ['ink','muted','accent','signal','crit','warn','ok']:
        for bgk in ['bg','surface','accent_soft','sunken']:
            c=cr(t[fg],t[bgk]); flag='' if c>=4.5 else '  <-- FAIL'
            if flag: bad+=1
            print(f"{th:5} {fg:7} on {bgk:11} {c:5.2f}{flag}")
    print(f"{th:5} line vs surface {cr(t['line'],t['surface']):.2f} (non-text, decorative divider)")
    print(f"{th:5} accent vs surface (UI 3:1) {cr(t['accent'],t['surface']):.2f}")
print("FAILS:",bad)

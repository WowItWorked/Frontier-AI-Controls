import importlib.util,sys
spec=importlib.util.spec_from_file_location("c","/home/claude/scripts/contrast.py")
src=open("/home/claude/scripts/contrast.py").read().split("T={")[0]
exec(src)
T={
 'light':dict(bg='#F4F6F8',surface='#FBFCFD',sunken='#EBEEF2',accent_soft='#E2F0EE',accent='#0B6B63',ink='#141A22',
   accent2='#3F5CA8',accent2_soft='#E6EBF7',hero='#0B4F48',hink='#F2F8F7',hmuted='#BCD9D4',htrack='#0F5F57',hatk='#B9C8F7',hdef='#7FE6D5',hline='#2F6E67'),
 'dark':dict(bg='#0D1015',surface='#151920',sunken='#1C212A',accent_soft='#11302C',accent='#4FC1B2',ink='#E4E8EE',
   accent2='#A5B6EE',accent2_soft='#1B2238',hero='#0F2D2A',hink='#E9F2F1',hmuted='#A9C7C2',htrack='#163C38',hatk='#A9BAF0',hdef='#6FD8C7',hline='#2A4D49'),
}
bad=0
def chk(th,a,b,need,t):
    global bad
    c=cr(T[th][a],T[th][b]); f='' if c>=need else ' <-- FAIL'
    if f: bad+=1
    print(f"{th:5} {a:12} on {b:12} {c:5.2f} (need {need}){f}")
for th in T:
    for bgk in ['bg','surface','sunken','accent_soft','accent2_soft']:
        chk(th,'accent2',bgk,4.5,'')
        chk(th,'accent',bgk,4.5,'')
        chk(th,'ink',bgk,4.5,'')
    for fg in ['hink','hmuted','hatk','hdef']:
        chk(th,fg,'hero',4.5,''); chk(th,fg,'htrack',4.5 if fg in('hink','hmuted') else 3,'')
    chk(th,'hero','hink',4.5,'')   # CTA: hero-colored text on light button
print("FAILS",bad)

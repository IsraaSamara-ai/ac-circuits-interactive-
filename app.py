import streamlit as st
import streamlit.components.v1 as components
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="الدارات التفاعلية | إعداد: Israa Youssuf Samara",
    page_icon="⚡", layout="wide", initial_sidebar_state="expanded")

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700;900&display=swap');
*{font-family:'Cairo',sans-serif;direction:rtl;}
.stApp{background:linear-gradient(180deg,#060612,#0c0c24,#0a0a1a);color:#e0e0e0;}
.stSidebar{background:linear-gradient(180deg,#0d0d2b,#12123a);border-left:1px solid #00e5ff22;}
.section-card{background:linear-gradient(135deg,#111133,#0a0a22);border:1px solid #00e5ff18;border-radius:16px;padding:26px;margin:10px 0;box-shadow:0 0 30px #00e5ff08;}
.info-box{background:linear-gradient(135deg,#1a1a40,#0f0f2a);border-right:4px solid #00e5ff;border-radius:10px;padding:16px;margin:12px 0;}
.warn-box{background:linear-gradient(135deg,#2a1a10,#1a0f0a);border-right:4px solid #ff9800;border-radius:10px;padding:16px;margin:12px 0;}
.success-box{background:linear-gradient(135deg,#0a2a1a,#0a1a0f);border-right:4px solid #4caf50;border-radius:10px;padding:16px;margin:12px 0;}
.formula-box{background:#0e0e28;border:1px solid #00e5ff33;border-radius:12px;padding:18px;margin:14px 0;text-align:center;font-size:1.15rem;color:#00e5ff;}
h1,h2,h3{color:#00e5ff!important;text-shadow:0 0 20px #00e5ff33;}
.stSlider label,.stSelectbox label{color:#b0b0d0!important;font-weight:600;}
</style>""", unsafe_allow_html=True)

st.markdown("""<div style="text-align:center;padding:20px 30px;background:linear-gradient(135deg,#0a0a1a,#14143a,#0a0a1a);border-radius:18px;margin-bottom:16px;border:1px solid #00e5ff22;box-shadow:0 4px 40px #00e5ff10;">
<h1 style="color:#00e5ff;font-size:1.9rem;margin:0;">⚡ الدارات التفاعلية — التيار المتردد</h1>
<p style="color:#8888bb;font-size:0.9rem;margin:5px 0 0;">تعلّم مفاهيم التيار المتردد ومعاوقات RLC والمحول الكهربائي بصرياً وتفاعلياً</p>
<p style="color:#ff6baa;font-size:1.1rem;margin:10px 0 0;font-weight:800;">✦ إعداد: Israa Youssuf Samara ✦</p>
</div>""", unsafe_allow_html=True)

def html_ac_vs_dc():
    return """<div style="direction:rtl;text-align:center;font-family:Cairo,sans-serif;">
<canvas id="cd" width="780" height="340" style="border-radius:12px;background:#08081a;border:1px solid #00e5ff15;display:block;margin:0 auto;"></canvas>
<script>
const cv=document.getElementById('cd'),cx=cv.getContext('2d');let t=0;
function draw(){t+=0.025;cx.clearRect(0,0,780,340);
cx.fillStyle='#0a1030';cx.fillRect(0,0,390,340);cx.fillStyle='#100a0a';cx.fillRect(390,0,390,340);
cx.font='bold 16px Cairo';cx.textAlign='center';cx.fillStyle='#00e5ff';cx.fillText('AC',195,25);cx.fillStyle='#ff9800';cx.fillText('DC',585,25);
cx.strokeStyle='#555';cx.lineWidth=2;cx.beginPath();cx.moveTo(450,100);cx.lineTo(720,100);cx.stroke();cx.beginPath();cx.moveTo(450,240);cx.lineTo(720,240);cx.stroke();cx.beginPath();cx.moveTo(450,100);cx.lineTo(450,240);cx.stroke();cx.beginPath();cx.moveTo(720,100);cx.lineTo(720,240);cx.stroke();
cx.strokeStyle='#ffaa33';cx.lineWidth=1.5;cx.beginPath();cx.moveTo(530,100);for(let i=0;i<5;i++)cx.lineTo(540+i*16,100+(i%2===0?-10:10));cx.lineTo(640,100);cx.stroke();
cx.strokeStyle='#ff4444';cx.lineWidth=2;cx.beginPath();cx.moveTo(585,235);cx.lineTo(585,255);cx.stroke();cx.beginPath();cx.moveTo(575,240);cx.lineTo(595,240);cx.stroke();cx.beginPath();cx.moveTo(578,250);cx.lineTo(592,250);cx.stroke();
for(let i=0;i<12;i++){let p=(t*0.8+i/12)%1;let x=450+p*270;if(x<460)x+=270;let y=100+((p*270)%360<180?0:140);cx.beginPath();cx.arc(x,y,4,0,Math.PI*2);cx.fillStyle='#ff9800';cx.fill();cx.shadowColor='#ff9800';cx.shadowBlur=6;cx.beginPath();cx.arc(x,y,4,0,Math.PI*2);cx.fill();cx.shadowBlur=0;}
cx.fillStyle='#ff9800';cx.font='bold 13px Cairo';cx.fillText('constant direction',585,290);
cx.strokeStyle='#555';cx.lineWidth=2;cx.beginPath();cx.moveTo(60,100);cx.lineTo(330,100);cx.stroke();cx.beginPath();cx.moveTo(60,240);cx.lineTo(330,240);cx.stroke();cx.beginPath();cx.moveTo(60,100);cx.lineTo(60,240);cx.stroke();cx.beginPath();cx.moveTo(330,100);cx.lineTo(330,240);cx.stroke();
cx.strokeStyle='#00e5ff';cx.lineWidth=1.5;cx.beginPath();cx.moveTo(140,100);for(let i=0;i<5;i++)cx.lineTo(150+i*16,100+(i%2===0?-10:10));cx.lineTo(250,100);cx.stroke();
cx.beginPath();cx.arc(195,240,18,0,Math.PI*2);cx.strokeStyle='#00e5ff';cx.lineWidth=2;cx.stroke();cx.fillStyle='#00e5ff';cx.font='18px Cairo';cx.fillText('~',195,246);
let phase=Math.sin(t*2);for(let i=0;i<12;i++){let base=0.15+i*0.07;let p=base+phase*0.12;if(p<0)p+=1;if(p>1)p-=1;let x=60+p*270;let y=100+((p*270)%360<180?0:140);cx.beginPath();cx.arc(x,y,4,0,Math.PI*2);cx.fillStyle='#00e5ff';cx.fill();cx.shadowColor='#00e5ff';cx.shadowBlur=6;cx.beginPath();cx.arc(x,y,4,0,Math.PI*2);cx.fill();cx.shadowBlur=0;}
cx.fillStyle='#00e5ff';cx.font='bold 13px Cairo';cx.fillText('oscillating',195,290);
cx.strokeStyle='#00e5ff';cx.lineWidth=1.5;cx.beginPath();for(let x=0;x<380;x++){let v=Math.sin(x/30-t*2)*20;let y=325+v;x===0?cx.moveTo(30+x,y):cx.lineTo(30+x,y);}cx.stroke();cx.strokeStyle='#ff9800';cx.beginPath();cx.moveTo(420,325);cx.lineTo(750,325);cx.stroke();}setInterval(draw,33);</script></div>"""

def html_generator(vmax, freq):
    js = """<canvas id="gn" width="780" height="420" style="border-radius:12px;background:#08081a;border:1px solid #00e5ff15;display:block;margin:0 auto;"></canvas>
<script>
const cv=document.getElementById('gn'),cx=cv.getContext('2d');let t=0;
const vmax=_V_,freq=_F_,omega=2*Math.PI*freq;
function draw(){t+=0.016;cx.clearRect(0,0,780,420);
cx.fillStyle='#334';cx.fillRect(30,80,120,200);cx.fillStyle='#cc3333';cx.font='bold 20px Cairo';cx.textAlign='center';cx.fillText('N',60,180);cx.fillStyle='#3333cc';cx.fillText('S',120,180);
let angle=t*omega*0.02;cx.save();cx.translate(210,180);cx.rotate(angle);cx.strokeStyle='#ffcc00';cx.lineWidth=3;cx.strokeRect(-25,-50,50,100);cx.fillStyle='#ffcc0088';cx.fillRect(-25,-50,50,100);cx.restore();
cx.strokeStyle='#00e5ff';cx.lineWidth=2;cx.beginPath();cx.moveTo(235,155);cx.lineTo(340,155);cx.stroke();cx.beginPath();cx.moveTo(235,205);cx.lineTo(340,205);cx.stroke();
cx.beginPath();cx.arc(370,180,25,0,Math.PI*2);cx.strokeStyle='#44ff44';cx.lineWidth=2;cx.stroke();cx.fillStyle='#0a1a0a';cx.fill();cx.fillStyle='#44ff44';cx.font='bold 14px Cairo';cx.fillText('V',370,185);
let vNow=vmax*Math.sin(omega*t);
cx.strokeStyle='#335577';cx.lineWidth=1;cx.strokeRect(430,30,340,160);cx.fillStyle='#8899aa';cx.font='11px Cairo';cx.textAlign='center';cx.fillText('dv = Vmax sin(wt)',600,22);
cx.strokeStyle='#445566';cx.beginPath();cx.moveTo(430,110);cx.lineTo(770,110);cx.stroke();
cx.beginPath();cx.strokeStyle='#00e5ff';cx.lineWidth=2;for(let px=0;px<340;px++){let tt=t-px/340*2/freq;let v=vmax*Math.sin(omega*tt);let sy=110-v/vmax*55;px===0?cx.moveTo(430+px,sy):cx.lineTo(430+px,sy);}cx.stroke();
let normV=vNow/vmax;cx.beginPath();cx.arc(430,110-normV*55,6,0,Math.PI*2);cx.fillStyle='#ffffff';cx.fill();cx.shadowColor='#fff';cx.shadowBlur=10;cx.beginPath();cx.arc(430,110-normV*55,6,0,Math.PI*2);cx.fill();cx.shadowBlur=0;
cx.fillStyle='#ffcc00';cx.font='bold 14px Cairo';cx.fillText('dv = '+vNow.toFixed(1)+' V',600,205);
let speed=normV*2;for(let i=0;i<6;i++){let base=0.1+i*0.14;let p=base+speed*0.015;if(p<0)p+=1;if(p>1)p-=1;let x=235+p*105;cx.beginPath();cx.arc(x,155,3,0,Math.PI*2);cx.fillStyle='#00e5ff';cx.fill();}
for(let i=0;i<6;i++){let base=0.1+i*0.14;let p=base-speed*0.015;if(p<0)p+=1;if(p>1)p-=1;let x=235+p*105;cx.beginPath();cx.arc(x,205,3,0,Math.PI*2);cx.fillStyle='#00e5ff';cx.fill();}
cx.fillStyle='#111133';cx.strokeStyle='#00e5ff22';cx.lineWidth=1;cx.beginPath();cx.roundRect(430,250,340,155,10);cx.fill();cx.stroke();
cx.fillStyle='#aabbcc';cx.font='12px Cairo';cx.textAlign='right';cx.fillText('Vmax = '+vmax+' V',760,275);cx.fillText('f = '+freq+' Hz',760,295);cx.fillText('w = '+(2*3.14*freq).toFixed(0)+' rad/s',760,315);cx.fillText('T = '+(1000/freq).toFixed(1)+' ms',760,335);
cx.fillStyle='#ffcc00';cx.fillText('dv = Vmax sin(wt)',760,360);cx.fillStyle='#00e5ff';cx.fillText('= '+vmax+' sin('+(2*3.14*freq).toFixed(0)+'t)',760,380);
}setInterval(draw,16);</script>"""
    js = js.replace("_V_", str(vmax)).replace("_F_", str(freq))
    return '<div style="direction:rtl;text-align:center;font-family:Cairo,sans-serif;">' + js + '</div>'

def html_resistor_circuit(vmax, freq, R):
    js = """<canvas id="rc" width="780" height="380" style="border-radius:12px;background:#08081a;border:1px solid #00e5ff15;display:block;margin:0 auto;"></canvas>
<script>
const cv=document.getElementById('rc'),cx=cv.getContext('2d');let t=0;
const vmax=_V_,freq=_F_,R=_R_,omega=2*Math.PI*freq,Imax=vmax/R;
function draw(){t+=0.016;cx.clearRect(0,0,780,380);
let vNow=vmax*Math.sin(omega*t),iNow=Imax*Math.sin(omega*t);
cx.strokeStyle='#00e5ff44';cx.lineWidth=2;cx.beginPath();cx.moveTo(80,80);cx.lineTo(80,300);cx.stroke();cx.beginPath();cx.moveTo(80,80);cx.lineTo(350,80);cx.stroke();cx.beginPath();cx.moveTo(500,80);cx.lineTo(700,80);cx.stroke();cx.beginPath();cx.moveTo(700,80);cx.lineTo(700,300);cx.stroke();cx.beginPath();cx.moveTo(700,300);cx.lineTo(80,300);cx.stroke();
cx.beginPath();cx.arc(80,190,22,0,Math.PI*2);cx.strokeStyle='#00e5ff';cx.lineWidth=2;cx.stroke();cx.fillStyle='#00e5ff';cx.font='20px Cairo';cx.textAlign='center';cx.fillText('~',80,196);
cx.strokeStyle='#ffaa33';cx.lineWidth=2;cx.beginPath();cx.moveTo(350,80);for(let i=0;i<7;i++)cx.lineTo(360+i*18,80+(i%2===0?-12:12));cx.lineTo(490,80);cx.stroke();cx.fillStyle='#ffaa33';cx.font='13px Cairo';cx.fillText('R='+R,420,60);
cx.beginPath();cx.arc(700,190,18,0,Math.PI*2);cx.strokeStyle='#44aa44';cx.lineWidth=2;cx.stroke();cx.fillStyle='#0a1a0a';cx.fill();cx.fillStyle='#44aa44';cx.font='bold 13px Cairo';cx.fillText('A',700,195);
let speed=Math.sin(omega*t);for(let i=0;i<16;i++){let base=i/16;let p=base+speed*0.06;if(p<0)p+=1;if(p>1)p-=1;let x,y;if(p<0.25){x=80+p*4*620;y=80;}else if(p<0.5){x=700;y=80+(p-0.25)*4*220;}else if(p<0.75){x=700-(p-0.5)*4*620;y=300;}else{x=80;y=300-(p-0.75)*4*220;}cx.beginPath();cx.arc(x,y,3.5,0,Math.PI*2);cx.fillStyle=Math.abs(speed)>0.1?'#00e5ff':'#334455';cx.fill();}
cx.strokeStyle='#335577';cx.lineWidth=1;cx.strokeRect(20,330,740,45);cx.beginPath();cx.strokeStyle='#445566';cx.moveTo(20,352);cx.lineTo(760,352);cx.stroke();
cx.beginPath();cx.strokeStyle='#00e5ff';cx.lineWidth=1.5;for(let px=0;px<740;px++){let tt=t-px/740*2/freq;let v=vmax*Math.sin(omega*tt);let sy=352-v/vmax*18;px===0?cx.moveTo(20+px,sy):cx.lineTo(20+px,sy);}cx.stroke();
cx.beginPath();cx.strokeStyle='#ff9800';cx.lineWidth=1.5;for(let px=0;px<740;px++){let tt=t-px/740*2/freq;let ii=Imax*Math.sin(omega*tt);let sy=352-ii/Imax*18;px===0?cx.moveTo(20+px,sy):cx.lineTo(20+px,sy);}cx.stroke();
cx.fillStyle='#ffcc00';cx.font='bold 13px Cairo';cx.textAlign='center';cx.fillText('v='+vNow.toFixed(1)+' V  i='+iNow.toFixed(3)+' A',390,310);
}setInterval(draw,16);</script>"""
    js = js.replace("_V_", str(vmax)).replace("_F_", str(freq)).replace("_R_", str(R))
    return '<div style="direction:rtl;text-align:center;font-family:Cairo,sans-serif;">' + js + '</div>'

def html_rlc_circuit(vmax, freq, R, L, C):
    js = """<canvas id="rlc" width="780" height="440" style="border-radius:12px;background:#08081a;border:1px solid #00e5ff15;display:block;margin:0 auto;"></canvas>
<script>
const cv=document.getElementById('rlc'),cx=cv.getContext('2d');let t=0;
const vmax=_V_,freq=_F_,R=_R_,L=_L_,C=_C_;
const omega=2*Math.PI*freq,XL=omega*L,XC=1/(omega*C);
const Z=Math.sqrt(R*R+(XL-XC)*(XL-XC)),Irms=vmax/(Math.sqrt(2)*Z);
const f0=1/(2*Math.PI*Math.sqrt(L*C)),isResonance=Math.abs(freq-f0)<2;
function draw(){t+=0.016;cx.clearRect(0,0,780,440);
cx.fillStyle=isResonance?'#ff4444':'#00e5ff';cx.font='bold 16px Cairo';cx.textAlign='center';cx.fillText(isResonance?'RESONANCE!':'RLC Series',390,22);
cx.strokeStyle='#00e5ff33';cx.lineWidth=2;cx.beginPath();cx.moveTo(60,80);cx.lineTo(60,260);cx.stroke();cx.beginPath();cx.moveTo(60,80);cx.lineTo(700,80);cx.stroke();cx.beginPath();cx.moveTo(700,80);cx.lineTo(700,260);cx.stroke();cx.beginPath();cx.moveTo(700,260);cx.lineTo(60,260);cx.stroke();
cx.beginPath();cx.arc(60,170,20,0,Math.PI*2);cx.strokeStyle='#00e5ff';cx.lineWidth=2;cx.stroke();cx.fillStyle='#00e5ff';cx.font='18px Cairo';cx.fillText('~',60,176);
cx.strokeStyle='#ffaa33';cx.lineWidth=2;cx.beginPath();cx.moveTo(130,80);for(let i=0;i<5;i++)cx.lineTo(140+i*16,80+(i%2===0?-10:10));cx.lineTo(230,80);cx.stroke();cx.fillStyle='#ffaa33';cx.font='11px Cairo';cx.fillText('R',180,65);
cx.strokeStyle='#ff6644';cx.lineWidth=2;cx.beginPath();cx.moveTo(280,80);for(let i=0;i<4;i++)cx.arc(290+i*22,68,12,Math.PI,0);cx.stroke();cx.fillStyle='#ff6644';cx.font='11px Cairo';cx.fillText('L',320,65);
cx.strokeStyle='#44aaff';cx.lineWidth=3;cx.beginPath();cx.moveTo(440,60);cx.lineTo(440,100);cx.stroke();cx.beginPath();cx.moveTo(460,60);cx.lineTo(460,100);cx.stroke();cx.strokeStyle='#00e5ff33';cx.lineWidth=2;cx.beginPath();cx.moveTo(410,80);cx.lineTo(440,80);cx.stroke();cx.beginPath();cx.moveTo(460,80);cx.lineTo(510,80);cx.stroke();cx.fillStyle='#44aaff';cx.font='11px Cairo';cx.fillText('C',450,65);
let brightness=isResonance?0.9:Math.min(Irms*5,0.8);cx.beginPath();cx.arc(600,80,18,0,Math.PI*2);if(brightness>0.3){cx.fillStyle='rgba(255,230,100,'+brightness+')';cx.fill();cx.shadowColor='#ffdd44';cx.shadowBlur=brightness*40;}cx.beginPath();cx.arc(600,80,18,0,Math.PI*2);cx.strokeStyle='#aa8844';cx.lineWidth=2;cx.stroke();cx.shadowBlur=0;
let phase=Math.sin(omega*t),spd=phase*0.04;for(let i=0;i<20;i++){let base=i/20;let p=base+spd;if(p<0)p+=1;if(p>1)p-=1;let x,y;if(p<0.35){x=60+p/0.35*640;y=80;}else if(p<0.5){x=700;y=80+(p-0.35)/0.15*180;}else if(p<0.85){x=700-(p-0.5)/0.35*640;y=260;}else{x=60;y=260-(p-0.85)/0.15*180;}cx.beginPath();cx.arc(x,y,3,0,Math.PI*2);cx.fillStyle=isResonance?'#ff4444':'#00e5ff';cx.fill();}
cx.fillStyle='#111133';cx.strokeStyle='#00e5ff22';cx.lineWidth=1;cx.beginPath();cx.roundRect(30,290,720,140,10);cx.fill();cx.stroke();cx.font='12px Cairo';cx.textAlign='right';
cx.fillStyle='#ff6644';cx.fillText('XL='+XL.toFixed(1)+' Ohm',740,312);cx.fillStyle='#44aaff';cx.fillText('XC='+XC.toFixed(1)+' Ohm',740,332);cx.fillStyle='#ffcc00';cx.fillText('Z='+Z.toFixed(1)+' Ohm',740,352);cx.fillStyle='#44ff88';cx.fillText('Irms='+Irms.toFixed(4)+' A',740,372);cx.fillStyle=isResonance?'#ff4444':'#889';cx.fillText('f0='+f0.toFixed(1)+' Hz'+(isResonance?' RESONANCE!':''),740,392);
}setInterval(draw,16);</script>"""
    js = js.replace("_V_", str(vmax)).replace("_F_", str(freq)).replace("_R_", str(R)).replace("_L_", str(L)).replace("_C_", str(C))
    return '<div style="direction:rtl;text-align:center;font-family:Cairo,sans-serif;">' + js + '</div>'

def html_transformer(v1, n1, n2, r_load):
    v2 = v1 * n2 / n1
    i2 = v2 / r_load if r_load > 0 else 0
    i1 = i2 * n2 / n1 if n1 > 0 else 0
    nc1 = min(max(n1 // 50, 1), 10)
    nc2 = min(max(n2 // 50, 1), 10)
    js = """<canvas id="tf" width="780" height="480" style="border-radius:12px;background:#08081a;border:1px solid #00e5ff15;display:block;margin:0 auto;"></canvas>
<script>
const cv=document.getElementById('tf'),cx=cv.getContext('2d');let t=0;
const v1=_V1_,n1=_N1_,n2=_N2_,v2=_V2_,i2=_I2_,i1=_I1_,nc1=_NC1_,nc2=_NC2_;
function draw(){t+=0.02;cx.clearRect(0,0,780,480);
cx.fillStyle='#00e5ff';cx.font='bold 16px Cairo';cx.textAlign='center';cx.fillText('Electrical Transformer',390,25);
cx.fillStyle='#334';cx.beginPath();cx.roundRect(280,60,220,300,8);cx.fill();cx.strokeStyle='#556';cx.lineWidth=2;cx.beginPath();cx.roundRect(280,60,220,300,8);cx.stroke();cx.fillStyle='#445';cx.font='11px Cairo';cx.fillText('Iron Core',390,75);
cx.strokeStyle='#ff6644';cx.lineWidth=2.5;for(let i=0;i<nc1;i++){cx.beginPath();cx.arc(310,90+i*28,18,Math.PI*0.5,Math.PI*1.5);cx.stroke();}
cx.fillStyle='#ff6644';cx.font='12px Cairo';cx.fillText('N1='+n1,295,396);
cx.strokeStyle='#44aaff';cx.lineWidth=2.5;for(let i=0;i<nc2;i++){cx.beginPath();cx.arc(470,90+i*28,18,-Math.PI*0.5,Math.PI*0.5);cx.stroke();}
cx.fillStyle='#44aaff';cx.fillText('N2='+n2,485,396);
let phase=Math.sin(t*3);cx.strokeStyle='rgba(255,200,50,'+(0.2+Math.abs(phase)*0.3)+')';cx.lineWidth=1;cx.setLineDash([4,4]);for(let i=0;i<5;i++){let y=100+i*50;cx.beginPath();cx.moveTo(320,y+phase*5);cx.lineTo(460,y-phase*5);cx.stroke();}cx.setLineDash([]);
cx.strokeStyle='#ff664444';cx.lineWidth=2;cx.beginPath();cx.moveTo(100,130);cx.lineTo(100,300);cx.stroke();cx.beginPath();cx.moveTo(100,130);cx.lineTo(260,130);cx.stroke();cx.beginPath();cx.moveTo(100,300);cx.lineTo(260,300);cx.stroke();
cx.beginPath();cx.arc(100,215,22,0,Math.PI*2);cx.strokeStyle='#ff6644';cx.lineWidth=2;cx.stroke();cx.fillStyle='#ff6644';cx.font='20px Cairo';cx.fillText('~',100,221);cx.fillStyle='#ff6644';cx.font='11px Cairo';cx.fillText('V1='+v1,100,250);
let sp=Math.sin(t*4)*0.03;for(let i=0;i<6;i++){let p=0.1+i*0.14+sp;if(p<0)p+=1;if(p>1)p-=1;cx.beginPath();cx.arc(100+p*160,130,3,0,Math.PI*2);cx.fillStyle='#ff6644';cx.fill();}
cx.strokeStyle='#44aaff44';cx.lineWidth=2;cx.beginPath();cx.moveTo(520,130);cx.lineTo(680,130);cx.stroke();cx.beginPath();cx.moveTo(680,130);cx.lineTo(680,300);cx.stroke();cx.beginPath();cx.moveTo(680,300);cx.lineTo(520,300);cx.stroke();
cx.strokeStyle='#ffaa33';cx.lineWidth=2;cx.beginPath();cx.moveTo(560,300);for(let i=0;i<5;i++)cx.lineTo(570+i*16,300+(i%2===0?-10:10));cx.lineTo(660,300);cx.stroke();
for(let i=0;i<6;i++){let p=0.1+i*0.14-sp;if(p<0)p+=1;if(p>1)p-=1;cx.beginPath();cx.arc(520+p*160,130,3,0,Math.PI*2);cx.fillStyle='#44aaff';cx.fill();}
cx.fillStyle='#111133';cx.strokeStyle='#00e5ff22';cx.lineWidth=1;cx.beginPath();cx.roundRect(30,410,720,60,8);cx.fill();cx.stroke();cx.font='12px Cairo';cx.textAlign='right';cx.fillStyle='#ffcc00';cx.fillText('V1/N1 = V2/N2',740,432);cx.fillStyle='#44ff88';cx.fillText('P1 = P2',740,455);
}setInterval(draw,33);</script>"""
    js = js.replace("_V1_", str(v1)).replace("_N1_", str(n1)).replace("_N2_", str(n2)).replace("_V2_", str(round(v2,2))).replace("_I2_", str(round(i2,4))).replace("_I1_", str(round(i1,4))).replace("_NC1_", str(nc1)).replace("_NC2_", str(nc2))
    return '<div style="direction:rtl;text-align:center;font-family:Cairo,sans-serif;">' + js + '</div>'

def plot_ac_voltage(vmax, freq):
    T = 1 / freq; t = np.linspace(0, 2 * T, 500); v = vmax * np.sin(2 * np.pi * freq * t)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=t*1000, y=v, mode='lines', line=dict(color='#00e5ff', width=2.5), name='dv = Vmax sin(wt)'))
    fig.add_hline(y=0, line_dash='dot', line_color='#333355')
    fig.update_layout(title=dict(text='dv = Vmax sin(wt) | Vmax='+str(vmax)+' V, f='+str(freq)+' Hz', font=dict(size=16, color='#00e5ff', family='Cairo')), plot_bgcolor='#0a0a1a', paper_bgcolor='#0a0a1a', xaxis=dict(title='t (ms)', gridcolor='#1a1a3a', titlefont=dict(family='Cairo', color='#aaa')), yaxis=dict(title='dv (V)', gridcolor='#1a1a3a', titlefont=dict(family='Cairo', color='#aaa')), height=350, margin=dict(t=50, b=40, l=50, r=20), font=dict(family='Cairo', color='#aaa'))
    return fig

def plot_power(vmax, R):
    Imax = vmax / R; Irms = Imax / np.sqrt(2); P = Irms**2 * R
    T = 0.02; t = np.linspace(0, 2*T, 500); i = Imax * np.sin(2*np.pi*50*t); p_inst = i**2 * R; p_avg = np.full_like(t, P)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=t*1000, y=i, mode='lines', line=dict(color='#00e5ff', width=2), name='i (A)', yaxis='y'))
    fig.add_trace(go.Scatter(x=t*1000, y=p_inst, mode='lines', line=dict(color='#ff9800', width=2), name='P inst (W)', yaxis='y2'))
    fig.add_trace(go.Scatter(x=t*1000, y=p_avg, mode='lines', line=dict(color='#ff4444', width=2, dash='dash'), name='P avg = '+str(round(P,1))+' W', yaxis='y2'))
    fig.update_layout(title=dict(text='Power in R = '+str(R)+' Ohm', font=dict(size=16, color='#00e5ff', family='Cairo')), plot_bgcolor='#0a0a1a', paper_bgcolor='#0a0a1a', xaxis=dict(title='t (ms)', gridcolor='#1a1a3a', titlefont=dict(family='Cairo', color='#aaa')), yaxis=dict(title='i (A)', gridcolor='#1a1a3a', titlefont=dict(family='Cairo', color='#aaa'), side='right'), yaxis2=dict(title='P (W)', gridcolor='#1a1a3a', titlefont=dict(family='Cairo', color='#aaa'), side='left', overlaying='y'), height=380, margin=dict(t=50, b=40, l=60, r=60), font=dict(family='Cairo', color='#aaa'))
    return fig, P, Irms

def plot_reactance(L, C, R):
    f = np.linspace(1, 500, 500); omega = 2*np.pi*f; XL = omega*L; XC = 1/(omega*C); Z = np.sqrt(R**2 + (XL-XC)**2)
    f0 = 1/(2*np.pi*np.sqrt(L*C))
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=f, y=XL, mode='lines', line=dict(color='#ff6644', width=2), name='XL = wL'))
    fig.add_trace(go.Scatter(x=f, y=XC, mode='lines', line=dict(color='#44aaff', width=2), name='XC = 1/(wC)'))
    fig.add_trace(go.Scatter(x=f, y=Z, mode='lines', line=dict(color='#ffcc00', width=2.5), name='Z'))
    fig.add_vline(x=f0, line_dash='dash', line_color='#ff4444', line_width=2, annotation_text='f0 = '+str(round(f0,1))+' Hz')
    fig.update_layout(title=dict(text='Reactance vs Frequency', font=dict(size=15, color='#00e5ff', family='Cairo')), plot_bgcolor='#0a0a1a', paper_bgcolor='#0a0a1a', xaxis=dict(title='f (Hz)', gridcolor='#1a1a3a', type='log', titlefont=dict(family='Cairo', color='#aaa')), yaxis=dict(title='Ohm', gridcolor='#1a1a3a', titlefont=dict(family='Cairo', color='#aaa')), height=400, margin=dict(t=50, b=40, l=50, r=20), font=dict(family='Cairo', color='#aaa'))
    return fig, f0

def plot_resonance(vrms, R, L, C):
    f = np.linspace(1, 500, 1000); omega = 2*np.pi*f; XL = omega*L; XC = 1/(omega*C); Z = np.sqrt(R**2+(XL-XC)**2); Irms = vrms/Z
    f0 = 1/(2*np.pi*np.sqrt(L*C)); I_max = vrms/R
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=f, y=Irms*1000, mode='lines', line=dict(color='#44ff88', width=2.5), name='Irms (mA)'))
    fig.add_hline(y=I_max*1000, line_dash='dash', line_color='#ff4444', annotation_text='Imax = Vrms/R = '+str(round(I_max*1000,1))+' mA')
    fig.add_vline(x=f0, line_dash='dash', line_color='#ffcc00', line_width=2, annotation_text='f0 = '+str(round(f0,1))+' Hz')
    fig.update_layout(title=dict(text='Resonance Curve', font=dict(size=16, color='#00e5ff', family='Cairo')), plot_bgcolor='#0a0a1a', paper_bgcolor='#0a0a1a', xaxis=dict(title='f (Hz)', gridcolor='#1a1a3a', titlefont=dict(family='Cairo', color='#aaa')), yaxis=dict(title='Irms (mA)', gridcolor='#1a1a3a', titlefont=dict(family='Cairo', color='#aaa')), height=380, margin=dict(t=50, b=40, l=60, r=20), font=dict(family='Cairo', color='#aaa'))
    return fig, f0, I_max

with st.sidebar:
    st.markdown('<div style="text-align:center;padding:12px;margin-bottom:8px;background:linear-gradient(135deg,#1a1a4a,#0a0a2a);border-radius:12px;border:1px solid #00e5ff22;"><p style="color:#ff6baa;font-weight:800;font-size:0.95rem;margin:0;">إعداد: Israa Youssuf Samara</p></div>', unsafe_allow_html=True)
    st.markdown("---")
    page = st.radio("📚", ["المقدمة","AC مقابل DC","فرق الجهد المتردد","مقاومة في دارة AC","القدرة المستهلكة","المعاوقة المحثية XL","المعاوقة المواسعية XC","دارة RLC","المحول الكهربائي"], label_visibility="collapsed")

if page == "المقدمة":
    st.markdown('<div class="section-card"><h2>مرحباً ⚡</h2><p style="line-height:2;color:#bbc;">تعلّم مفاهيم التيار المتردد بصرياً وتفاعلياً. اختر الموضوع من القائمة الجانبية.</p></div>', unsafe_allow_html=True)

elif page == "AC مقابل DC":
    st.markdown('<div class="section-card"><h2>التيار المتردد مقابل المستمر</h2><div class="info-box"><strong style="color:#00e5ff;">AC:</strong> مقداره واتجاهه يتغيران. المصدر: المولّد الكهربائي.</div><div class="warn-box"><strong style="color:#ff9800;">DC:</strong> مقداره واتجاهه ثابتان. المصدر: البطاريات.</div></div>', unsafe_allow_html=True)
    components.html(html_ac_vs_dc(), width=820, height=380)

elif page == "فرق الجهد المتردد":
    st.markdown('<div class="section-card"><h2>فرق الجهد المتردد</h2></div>', unsafe_allow_html=True)
    vmax = st.slider("Vmax (V):", 10, 400, 310, 5)
    freq = st.slider("f (Hz):", 10, 200, 50, 5)
    omega = 2*np.pi*freq; T = 1/freq; Vrms = vmax/np.sqrt(2)
    st.markdown('<div class="formula-box">dv = Vmax sin(wt) = '+str(vmax)+' sin('+str(round(omega))+'t)</div><div class="info-box"><strong>شرح:</strong><br>Vmax = '+str(vmax)+' V (القيمة العظمى)<br>w = '+str(round(omega))+' rad/s (التردد الزاوي)<br>f = '+str(freq)+' Hz (التردد)<br>T = '+str(round(T*1000,2))+' ms (الزمن الدوري)<br>Vrms = Vmax/√2 = '+str(round(Vrms,1))+' V (القيمة الفعّالة)</div>', unsafe_allow_html=True)
    components.html(html_generator(vmax, freq), width=820, height=460)
    st.plotly_chart(plot_ac_voltage(vmax, freq), use_container_width=True)

elif page == "مقاومة في دارة AC":
    st.markdown('<div class="section-card"><h2>مقاومة في دارة تيار متردد</h2></div>', unsafe_allow_html=True)
    vmax = st.slider("Vmax (V):", 10, 400, 100, 5)
    freq = st.slider("f (Hz):", 10, 200, 50, 5)
    R = st.slider("R (Ohm):", 5, 500, 65, 5)
    Imax = vmax/R; Irms = Imax/np.sqrt(2); omega = 2*np.pi*freq
    st.markdown('<div class="formula-box">i = (Vmax/R) sin(wt) = '+str(round(Imax,3))+' sin('+str(round(omega))+'t)</div><div class="info-box"><strong>الحسابات:</strong><br>w = '+str(round(omega))+' rad/s<br>Imax = Vmax/R = '+str(vmax)+'/'+str(R)+' = '+str(round(Imax,3))+' A<br>Irms = Imax/√2 = '+str(round(Irms,3))+' A<br><br><strong style="color:#44ff88;">الجهد والتيار متزامنان (في الطور) في المقاومة!</strong></div>', unsafe_allow_html=True)
    components.html(html_resistor_circuit(vmax, freq, R), width=820, height=420)

elif page == "القدرة المستهلكة":
    st.markdown('<div class="section-card"><h2>القدرة المستهلكة في المقاومة</h2></div>', unsafe_allow_html=True)
    vmax = st.slider("Vmax (V):", 10, 400, 310, 5)
    R = st.slider("R (Ohm):", 5, 500, 40, 5)
    fig, P, Irms = plot_power(vmax, R)
    Imax = vmax/R; Vrms = vmax/np.sqrt(2)
    st.markdown('<div class="formula-box">P = Irms² × R</div><div class="info-box"><strong>خطوة بخطوة:</strong><br>Imax = '+str(vmax)+'/'+str(R)+' = '+str(round(Imax,3))+' A<br>Irms = '+str(round(Imax,3))+'/√2 = '+str(round(Irms,3))+' A<br><strong style="color:#ff4444;">P = ('+str(round(Irms,3))+')² × '+str(R)+' = '+str(round(P,1))+' W</strong><br><br><strong style="color:#44ff88;">نستخدم القيمة الفعّالة لأن القدرة اللحظية تتغير باستمرار.</strong></div>', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True)

elif page == "المعاوقة المحثية XL":
    st.markdown('<div class="section-card"><h2>المعاوقة المحثية XL</h2></div>', unsafe_allow_html=True)
    L = st.slider("L (H):", 0.01, 5.0, 0.5, 0.01)
    freq = st.slider("f (Hz):", 5, 500, 60, 5)
    Vrms = st.slider("Vrms (V):", 1, 300, 150, 1)
    omega = 2*np.pi*freq; XL = omega*L; Irms = Vrms/XL
    st.markdown('<div class="formula-box">XL = wL = '+str(round(omega,1))+' × '+str(L)+' = '+str(round(XL,1))+' Ohm</div><div class="info-box"><strong>الحسابات:</strong><br>w = '+str(round(omega,1))+' rad/s<br>XL = '+str(round(omega,1))+' × '+str(L)+' = <strong>'+str(round(XL,1))+' Ohm</strong><br>Irms = '+str(Vrms)+'/'+str(round(XL,1))+' = '+str(round(Irms,4))+' A</div><div class="warn-box"><strong>⚡ بزيادة f → تزداد XL → يقل التيار</strong><br>المحث يعيق التيار العالي التردد!</div>', unsafe_allow_html=True)
    f_arr = np.linspace(1, 500, 300); xl_arr = 2*np.pi*f_arr*L
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=f_arr, y=xl_arr, mode='lines', line=dict(color='#ff6644', width=2.5), name='XL = wL'))
    fig.add_scatter(x=[freq], y=[XL], mode='markers+text', marker=dict(size=12, color='#fff'), text=['XL='+str(round(XL,1))], textposition='top left', textfont=dict(size=11, color='#ffcc00', family='Cairo'), showlegend=False)
    fig.update_layout(title='XL vs f', plot_bgcolor='#0a0a1a', paper_bgcolor='#0a0a1a', xaxis=dict(title='f (Hz)', gridcolor='#1a1a3a', titlefont=dict(family='Cairo', color='#aaa')), yaxis=dict(title='XL (Ohm)', gridcolor='#1a1a3a', titlefont=dict(family='Cairo', color='#aaa')), height=350, margin=dict(t=45,b=35,l=45,r=20), font=dict(family='Cairo', color='#aaa'))
    st.plotly_chart(fig, use_container_width=True)

elif page == "المعاوقة المواسعية XC":
    st.markdown('<div class="section-card"><h2>المعاوقة المواسعية XC</h2></div>', unsafe_allow_html=True)
    C = st.slider("C (uF):", 1, 200, 10, 1)
    freq = st.slider("f (Hz):", 5, 500, 60, 5)
    Vrms = st.slider("Vrms (V):", 1, 300, 150, 1)
    C_f = C*1e-6; omega = 2*np.pi*freq; XC = 1/(omega*C_f); Irms = Vrms/XC
    st.markdown('<div class="formula-box">XC = 1/(wC) = '+str(round(XL,1))+' Ohm</div><div class="info-box"><strong>الحسابات:</strong><br>C = '+str(C)+' uF = '+str(C_f)+' F<br>XC = 1/('+str(round(omega,1))+' × '+str(C_f)+') = <strong>'+str(round(XC,1))+' Ohm</strong><br>Irms = '+str(Vrms)+'/'+str(round(XC,1))+' = '+str(round(Irms,4))+' A</div><div class="success-box"><strong>⚡ عكس المحث تماماً!</strong><br>بزيادة f → تقل XC → يزداد التيار<br>المواسع يمرر التيار العالي التردد!</div>', unsafe_allow_html=True)
    f_arr = np.linspace(1, 500, 300); xc_arr = 1/(2*np.pi*f_arr*C_f)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=f_arr, y=xc_arr, mode='lines', line=dict(color='#44aaff', width=2.5), name='XC = 1/(wC)'))
    fig.add_scatter(x=[freq], y=[XC], mode='markers+text', marker=dict(size=12, color='#fff'), text=['XC='+str(round(XC,1))], textposition='bottom right', textfont=dict(size=11, color='#ffcc00', family='Cairo'), showlegend=False)
    fig.update_layout(title='XC vs f', plot_bgcolor='#0a0a1a', paper_bgcolor='#0a0a1a', xaxis=dict(title='f (Hz)', gridcolor='#1a1a3a', titlefont=dict(family='Cairo', color='#aaa')), yaxis=dict(title='XC (Ohm)', gridcolor='#1a1a3a', titlefont=dict(family='Cairo', color='#aaa')), height=350, margin=dict(t=45,b=35,l=45,r=20), font=dict(family='Cairo', color='#aaa'))
    st.plotly_chart(fig, use_container_width=True)

elif page == "دارة RLC":
    st.markdown('<div class="section-card"><h2>دارة RLC على التوالي</h2><div class="info-box">مقاومة + محث + مواسع على التوالي.</div></div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        Vrms = st.slider("Vrms (V):", 1, 300, 150, 1)
        R = st.slider("R (Ohm):", 10, 1000, 420, 10)
    with c2:
        L = st.slider("L (H):", 0.01, 5.0, 1.8, 0.01)
        C = st.slider("C (uF):", 1, 200, 7.0, 0.5)
    freq = st.slider("f (Hz):", 5, 500, 60, 1)
    C_f = C*1e-6; omega = 2*np.pi*freq; XL = omega*L; XC = 1/(omega*C_f)
    Z = np.sqrt(R**2 + (XL-XC)**2); Irms = Vrms/Z; f0 = 1/(2*np.pi*np.sqrt(L*C_f))
    is_res = abs(freq - f0) < 3
    res_msg = '<div style="background:#2a0a0a;border:2px solid #ff4444;border-radius:12px;padding:16px;margin:12px 0;"><strong style="color:#ff4444;">🔥 حالة الرنين!</strong><br><span style="color:#cc8888;">XL = XC → Z = R → Irms أكبر ما يمكن!</span></div>'
    no_res_msg = '<div class="warn-box"><strong>ليس رنين.</strong> حرّك f نحو f0 = '+str(round(f0,1))+' Hz</div>'
    st.markdown('<div class="formula-box">Z = √(R²+(XL-XC)²) | Irms = Vrms/Z</div><div class="info-box"><strong>خطوة بخطوة:</strong><br>w = '+str(round(omega,1))+' rad/s<br>XL = '+str(round(XL,1))+' Ohm<br>XC = '+str(round(XC,1))+' Ohm<br>XL-XC = '+str(round(XL-XC,1))+' Ohm<br>Z = '+str(round(Z,1))+' Ohm<br><strong style="color:#44ff88;">Irms = '+str(round(Irms,4))+' A</strong><br><strong>f0 = '+str(round(f0,1))+' Hz</strong></div>' + (res_msg if is_res else no_res_msg), unsafe_allow_html=True)
    components.html(html_rlc_circuit(Vrms*np.sqrt(2), freq, R, L, C_f), width=820, height=480)
    st.plotly_chart(plot_reactance(L, C_f, R)[0], use_container_width=True)
    st.plotly_chart(plot_resonance(Vrms, R, L, C_f)[0], use_container_width=True)

elif page == "المحول الكهربائي":
    st.markdown('<div class="section-card"><h2>المحوّل الكهربائي ونقل الطاقة</h2><div class="info-box">محول الجهد المتردد: رفع أو خفض.</div><div class="formula-box">V1/N1 = V2/N2 | P1 = P2</div></div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        v1 = st.slider("V1 (V):", 10, 240, 240, 5)
        n1 = st.slider("N1:", 10, 5000, 1200, 10)
    with c2:
        n2 = st.slider("N2:", 10, 5000, 30, 10)
        r_load = st.slider("R load (Ohm):", 1, 1000, 2, 1)
    v2 = v1*n2/n1; i2 = v2/r_load if r_load>0 else 0; i1 = i2*n2/n1 if n1>0 else 0
    ratio = "رافع" if n2>n1 else "خافض"
    st.markdown('<div class="info-box"><strong>خطوة بخطوة:</strong><br>V2 = V1×(N2/N1) = '+str(v1)+'×('+str(n2)+'/'+str(n1)+') = <strong>'+str(round(v2,2))+' V</strong><br>I2 = V2/R = '+str(round(v2,2))+'/'+str(r_load)+' = '+str(round(i2,3))+' A<br>I1 = I2×(N2/N1) = '+str(round(i1,4))+' A<br>P1 = '+str(round(i1*v1,2))+' W ≈ P2 = '+str(round(i2*v2,2))+' W<br><strong>المحول '+ratio+' للجهد</strong></div><div class="warn-box"><strong>لماذا نرفع الجهد عند النقل؟</strong><br>P = I²R → بزيادة V ينخفض I → تقل المفقودات!</div><div class="success-box"><strong>لا يعمل مع DC!</strong> يحتاج مجالاً متغيراً.</div>', unsafe_allow_html=True)
    components.html(html_transformer(v1, n1, n2, r_load), width=820, height=520)

st.markdown('<div style="text-align:center;padding:18px;margin-top:16px;border-top:1px solid #00e5ff11;"><p style="color:#ff6baa;font-size:0.95rem;font-weight:700;">إعداد: Israa Youssuf Samara ✦</p></div>', unsafe_allow_html=True)
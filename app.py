import streamlit as st
import streamlit.components.v1 as components
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="الدارات التفاعلية | Israa Youssuf Samara", page_icon="⚡", layout="wide", initial_sidebar_state="expanded")

st.markdown("<style>@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;900&display=swap');*{font-family:'Cairo',sans-serif;direction:rtl;}.stApp{background:#060612;color:#e0e0e0;}.stSidebar{background:#0d0d2b;}.box{background:#111133;border:1px solid #00e5ff18;border-radius:14px;padding:22px;margin:10px 0;}.info{background:#1a1a40;border-right:4px solid #00e5ff;border-radius:10px;padding:14px;margin:10px 0;}.warn{background:#2a1a10;border-right:4px solid #ff9800;border-radius:10px;padding:14px;margin:10px 0;}.good{background:#0a2a1a;border-right:4px solid #4caf50;border-radius:10px;padding:14px;margin:10px 0;}.eq{background:#0e0e28;border:1px solid #00e5ff33;border-radius:10px;padding:16px;margin:12px 0;text-align:center;font-size:1.1rem;color:#00e5ff;}h1,h2,h3{color:#00e5ff!important;}.stSlider label{color:#b0b0d0!important;font-weight:600;}</style>", unsafe_allow_html=True)

st.markdown("<div style='text-align:center;padding:18px;background:linear-gradient(135deg,#0a0a1a,#14143a,#0a0a1a);border-radius:16px;margin-bottom:14px;border:1px solid #00e5ff22;'><h1 style='color:#00e5ff;font-size:1.8rem;margin:0;'>⚡ الدارات التفاعلية - التيار المتردد</h1><p style='color:#8888bb;font-size:0.85rem;margin:4px 0 0;'>تعلّم مفاهيم التيار المتردد ومعاوقات RLC والمحول بصرياً</p><p style='color:#ff6baa;font-size:1rem;margin:8px 0 0;font-weight:800;'>✦ إعداد: Israa Youssuf Samara ✦</p></div>", unsafe_allow_html=True)

def h_ac_dc():
    return "<div style='direction:rtl;text-align:center;font-family:Cairo,sans-serif;'><canvas id='cd' width='780' height='320' style='border-radius:12px;background:#08081a;border:1px solid #00e5ff15;display:block;margin:0 auto;'></canvas><script>const cv=document.getElementById('cd'),cx=cv.getContext('2d');let t=0;function draw(){t+=0.025;cx.clearRect(0,0,780,320);cx.fillStyle='#0a1030';cx.fillRect(0,0,390,320);cx.fillStyle='#100a0a';cx.fillRect(390,0,390,320);cx.font='bold 15px Cairo';cx.textAlign='center';cx.fillStyle='#00e5ff';cx.fillText('تيار متردد AC',195,22);cx.fillStyle='#ff9800';cx.fillText('تيار مستمر DC',585,22);cx.strokeStyle='#555';cx.lineWidth=2;cx.beginPath();cx.moveTo(450,90);cx.lineTo(720,90);cx.stroke();cx.beginPath();cx.moveTo(450,230);cx.lineTo(720,230);cx.stroke();cx.beginPath();cx.moveTo(450,90);cx.lineTo(450,230);cx.stroke();cx.beginPath();cx.moveTo(720,90);cx.lineTo(720,230);cx.stroke();cx.strokeStyle='#ffaa33';cx.lineWidth=1.5;cx.beginPath();cx.moveTo(530,90);for(let i=0;i<5;i++)cx.lineTo(540+i*16,90+(i%2===0?-10:10));cx.lineTo(640,90);cx.stroke();cx.strokeStyle='#ff4444';cx.lineWidth=2;cx.beginPath();cx.moveTo(585,225);cx.lineTo(585,245);cx.stroke();cx.beginPath();cx.moveTo(575,230);cx.lineTo(595,230);cx.stroke();cx.beginPath();cx.moveTo(578,240);cx.lineTo(592,240);cx.stroke();for(let i=0;i<10;i++){let p=(t*0.8+i/10)%1;let x=450+p*270;if(x<460)x+=270;let y=90+((p*270)%360<180?0:140);cx.beginPath();cx.arc(x,y,4,0,Math.PI*2);cx.fillStyle='#ff9800';cx.fill();cx.shadowColor='#ff9800';cx.shadowBlur=5;cx.beginPath();cx.arc(x,y,4,0,Math.PI*2);cx.fill();cx.shadowBlur=0;}cx.fillStyle='#ff9800';cx.font='bold 12px Cairo';cx.fillText('اتجاه ثابت',585,280);cx.strokeStyle='#555';cx.lineWidth=2;cx.beginPath();cx.moveTo(60,90);cx.lineTo(330,90);cx.stroke();cx.beginPath();cx.moveTo(60,230);cx.lineTo(330,230);cx.stroke();cx.beginPath();cx.moveTo(60,90);cx.lineTo(60,230);cx.stroke();cx.beginPath();cx.moveTo(330,90);cx.lineTo(330,230);cx.stroke();cx.strokeStyle='#00e5ff';cx.lineWidth=1.5;cx.beginPath();cx.moveTo(140,90);for(let i=0;i<5;i++)cx.lineTo(150+i*16,90+(i%2===0?-10:10));cx.lineTo(250,90);cx.stroke();cx.beginPath();cx.arc(195,230,18,0,Math.PI*2);cx.strokeStyle='#00e5ff';cx.lineWidth=2;cx.stroke();cx.fillStyle='#00e5ff';cx.font='18px Cairo';cx.fillText('~',195,236);let ph=Math.sin(t*2);for(let i=0;i<10;i++){let b=0.15+i*0.07;let p=b+ph*0.12;if(p<0)p+=1;if(p>1)p-=1;let x=60+p*270;let y=90+((p*270)%360<180?0:140);cx.beginPath();cx.arc(x,y,4,0,Math.PI*2);cx.fillStyle='#00e5ff';cx.fill();cx.shadowColor='#00e5ff';cx.shadowBlur=5;cx.beginPath();cx.arc(x,y,4,0,Math.PI*2);cx.fill();cx.shadowBlur=0;}cx.fillStyle='#00e5ff';cx.font='bold 12px Cairo';cx.fillText('يتذبذب',195,280);cx.strokeStyle='#00e5ff';cx.lineWidth=1.5;cx.beginPath();for(let x=0;x<380;x++){let v=Math.sin(x/30-t*2)*20;let y=305+v;x===0?cx.moveTo(30+x,y):cx.lineTo(30+x,y);}cx.stroke();cx.strokeStyle='#ff9800';cx.beginPath();cx.moveTo(420,305);cx.lineTo(750,305);cx.stroke();}setInterval(draw,33);</script></div>"

def h_gen(vmax, freq):
    js = "<canvas id='gn' width='780' height='400' style='border-radius:12px;background:#08081a;border:1px solid #00e5ff15;display:block;margin:0 auto;'></canvas><script>const cv=document.getElementById('gn'),cx=cv.getContext('2d');let t=0;const vmax=__V__,freq=__F__,omega=2*Math.PI*freq;function draw(){t+=0.016;cx.clearRect(0,0,780,400);cx.fillStyle='#334';cx.fillRect(30,70,120,200);cx.fillStyle='#cc3333';cx.font='bold 18px Cairo';cx.textAlign='center';cx.fillText('N',60,170);cx.fillStyle='#3333cc';cx.fillText('S',120,170);let angle=t*omega*0.02;cx.save();cx.translate(210,170);cx.rotate(angle);cx.strokeStyle='#ffcc00';cx.lineWidth=3;cx.strokeRect(-25,-50,50,100);cx.fillStyle='#ffcc0088';cx.fillRect(-25,-50,50,100);cx.restore();cx.strokeStyle='#00e5ff';cx.lineWidth=2;cx.beginPath();cx.moveTo(235,145);cx.lineTo(340,145);cx.stroke();cx.beginPath();cx.moveTo(235,195);cx.lineTo(340,195);cx.stroke();cx.beginPath();cx.arc(370,170,25,0,Math.PI*2);cx.strokeStyle='#44ff44';cx.lineWidth=2;cx.stroke();cx.fillStyle='#0a1a0a';cx.fill();cx.fillStyle='#44ff44';cx.font='bold 14px Cairo';cx.fillText('V',370,175);let vNow=vmax*Math.sin(omega*t);cx.strokeStyle='#335577';cx.lineWidth=1;cx.strokeRect(430,20,340,160);cx.fillStyle='#8899aa';cx.font='11px Cairo';cx.textAlign='center';cx.fillText('dv = Vmax sin(wt)',600,15);cx.strokeStyle='#445566';cx.beginPath();cx.moveTo(430,100);cx.lineTo(770,100);cx.stroke();cx.beginPath();cx.strokeStyle='#00e5ff';cx.lineWidth=2;for(let px=0;px<340;px++){let tt=t-px/340*2/freq;let v=vmax*Math.sin(omega*tt);let sy=100-v/vmax*55;px===0?cx.moveTo(430+px,sy):cx.lineTo(430+px,sy);}cx.stroke();let normV=vNow/vmax;cx.beginPath();cx.arc(430,100-normV*55,6,0,Math.PI*2);cx.fillStyle='#ffffff';cx.fill();cx.shadowColor='#fff';cx.shadowBlur=10;cx.beginPath();cx.arc(430,100-normV*55,6,0,Math.PI*2);cx.fill();cx.shadowBlur=0;cx.fillStyle='#ffcc00';cx.font='bold 14px Cairo';cx.fillText('dv = '+vNow.toFixed(1)+' V',600,195);let speed=normV*2;for(let i=0;i<6;i++){let b=0.1+i*0.14;let p=b+speed*0.015;if(p<0)p+=1;if(p>1)p-=1;let x=235+p*105;cx.beginPath();cx.arc(x,145,3,0,Math.PI*2);cx.fillStyle='#00e5ff';cx.fill();}for(let i=0;i<6;i++){let b=0.1+i*0.14;let p=b-speed*0.015;if(p<0)p+=1;if(p>1)p-=1;let x=235+p*105;cx.beginPath();cx.arc(x,195,3,0,Math.PI*2);cx.fillStyle='#00e5ff';cx.fill();}cx.fillStyle='#111133';cx.strokeStyle='#00e5ff22';cx.lineWidth=1;cx.beginPath();cx.roundRect(430,235,340,150,10);cx.fill();cx.stroke();cx.fillStyle='#aabbcc';cx.font='12px Cairo';cx.textAlign='right';cx.fillText('Vmax = '+vmax+' V',760,260);cx.fillText('f = '+freq+' Hz',760,280);cx.fillText('w = '+(2*3.14*freq).toFixed(0)+' rad/s',760,300);cx.fillText('T = '+(1000/freq).toFixed(1)+' ms',760,320);cx.fillStyle='#ffcc00';cx.fillText('dv = '+vmax+' sin('+(2*3.14*freq).toFixed(0)+'t)',760,365);}setInterval(draw,16);</script>"
    js = js.replace("__V__", str(vmax)).replace("__F__", str(freq))
    return "<div style='direction:rtl;text-align:center;font-family:Cairo,sans-serif;'>" + js + "</div>"

def h_rlc(vmax, freq, R, L, C):
    js = "<canvas id='rlc' width='780' height='420' style='border-radius:12px;background:#08081a;border:1px solid #00e5ff15;display:block;margin:0 auto;'></canvas><script>var cv=document.getElementById('rlc'),cx=cv.getContext('2d'),t=0;var vmax=__V__,freq=__F__,R=__R__,L=__L__,C=__C__;var omega=2*Math.PI*freq,XL=omega*L,XC=1/(omega*C);var Z=Math.sqrt(R*R+(XL-XC)*(XL-XC));var Irms=vmax/(Math.sqrt(2)*Z);var f0=1/(2*Math.PI*Math.sqrt(L*C));var isR=Math.abs(freq-f0)<2;function rect(x,y,w,h,r){cx.beginPath();cx.moveTo(x+r,y);cx.lineTo(x+w-r,y);cx.quadraticCurveTo(x+w,y,x+w,y+r);cx.lineTo(x+w,y+h-r);cx.quadraticCurveTo(x+w,y+h,x+w-r,y+h);cx.lineTo(x+r,y+h);cx.quadraticCurveTo(x,y+h,x,y+h-r);cx.lineTo(x,y+r);cx.quadraticCurveTo(x,y,x+r,y);cx.closePath();}function draw(){t+=0.016;cx.clearRect(0,0,780,420);cx.fillStyle=isR?'#ff4444':'#00e5ff';cx.font='bold 15px Cairo';cx.textAlign='center';cx.fillText(isR?'RESONANCE!':'RLC Series Circuit',390,22);cx.strokeStyle='#00e5ff33';cx.lineWidth=2;cx.beginPath();cx.moveTo(60,70);cx.lineTo(60,250);cx.stroke();cx.beginPath();cx.moveTo(60,70);cx.lineTo(700,70);cx.stroke();cx.beginPath();cx.moveTo(700,70);cx.lineTo(700,250);cx.stroke();cx.beginPath();cx.moveTo(700,250);cx.lineTo(60,250);cx.stroke();cx.beginPath();cx.arc(60,160,20,0,Math.PI*2);cx.strokeStyle='#00e5ff';cx.lineWidth=2;cx.stroke();cx.fillStyle='#00e5ff';cx.font='18px Cairo';cx.fillText('~',60,166);cx.strokeStyle='#ffaa33';cx.lineWidth=2;cx.beginPath();cx.moveTo(130,70);for(var i=0;i<5;i++)cx.lineTo(140+i*16,70+(i%2===0?-10:10));cx.lineTo(230,70);cx.stroke();cx.fillStyle='#ffaa33';cx.font='11px Cairo';cx.fillText('R',180,55);cx.strokeStyle='#ff6644';cx.lineWidth=2;cx.beginPath();cx.moveTo(280,70);for(var i=0;i<4;i++){cx.arc(290+i*22,58,12,Math.PI,0);}cx.stroke();cx.fillStyle='#ff6644';cx.font='11px Cairo';cx.fillText('L',320,55);cx.strokeStyle='#44aaff';cx.lineWidth=3;cx.beginPath();cx.moveTo(440,50);cx.lineTo(440,90);cx.stroke();cx.beginPath();cx.moveTo(460,50);cx.lineTo(460,90);cx.stroke();cx.strokeStyle='#00e5ff33';cx.lineWidth=2;cx.beginPath();cx.moveTo(410,70);cx.lineTo(440,70);cx.stroke();cx.beginPath();cx.moveTo(460,70);cx.lineTo(510,70);cx.stroke();cx.fillStyle='#44aaff';cx.font='11px Cairo';cx.fillText('C',450,55);var br=isR?0.9:Math.min(Irms*5,0.8);cx.beginPath();cx.arc(600,70,18,0,Math.PI*2);if(br>0.3){cx.fillStyle='rgba(255,230,100,'+br+')';cx.fill();cx.shadowColor='#ffdd44';cx.shadowBlur=br*40;}cx.beginPath();cx.arc(600,70,18,0,Math.PI*2);cx.strokeStyle='#aa8844';cx.lineWidth=2;cx.stroke();cx.shadowBlur=0;var phase=Math.sin(omega*t),spd=phase*0.04;for(var i=0;i<18;i++){var base=i/18;var p=base+spd;if(p<0)p+=1;if(p>1)p-=1;var x,y;if(p<0.35){x=60+p/0.35*640;y=70;}else if(p<0.5){x=700;y=70+(p-0.35)/0.15*180;}else if(p<0.85){x=700-(p-0.5)/0.35*640;y=250;}else{x=60;y=250-(p-0.85)/0.15*180;}cx.beginPath();cx.arc(x,y,3,0,Math.PI*2);cx.fillStyle=isR?'#ff4444':'#00e5ff';cx.fill();}cx.fillStyle='#111133';cx.strokeStyle='#00e5ff22';cx.lineWidth=1;rect(30,280,720,130,10);cx.fill();cx.stroke();cx.font='12px Cairo';cx.textAlign='right';cx.fillStyle='#ff6644';cx.fillText('XL='+XL.toFixed(1)+' Ohm',740,302);cx.fillStyle='#44aaff';cx.fillText('XC='+XC.toFixed(1)+' Ohm',740,322);cx.fillStyle='#ffcc00';cx.fillText('Z='+Z.toFixed(1)+' Ohm',740,342);cx.fillStyle='#44ff88';cx.fillText('Irms='+Irms.toFixed(4)+' A',740,362);cx.fillStyle=isR?'#ff4444':'#889';cx.fillText('f0='+f0.toFixed(1)+' Hz'+(isR?' RESONANCE':''),740,385);}setInterval(draw,16);</script>"
    js = js.replace("__V__", str(vmax)).replace("__F__", str(freq)).replace("__R__", str(R)).replace("__L__", str(L)).replace("__C__", str(C))
    return "<div style='direction:rtl;text-align:center;font-family:Cairo,sans-serif;'>" + js + "</div>"

def h_tf(v1, n1, n2, r_load):
    v2 = v1*n2/n1; i2 = v2/r_load; i1 = i2*n2/n1
    nc1 = min(max(n1//50,1),10); nc2 = min(max(n2//50,1),10)
    js = "<canvas id='tf' width='780' height='460' style='border-radius:12px;background:#08081a;border:1px solid #00e5ff15;display:block;margin:0 auto;'></canvas><script>const cv=document.getElementById('tf'),cx=cv.getContext('2d');let t=0;const v1=__V1__,n1=__N1__,n2=__N2__,v2=__V2__,i2=__I2__,i1=__I1__,nc1=__C1__,nc2=__C2__;function draw(){t+=0.02;cx.clearRect(0,0,780,460);cx.fillStyle='#00e5ff';cx.font='bold 16px Cairo';cx.textAlign='center';cx.fillText('Electrical Transformer',390,25);cx.fillStyle='#334';cx.beginPath();cx.roundRect(280,50,220,280,8);cx.fill();cx.strokeStyle='#556';cx.lineWidth=2;cx.beginPath();cx.roundRect(280,50,220,280,8);cx.stroke();cx.fillStyle='#445';cx.font='11px Cairo';cx.fillText('Iron Core',390,65);cx.strokeStyle='#ff6644';cx.lineWidth=2.5;for(let i=0;i<nc1;i++){cx.beginPath();cx.arc(310,80+i*26,16,Math.PI*0.5,Math.PI*1.5);cx.stroke();}cx.fillStyle='#ff6644';cx.font='12px Cairo';cx.fillText('N1='+n1,295,350);cx.strokeStyle='#44aaff';cx.lineWidth=2.5;for(let i=0;i<nc2;i++){cx.beginPath();cx.arc(470,80+i*26,16,-Math.PI*0.5,Math.PI*0.5);cx.stroke();}cx.fillStyle='#44aaff';cx.fillText('N2='+n2,485,350);let phase=Math.sin(t*3);cx.strokeStyle='rgba(255,200,50,'+(0.2+Math.abs(phase)*0.3)+')';cx.lineWidth=1;cx.setLineDash([4,4]);for(let i=0;i<5;i++){let y=90+i*45;cx.beginPath();cx.moveTo(320,y+phase*5);cx.lineTo(460,y-phase*5);cx.stroke();}cx.setLineDash([]);cx.strokeStyle='#ff664444';cx.lineWidth=2;cx.beginPath();cx.moveTo(100,120);cx.lineTo(100,280);cx.stroke();cx.beginPath();cx.moveTo(100,120);cx.lineTo(260,120);cx.stroke();cx.beginPath();cx.moveTo(100,280);cx.lineTo(260,280);cx.stroke();cx.beginPath();cx.arc(100,200,20,0,Math.PI*2);cx.strokeStyle='#ff6644';cx.lineWidth=2;cx.stroke();cx.fillStyle='#ff6644';cx.font='20px Cairo';cx.fillText('~',100,206);cx.fillStyle='#ff6644';cx.font='11px Cairo';cx.fillText('V1='+v1,100,240);let sp=Math.sin(t*4)*0.03;for(let i=0;i<6;i++){let p=0.1+i*0.14+sp;if(p<0)p+=1;if(p>1)p-=1;cx.beginPath();cx.arc(100+p*160,120,3,0,Math.PI*2);cx.fillStyle='#ff6644';cx.fill();}cx.strokeStyle='#44aaff44';cx.lineWidth=2;cx.beginPath();cx.moveTo(520,120);cx.lineTo(680,120);cx.stroke();cx.beginPath();cx.moveTo(680,120);cx.lineTo(680,280);cx.stroke();cx.beginPath();cx.moveTo(680,280);cx.lineTo(520,280);cx.stroke();cx.strokeStyle='#ffaa33';cx.lineWidth=2;cx.beginPath();cx.moveTo(560,280);for(let i=0;i<5;i++)cx.lineTo(570+i*16,280+(i%2===0?-10:10));cx.lineTo(660,280);cx.stroke();for(let i=0;i<6;i++){let p=0.1+i*0.14-sp;if(p<0)p+=1;if(p>1)p-=1;cx.beginPath();cx.arc(520+p*160,120,3,0,Math.PI*2);cx.fillStyle='#44aaff';cx.fill();}cx.fillStyle='#111133';cx.strokeStyle='#00e5ff22';cx.lineWidth=1;cx.beginPath();cx.roundRect(30,390,720,55,8);cx.fill();cx.stroke();cx.font='12px Cairo';cx.textAlign='right';cx.fillStyle='#ffcc00';cx.fillText('V1/N1 = V2/N2',740,412);cx.fillStyle='#44ff88';cx.fillText('P1 = P2',740,432);}setInterval(draw,33);</script>"
    js = js.replace("__V1__", str(v1)).replace("__N1__", str(n1)).replace("__N2__", str(n2)).replace("__V2__", str(round(v2,2))).replace("__I2__", str(round(i2,4))).replace("__I1__", str(round(i1,4))).replace("__C1__", str(nc1)).replace("__C2__", str(nc2))
    return "<div style='direction:rtl;text-align:center;font-family:Cairo,sans-serif;'>" + js + "</div>"

with st.sidebar:
    st.markdown("<div style='text-align:center;padding:12px;background:linear-gradient(135deg,#1a1a4a,#0a0a2a);border-radius:12px;border:1px solid #00e5ff22;'><p style='color:#ff6baa;font-weight:800;font-size:0.95rem;margin:0;'>إعداد: Israa Youssuf Samara</p></div>", unsafe_allow_html=True)
    st.markdown("---")
    page = st.radio("📚 اختر:", ["المقدمة","AC مقابل DC","فرق الجهد المتردد","مقاومة في دارة AC","القدرة المستهلكة","المعاوقة المحثية XL","المعاوقة المواسعية XC","دارة RLC","المحول الكهربائي"], label_visibility="collapsed")

if page == "المقدمة":
    st.markdown("<div class='box'><h2>مرحباً ⚡</h2><p style='line-height:2;color:#bbc;'>تعلّم مفاهيم التيار المتردد بصرياً وتفاعلياً. اختر الموضوع من القائمة.</p></div>", unsafe_allow_html=True)

elif page == "AC مقابل DC":
    st.markdown("<div class='box'><h2>التيار المتردد مقابل المستمر</h2><div class='info'><strong style='color:#00e5ff;'>AC:</strong> مقداره واتجاهه يتغيران. المصدر: المولد.</div><div class='warn'><strong style='color:#ff9800;'>DC:</strong> مقداره واتجاهه ثابتان. المصدر: البطارية.</div></div>", unsafe_allow_html=True)
    components.html(h_ac_dc(), width=820, height=360)

elif page == "فرق الجهد المتردد":
    st.markdown("<div class='box'><h2>فرق الجهد المتردد</h2></div>", unsafe_allow_html=True)
    vmax = st.slider("Vmax (V):", 10, 400, 310, 5)
    freq = st.slider("f (Hz):", 10, 200, 50, 5)
    omega = round(2*np.pi*freq); T = round(1000/freq, 2); Vrms = round(vmax/1.414, 1)
    st.markdown("<div class='eq'>dv = Vmax sin(wt) = " + str(vmax) + " sin(" + str(omega) + "t)</div><div class='info'><strong>شرح:</strong><br>Vmax = " + str(vmax) + " V (القيمة العظمى)<br>w = " + str(omega) + " rad/s (التردد الزاوي)<br>f = " + str(freq) + " Hz (التردد)<br>T = " + str(T) + " ms (الزمن الدوري)<br>Vrms = Vmax/sqrt(2) = " + str(Vrms) + " V (القيمة الفعالة)</div>", unsafe_allow_html=True)
    components.html(h_gen(vmax, freq), width=820, height=440)
    t_arr = np.linspace(0, 2/freq, 500); v_arr = vmax * np.sin(2*np.pi*freq*t_arr)
    fig = go.Figure(); fig.add_trace(go.Scatter(x=t_arr*1000, y=v_arr, mode='lines', line=dict(color='#00e5ff', width=2.5)))
    fig.update_layout(title="dv = Vmax sin(wt)", plot_bgcolor='#0a0a1a', paper_bgcolor='#0a0a1a', xaxis=dict(title='t (ms)', gridcolor='#1a1a3a'), yaxis=dict(title='dv (V)', gridcolor='#1a1a3a'), height=300, margin=dict(t=30,b=30,l=40,r=20), font=dict(family='Cairo', color='#aaa'))
    st.plotly_chart(fig, use_container_width=True)

elif page == "مقاومة في دارة AC":
    st.markdown("<div class='box'><h2>مقاومة في دارة تيار متردد</h2></div>", unsafe_allow_html=True)
    vmax = st.slider("Vmax (V):", 10, 400, 100, 5); freq = st.slider("f (Hz):", 10, 200, 50, 5); R = st.slider("R (Ohm):", 5, 500, 65, 5)
    Imax = round(vmax/R, 3); Irms = round(Imax/1.414, 3); omega = round(2*np.pi*freq)
    st.markdown("<div class='eq'>i = (Vmax/R) sin(wt) = " + str(Imax) + " sin(" + str(omega) + "t)</div><div class='info'><strong>الحسابات:</strong><br>Imax = " + str(vmax) + "/" + str(R) + " = " + str(Imax) + " A<br>Irms = " + str(Imax) + "/1.414 = " + str(Irms) + " A<br><br><strong style='color:#44ff88;'>الجهد والتيار متزامنان في المقاومة!</strong></div>", unsafe_allow_html=True)

elif page == "القدرة المستهلكة":
    st.markdown("<div class='box'><h2>القدرة المستهلكة في المقاومة</h2></div>", unsafe_allow_html=True)
    vmax = st.slider("Vmax (V):", 10, 400, 310, 5); R = st.slider("R (Ohm):", 5, 500, 40, 5)
    Imax = vmax/R; Irms = Imax/1.414; P = Irms * Irms * R; Vrms = vmax/1.414
    t_arr = np.linspace(0, 0.04, 500); i_arr = Imax * np.sin(2*np.pi*50*t_arr); p_inst = i_arr * i_arr * R; p_avg = np.full_like(t_arr, P)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=t_arr*1000, y=i_arr, mode='lines', line=dict(color='#00e5ff', width=2), name='i (A)', yaxis='y'))
    fig.add_trace(go.Scatter(x=t_arr*1000, y=p_inst, mode='lines', line=dict(color='#ff9800', width=2), name='P لحظية', yaxis='y2'))
    fig.add_trace(go.Scatter(x=t_arr*1000, y=p_avg, mode='lines', line=dict(color='#ff4444', width=2, dash='dash'), name='P متوسطة', yaxis='y2'))
    fig.update_layout(plot_bgcolor='#0a0a1a', paper_bgcolor='#0a0a1a', xaxis=dict(title='t (ms)', gridcolor='#1a1a3a'), yaxis=dict(title='i (A)', gridcolor='#1a1a3a', side='right'), yaxis2=dict(title='P (W)', gridcolor='#1a1a3a', side='left', overlaying='y'), height=380, margin=dict(t=30,b=30,l=60,r=60), font=dict(family='Cairo', color='#aaa'))
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("<div class='eq'>P = Irms^2 x R</div><div class='info'><strong>خطوة بخطوة:</strong><br>Imax = " + str(vmax) + "/" + str(R) + " = " + str(round(Imax,3)) + " A<br>Irms = " + str(round(Imax,3)) + "/1.414 = " + str(round(Irms,3)) + " A<br>Vrms = " + str(round(Vrms,1)) + " V<br><strong style='color:#ff4444;'>P = (" + str(round(Irms,3)) + ")^2 x " + str(R) + " = " + str(round(P,1)) + " W</strong></div>", unsafe_allow_html=True)

elif page == "المعاوقة المحثية XL":
    st.markdown("<div class='box'><h2>المعاوقة المحثية XL</h2></div>", unsafe_allow_html=True)
    L = st.slider("L (H):", 0.01, 5.0, 0.5, 0.01); freq = st.slider("f (Hz):", 5, 500, 60, 5); Vrms = st.slider("Vrms (V):", 1, 300, 150, 1)
    omega = round(2*np.pi*freq, 1); XL = round(omega*L, 1); Irms = round(Vrms/XL, 4)
    st.markdown("<div class='eq'>XL = wL = " + str(omega) + " x " + str(L) + " = " + str(XL) + " Ohm</div><div class='info'><strong>الحسابات:</strong><br>w = 2pi x f = " + str(omega) + " rad/s<br>XL = w x L = " + str(XL) + " Ohm<br>Irms = Vrms/XL = " + str(Irms) + " A</div><div class='warn'><strong>بزيادة f تزداد XL ويقل التيار</strong><br>المحث يعيق التيار العالي التردد</div>", unsafe_allow_html=True)
    f_arr = np.linspace(1, 500, 300); xl_arr = 2*np.pi*f_arr*L
    fig = go.Figure(); fig.add_trace(go.Scatter(x=f_arr, y=xl_arr, mode='lines', line=dict(color='#ff6644', width=2.5), name='XL'))
    fig.add_scatter(x=[freq], y=[XL], mode='markers+text', marker=dict(size=12, color='#fff'), text=['XL='+str(XL)], textposition='top left', textfont=dict(size=11, color='#ffcc00', family='Cairo'), showlegend=False)
    fig.update_layout(title='XL vs f', plot_bgcolor='#0a0a1a', paper_bgcolor='#0a0a1a', xaxis=dict(title='f (Hz)', gridcolor='#1a1a3a'), yaxis=dict(title='XL (Ohm)', gridcolor='#1a1a3a'), height=350, margin=dict(t=30,b=30,l=40,r=20), font=dict(family='Cairo', color='#aaa'))
    st.plotly_chart(fig, use_container_width=True)

elif page == "المعاوقة المواسعية XC":
    st.markdown("<div class='box'><h2>المعاوقة المواسعية XC</h2></div>", unsafe_allow_html=True)
    C = st.slider("C (uF):", 1, 200, 10, 1); freq = st.slider("f (Hz):", 5, 500, 60, 5); Vrms = st.slider("Vrms (V):", 1, 300, 150, 1)
    C_f = C * 1e-6; omega = round(2*np.pi*freq, 1); XC = round(1/(omega*C_f), 1); Irms = round(Vrms/XC, 4)
    st.markdown("<div class='eq'>XC = 1/(wC) = " + str(XC) + " Ohm</div><div class='info'><strong>الحسابات:</strong><br>C = " + str(C) + " uF<br>w = " + str(omega) + " rad/s<br>XC = 1/(w x C) = " + str(XC) + " Ohm<br>Irms = Vrms/XC = " + str(Irms) + " A</div><div class='good'><strong>عكس المحث تماما!</strong><br>بزيادة f تقل XC ويزداد التيار<br>المواسع يمرر التيار العالي التردد</div>", unsafe_allow_html=True)
    f_arr = np.linspace(1, 500, 300); xc_arr = 1/(2*np.pi*f_arr*C_f)
    fig = go.Figure(); fig.add_trace(go.Scatter(x=f_arr, y=xc_arr, mode='lines', line=dict(color='#44aaff', width=2.5), name='XC'))
    fig.add_scatter(x=[freq], y=[XC], mode='markers+text', marker=dict(size=12, color='#fff'), text=['XC='+str(XC)], textposition='bottom right', textfont=dict(size=11, color='#ffcc00', family='Cairo'), showlegend=False)
    fig.update_layout(title='XC vs f', plot_bgcolor='#0a0a1a', paper_bgcolor='#0a0a1a', xaxis=dict(title='f (Hz)', gridcolor='#1a1a3a'), yaxis=dict(title='XC (Ohm)', gridcolor='#1a1a3a'), height=350, margin=dict(t=30,b=30,l=40,r=20), font=dict(family='Cairo', color='#aaa'))
    st.plotly_chart(fig, use_container_width=True)

elif page == "دارة RLC":
    st.markdown("<div class='box'><h2>دارة RLC على التوالي</h2><div class='info'>مقاومة + محث + مواسع على التوالي</div></div>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        Vrms = st.slider("Vrms (V):", 1, 300, 150, 1); R = st.slider("R (Ohm):", 10, 1000, 420, 10)
    with c2:
        L = st.slider("L (H):", 0.01, 5.0, 1.8, 0.01); C = st.slider("C (uF):", 1, 200, 7, 1)
    freq = st.slider("f (Hz):", 5, 500, 60, 1)
    C_f = C*1e-6; omega = round(2*np.pi*freq, 1); XL = round(omega*L, 1); XC = round(1/(omega*C_f), 1)
    Z = round(np.sqrt(R**2 + (XL-XC)**2), 1); Irms = round(Vrms/Z, 4); f0 = round(1/(2*np.pi*np.sqrt(L*C_f)), 1)
    is_res = abs(freq - f0) < 3
    res_box = "<div style='background:#2a0a0a;border:2px solid #ff4444;border-radius:12px;padding:14px;margin:10px 0;'><strong style='color:#ff4444;'>حالة الرنين!</strong><br><span style='color:#cc8888;'>XL = XC فـ Z = R و Irms أكبر ما يمكن</span></div>"
    no_res_box = "<div class='warn'><strong>ليس رنين.</strong> حرك f نحو f0 = " + str(f0) + " Hz</div>"
    st.markdown("<div class='eq'>Z = sqrt(R^2+(XL-XC)^2) | Irms = Vrms/Z</div><div class='info'><strong>خطوة بخطوة:</strong><br>w = " + str(omega) + " rad/s<br>XL = " + str(XL) + " Ohm<br>XC = " + str(XC) + " Ohm<br>XL-XC = " + str(XL-XC) + " Ohm<br>Z = " + str(Z) + " Ohm<br><strong style='color:#44ff88;'>Irms = " + str(Irms) + " A</strong><br><strong>f0 = " + str(f0) + " Hz</strong></div>" + (res_box if is_res else no_res_box), unsafe_allow_html=True)
    components.html(h_rlc(Vrms*1.414, freq, R, L, C_f), width=820, height=460)
    f_arr = np.linspace(1, 500, 500); omega_arr = 2*np.pi*f_arr; XL_arr = omega_arr*L; XC_arr = 1/(omega_arr*C_f); Z_arr = np.sqrt(R**2 + (XL_arr-XC_arr)**2)
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=f_arr, y=XL_arr, mode='lines', line=dict(color='#ff6644', width=2), name='XL'))
    fig1.add_trace(go.Scatter(x=f_arr, y=XC_arr, mode='lines', line=dict(color='#44aaff', width=2), name='XC'))
    fig1.add_trace(go.Scatter(x=f_arr, y=Z_arr, mode='lines', line=dict(color='#ffcc00', width=2.5), name='Z'))
    fig1.add_vline(x=f0, line_dash='dash', line_color='#ff4444', annotation_text='f0='+str(f0))
    fig1.update_layout(plot_bgcolor='#0a0a1a', paper_bgcolor='#0a0a1a', xaxis=dict(title='f (Hz)', gridcolor='#1a1a3a', type='log'), yaxis=dict(title='Ohm', gridcolor='#1a1a3a'), height=350, margin=dict(t=30,b=30,l=40,r=20), font=dict(family='Cairo', color='#aaa'))
    st.plotly_chart(fig1, use_container_width=True)
    Irms_arr = Vrms/Z_arr; I_max = Vrms/R
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=f_arr, y=Irms_arr*1000, mode='lines', line=dict(color='#44ff88', width=2.5), name='Irms (mA)'))
    fig2.add_hline(y=I_max*1000, line_dash='dash', line_color='#ff4444', annotation_text='Imax='+str(round(I_max*1000,1))+' mA')
    fig2.add_vline(x=f0, line_dash='dash', line_color='#ffcc00', annotation_text='f0='+str(f0))
    fig2.update_layout(title='Resonance Curve', plot_bgcolor='#0a0a1a', paper_bgcolor='#0a0a1a', xaxis=dict(title='f (Hz)', gridcolor='#1a1a3a'), yaxis=dict(title='Irms (mA)', gridcolor='#1a1a3a'), height=350, margin=dict(t=30,b=30,l=40,r=20), font=dict(family='Cairo', color='#aaa'))
    st.plotly_chart(fig2, use_container_width=True)

elif page == "المحول الكهربائي":
    st.markdown("<div class='box'><h2>المحوّل الكهربائي ونقل الطاقة</h2><div class='info'>محول الجهد المتردد</div><div class='eq'>V1/N1 = V2/N2 | P1 = P2</div></div>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        v1 = st.slider("V1 (V):", 10, 240, 240, 5); n1 = st.slider("N1:", 10, 5000, 1200, 10)
    with c2:
        n2 = st.slider("N2:", 10, 5000, 30, 10); r_load = st.slider("R load (Ohm):", 1, 1000, 2, 1)
    v2 = round(v1*n2/n1, 2); i2 = round(v2/r_load, 3); i1 = round(i2*n2/n1, 4)
    ratio = "رافع" if n2>n1 else "خافض"
    st.markdown("<div class='info'><strong>خطوة بخطوة:</strong><br>V2 = V1 x (N2/N1) = " + str(v1) + "x(" + str(n2) + "/" + str(n1) + ") = <strong>" + str(v2) + " V</strong><br>I2 = V2/R = " + str(v2) + "/" + str(r_load) + " = " + str(i2) + " A<br>I1 = I2 x (N2/N1) = " + str(i1) + " A<br>P1 = P2 = " + str(round(i1*v1,2)) + " W<br><strong>المحول " + ratio + " للجهد</strong></div><div class='warn'><strong>لماذا نرفع الجهد عند النقل؟</strong><br>P = I^2 x R سلك. بزيادة V ينخفض I فتقل المفقودات</div><div class='good'><strong>لا يعمل مع DC!</strong> يحتاج مجالا متغيرا</div>", unsafe_allow_html=True)
    components.html(h_tf(v1, n1, n2, r_load), width=820, height=500)

st.markdown("<div style='text-align:center;padding:16px;margin-top:14px;border-top:1px solid #00e5ff11;'><p style='color:#ff6baa;font-size:0.95rem;font-weight:700;'>إعداد: Israa Youssuf Samara ✦</p></div>", unsafe_allow_html=True)

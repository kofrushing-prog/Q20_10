# -*- coding: utf-8 -*-
from flask import Flask, render_template_string, send_file
import os

app = Flask(__name__)

MUSIC_FILE = "bgm.mp3"
FLOWER_IMG_URL = "https://cellphones.com.vn/sforum/wp-content/uploads/2023/09/hoa-20-10-dep-11.jpg"

HTML = """
<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>Quà 20/10 — Tặng bạn</title>
<style>
  html,body{height:100%;margin:0;
    background:linear-gradient(180deg,#fff 0%,#fff6fb 60%,#ffeef6 100%);
    font-family:"Segoe UI",Roboto,Arial;
  }
  .wrap{display:flex;align-items:center;justify-content:space-between;gap:24px;
    padding:36px;box-sizing:border-box;height:100%;
  }
  .card{width:420px;background:rgba(255,255,255,0.78);
    padding:22px;border-radius:14px;
    box-shadow:0 12px 30px rgba(30,30,30,0.08);
  }
  .typewriter{font-family:"Georgia",serif;font-size:20px;color:#222;white-space:pre-line;min-height:82px;}
  .cursor{display:inline-block;width:2px;background:#222;margin-left:4px;animation:blink 1s steps(2,start) infinite;vertical-align:bottom;}
  @keyframes blink{50%{opacity:0}}
  .canvas-box{flex:1;display:flex;align-items:center;justify-content:center;min-height:420px;}
  .flower{width:520px;max-width:86vw;border-radius:14px;overflow:hidden;
    box-shadow:0 18px 40px rgba(20,20,20,0.12);
    animation:floaty 5s ease-in-out infinite;
  }
  .flower img{display:block;width:100%;height:auto;filter:saturate(1.05) contrast(1.02);}
  @keyframes floaty{
    0%{transform:translateY(0px) rotate(-0.2deg);}
    50%{transform:translateY(-10px) rotate(0.6deg);}
    100%{transform:translateY(0px) rotate(-0.2deg);}
  }
  footer{position:fixed;right:12px;bottom:12px;background:rgba(255,255,255,0.6);
    padding:6px 10px;border-radius:8px;font-size:13px;color:#444;
  }
</style>
</head>
<body>
  <div class="wrap">
    <div class="card">
      <div class="typewriter" id="typewriter"></div>
      <div style="margin-top:12px;color:#555;font-size:14px;">— Tặng bạn</div>
    </div>

    <div class="canvas-box">
      <div class="flower"><img src="{{ img_url }}" alt="Bouquet"></div>
    </div>
  </div>

  <footer>Quà 20/10 — Gửi tặng bạn 🌸</footer>

  <audio id="bgm" autoplay loop>
    <source src="/music" type="audio/mpeg">
  </audio>

<script>
const fullText = "Tui không có tiền mua quà đâu,\\nlấy này làm quà 20/10 đỡ đi nhé ^_^";
const el = document.getElementById('typewriter');
function typewriter(text, target, speed=45){
  target.innerHTML="";let i=0;
  const cursor=document.createElement('span');
  cursor.className="cursor";target.appendChild(cursor);
  function step(){
    if(i<text.length){
      if(text[i]==='\\\\' && text[i+1]==='n'){
        const br=document.createElement('div');target.insertBefore(br,cursor);i+=2;
      }else{
        const ch=text[i];
        const last=target.childNodes[target.childNodes.length-1];
        if(last && last.nodeType===1 && last.tagName.toLowerCase()==='div'){
          last.innerText=(last.innerText||"")+ch;
        }else{
          const tn=document.createTextNode(ch);
          target.insertBefore(tn,cursor);
        }
        i++;
      }
      setTimeout(step,speed+Math.random()*20);
    }else{
      setTimeout(()=>cursor.style.display='none',800);
    }
  }
  step();
}
document.addEventListener('DOMContentLoaded',()=>{typewriter(fullText,el,45);});
</script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML, img_url=FLOWER_IMG_URL)

@app.route("/music")
def music():
    if os.path.exists(MUSIC_FILE):
        return send_file(MUSIC_FILE, mimetype="audio/mpeg")
    return ("", 404)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))




from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import base64,io
o=Path('outputs/v6')
frames=[]
with sync_playwright() as w:
 b=w.chromium.launch(channel='chrome',args=['--enable-unsafe-swiftshader'])
 p=b.new_page(viewport={'width':864,'height':486})
 p.add_init_script("""localStorage.setItem('bupt.options.v6',JSON.stringify({amount:3}));window.requestAnimationFrame=fn=>{window.renderStep=fn;return 1}""")
 p.goto((o/'北邮漫游.html').absolute().as_uri())
 p.wait_for_function('window.renderStep!==undefined && !document.getElementById("loading")',polling=100)
 p.evaluate("""()=>{window.t=performance.now();window.take=()=>{renderStep(t+=62.5);return document.getElementById('world').toDataURL('image/jpeg',.93).split(',')[1]}}""")
 for name,weather in [('西门','2'),('校训石','4')]:
  p.evaluate("""n=>[...document.querySelectorAll('#menu button')].find(x=>x.childNodes[1].textContent===n).click()""",name)
  p.keyboard.press(weather)
  if name=='西门':p.keyboard.down('w')
  for i in range(56):
   frame=Image.open(io.BytesIO(base64.b64decode(p.evaluate('take()')))).convert('RGB')
   frames.append(frame)
   if i%14==0:frame.save(f'work/loop{len(frames)}.jpg')
  p.keyboard.up('w');print(name,flush=True)
 b.close()
frames[0].save(o/'CampusLife.webp',save_all=True,append_images=frames[1:],duration=[62,63]*56,quality=79,method=3,loop=0)
print((o/'CampusLife.webp').stat().st_size)

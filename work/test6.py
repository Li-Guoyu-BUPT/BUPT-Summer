from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
o=Path('outputs/v7')
game=o/'北邮漫游.html'
with sync_playwright() as w:
 b=w.chromium.launch(channel='chrome',args=['--enable-unsafe-swiftshader'])
 p=b.new_page(viewport={'width':1440,'height':900})
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)) or print(str(e)[:300],flush=True))
 p.on('console',lambda m:errors.append(m.text[-500:]) if m.type=='error' else None)
 p.goto(game.absolute().as_uri())
 p.wait_for_selector('#loading',state='detached',timeout=45000)
 def snap(n):
  p.wait_for_timeout(350)
  p.screenshot(path='work/v6'+str(n)+'.png',timeout=25000)
  print(n,flush=True)
 assert '喷水' not in p.inner_text('nav')
 snap(0)
 p.click('#settings');p.click('#water');p.click('input[value=real]');p.click('input[value="3"]');snap(1)
 p.click('#done');p.keyboard.press('2');snap(2)
 p.keyboard.press('1');p.keyboard.down('w');p.wait_for_timeout(2600);p.keyboard.up('w');snap(3)
 p.click('#go');p.fill('#menu input','音乐喷泉');p.locator('#menu button:visible').first.click();snap(4)
 p.click('#settings');p.click('input[value="0"]');p.click('#done')
 p.reload();p.wait_for_selector('#loading',state='detached',timeout=50000)
 p.click('#settings')
 assert p.is_checked('input[value=real]') and p.is_checked('#water') and p.is_checked('input[value="0"]')
 p.click('#reset');assert p.is_checked('input[value=classic]') and not p.is_checked('#water') and p.is_checked('input[value="2"]')
 p.keyboard.press('Escape');assert not p.is_visible('#prefs')
 p.keyboard.press('5');snap(5)
 print(errors);assert not errors
 b.close()
im=Image.new('RGB',(960,900))
for i in range(6):im.paste(Image.open(f'work/v6{i}.png').resize((480,300)),(i%2*480,i//2*300))
im.save('work/test6.jpg')

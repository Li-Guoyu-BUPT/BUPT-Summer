from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
o=Path('outputs/v6')
game=o/'北邮漫游.html'
with sync_playwright() as w:
 b=w.chromium.launch(channel='chrome',args=['--enable-unsafe-swiftshader'])
 p=b.new_page(viewport={'width':1920,'height':1080})
 p.goto(game.absolute().as_uri())
 p.wait_for_selector('#loading',state='detached',timeout=45000)
 p.click('#settings');p.click('input[value="3"]');p.click('#done')
 p.keyboard.press('h')
 def snap(i):
  p.wait_for_timeout(500);p.screenshot(path=f'work/show{i}.png')
  print(i,flush=True)
 p.keyboard.press('4');p.keyboard.down('Shift');p.keyboard.down('w');p.wait_for_timeout(4100);p.keyboard.up('w');p.keyboard.up('Shift')
 snap(0);p.keyboard.press('2');snap(1)
 p.keyboard.press('1');snap(2)
 for i,n in enumerate(['红楼商业街','校训石','图书馆','教三楼','东门','时光广场','西门'],3):
  p.keyboard.press('h');p.click('#go');p.fill('#menu input',n);p.locator('#menu button:visible').first.click()
  p.keyboard.press('h');p.keyboard.press(str([1,4,1,3,2,5,4][i-3]));snap(i)
 b.close()
im=Image.new('RGB',(860,1210))
for i in range(10):im.paste(Image.open(f'work/show{i}.png').resize((430,242)),(i%2*430,i//2*242))
im.save('work/view6.jpg')

from pathlib import Path
import base64,json
out=Path('outputs/v4')
p=Path('work/map4.html').read_text(encoding='utf8')
(out/'地点核对.html').write_text(p.replace('@IMG@',base64.b64encode((out/'North.png').read_bytes()).decode()).replace('@ROWS@',Path('work/index4.json').read_text(encoding='utf8')),encoding='utf8')

import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':900,'height':900})
    g.set_content('<body style="margin:0">'+open(''+sys.argv[1]+'').read());g.screenshot(path=''+sys.argv[2]+'',type='jpeg',quality=88);b.close()

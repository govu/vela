import os,sys,time,tempfile,subprocess,win32gui as g,win32process as p,win32ui,ctypes
from pathlib import Path
from PIL import Image
with tempfile.TemporaryDirectory() as tmp:
    import json,threading,http.server
    received=[]
    class Mock(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            received.append(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
            self.send_response(200)
            self.send_header('Content-Type','application/json')
            for name,amount in [('limit-tokens',5000),('remaining-tokens',3270),('limit-requests',60),('remaining-requests',52)]:
                self.send_header('x-ratelimit-'+name,str(amount))
            self.end_headers()
            self.wfile.write(b'{"usage":{"prompt_tokens":125,"completion_tokens":75},"choices":[{"message":{"content":"Local reply received"}}]}')
    server=http.server.HTTPServer(('127.0.0.1',0),Mock)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    for step in range(2):
      app=subprocess.Popen([str(Path('VelaBlood.exe').resolve())],env=dict(os.environ,LOCALAPPDATA=tmp),stdout=subprocess.PIPE,stderr=subprocess.PIPE)
      try:
        wins=[]
        for _ in range(150):
            if app.poll()!=None:raise RuntimeError((app.returncode,app.stderr.read()[-900:]))
            g.EnumWindows(lambda w,_:wins.append(w) if p.GetWindowThreadProcessId(w)[1]==app.pid and g.IsWindowVisible(w) and g.GetWindowText(w)=='Vela' else None,None)
            if wins:break
            time.sleep(.1)
        assert wins
        h=wins[0]
        assert g.SendMessage(h,127,1,0) or g.GetClassLong(h,-14), "Missing application icon"
        def snap(name):
            time.sleep(.55)
            _,_,w,b=g.GetClientRect(h)
            handle=g.GetDC(h);src=win32ui.CreateDCFromHandle(handle);dc=src.CreateCompatibleDC()
            bmp=win32ui.CreateBitmap();bmp.CreateCompatibleBitmap(src,w,b);dc.SelectObject(bmp)
            ctypes.windll.user32.PrintWindow(h,dc.GetSafeHdc(),3)
            im=Image.frombuffer('RGB',(w,b),bmp.GetBitmapBits(True),'raw','BGRX',0,1)
            print(name,w,b,im.getextrema())
            im.save(name+'.png')
            dc.DeleteDC();g.DeleteObject(bmp.GetHandle());g.ReleaseDC(h,handle)
        def click(x,y):
            for m in (512,513,514):
                g.PostMessage(h,m,int(m==513),x|(y<<16))
                time.sleep(.045)
        if not step:
            snap('blood-home')
            click(127,45)
            snap('blood-appearance')
            click(460,160)
            snap("blood-midnight")
            click(280,273)
            snap('blood-forest')
            click(820,339)
            click(882,387)
            click(755,435)
            snap('blood-reading')
            click(1010,48)
            click(283,382)
            snap('blood-providers')
            click(60,256)
            snap('blood-api')
            click(1010,48)
            click(720,272)
            snap('blood-git')
        else:
            time.sleep(.8)
            click(860,380)
            time.sleep(.8)
            snap('blood-chat')
            click(45,45)
            snap('blood-threads')
            click(72,659)
            snap('blood-usage')
            click(1001,102)
            snap('blood-limits')
            usage=Image.open('blood-usage.png')
            limits=Image.open('blood-limits.png')
            assert usage.crop((300,145,1050,450)).tobytes()!=limits.crop((300,145,1050,450)).tobytes()
            assert limits.getpixel((500,274))!=limits.getpixel((1030,274))
        g.PostMessage(h,16,0,0);assert app.wait(timeout=5)==0
        path,=Path(tmp).glob('VelaBlood/*.json')
        data=json.loads(path.read_text(encoding='utf8'))
        assert data['theme']==4,data['theme']
        reading=json.loads(Path(str(path)+'.reading').read_text())
        assert reading==dict(face=2,spacing=2,measure=1),reading
        if not step:
            data['provider']=5
            data['profiles'][5]=dict(model='local',url=f'http://127.0.0.1:{server.server_port}/v1/chat/completions',key='')
            data['drafts']=['test from private desktop']
            path.write_text(json.dumps(data),encoding='utf8')
        else:
            assert received and received[0]['messages'][0]['content']=='test from private desktop',received
            assert 'Local reply received' in data['logs'][0][-1]['text'],data['logs']
            meter=json.loads(Path(str(path)+'.usage').read_text())[5]
            assert (meter['input'],meter['output'],meter['calls'],meter['tokens'],meter['priced'])==(125,75,1,5000,0),meter
            print('Session restored and local chat verified')
      finally:
        if app.poll()==None:app.kill();app.wait()

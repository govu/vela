"""Run Windows UI checks on a private desktop. Never activate it."""
import os, sys, uuid, subprocess
import win32process as proc, win32event, win32service, win32con
name='VelaCheck'+uuid.uuid4().hex
desktop=win32service.CreateDesktop(name,0,win32con.GENERIC_ALL,None)
si=proc.STARTUPINFO()
si.lpDesktop='WinSta0\\'+name
si.dwFlags=win32con.STARTF_USESHOWWINDOW
si.wShowWindow=0
bootstrap="""import sys,runpy,ctypes as c
sys.stdout=sys.stderr=open('headless.log','w',encoding='utf8',buffering=1)
u=c.windll.user32
buf=c.create_unicode_buffer(256)
assert u.GetUserObjectInformationW(u.GetThreadDesktop(c.windll.kernel32.GetCurrentThreadId()),2,buf,512,None)
assert buf.value==sys.argv.pop(1),buf.value
print('Private desktop',buf.value)
runpy.run_path('blood-smoke.py',run_name='__main__')
"""
cmd=subprocess.list2cmdline([sys.executable,'-X','utf8','-c',bootstrap,name,*sys.argv[1:]])
hp,ht,*_=proc.CreateProcess(None,cmd,None,None,True,win32con.CREATE_NO_WINDOW,None,os.getcwd(),si)
win32event.WaitForSingleObject(hp,win32event.INFINITE)
print(open('headless.log',encoding='utf8').read().encode('ascii','replace').decode())
sys.exit(proc.GetExitCodeProcess(hp))

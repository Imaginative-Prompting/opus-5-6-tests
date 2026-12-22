# starts src/final.py in its own session, so that it goes on after the shell that started it is gone.   python3 src/start.py
import subprocess; p=subprocess.Popen(['python3','src/final.py'],stdin=subprocess.DEVNULL,stdout=open('work/runner.log','a'),stderr=subprocess.STDOUT,start_new_session=True); open('work/runner.pid','w').write(str(p.pid)); print('runner',p.pid)

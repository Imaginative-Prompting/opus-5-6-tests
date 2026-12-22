s=open('tests/scoreA.py').read().replace(' put(at,p,v,pan)\ndef six',' put(at,p,v*(.795 if bass else 1.0),pan)\ndef six')
s=s.replace("  p+=oscillator(j*f,t,R.normal())*e*[1,.59,.18,.32,.11,.05][i]","""  phi=R.normal()
  if i<2 and not glass:phi=[-.25,.38][i]
  p+=oscillator(j*f,t,phi)*e*[.88,.49,.18,.32,.11,.05][i]""")
s=s.replace("# Early reflections and tail","""# Answer the bars on a tremolo of paired strings. Slightly different tuning on the two courses.
def mandolin(t0,n,span,amp):
 q=0
 while q<span:
  tt=seconds(.246)
  pitch=hz(n)
  p=.047*hiss(tt,3320,3.7)*env(tt,.00033,.012)
  for j in range(1,10):
   for mult in [1.0023,.9984]:
    h=oscillator(pitch*j*mult*(1+.00007*j*j),tt,pi*R.uniform(-.12,.12))
    p+=h*(np.sin(j*.72)/(j**.94))*env(tt,.003,.065/j**.32,.068)
  p=band(p,230,5700)
  level=(.41+.59*np.sin(pi*q/span))
  put(t0+q,p,level*amp*R.uniform(.8,1.15),-.53)
  q+=R.uniform(.077,.097)
for tt,n,span,v in [(2.584,66,.23,.017),(2.815,69,.33,.019),(3.19,71,.75,.023),(4.01,69,.19,.018),(4.2,66,.20,.024),(4.4,62,.3,.019),(4.81,64,.31,.018),(5.122,68,.24,.022),(5.4,71,.24,.025),(11.21,62,.16,.014),(11.425,64,.15,.019),(11.62,66,.16,.019),(11.8,69,.18,.021),(12.01,71,.43,.023),(12.2,74,.67,.022)]:
 mandolin(tt,n,span,v)
# The tail of the score drops away for the swallow
time=seconds(duration)
duck=1.-.24*np.minimum(np.clip((time-5.25)*2.8,0,1),np.clip((9.03-time)*1.5,0,1))
music*=duck[:,None]
foley*=(1+.18*np.minimum(np.clip((time-4.76)*6,0,1),np.clip((11.-time)*4,0,1)))[:,None]
# Early reflections and tail""")
s=s.replace("music*=.81","music*=.78")
s=s.replace("sf.write('mix.wav',track","sf.write('tests/soundtrack.wav',track")
open('score.py','w').write(s)

p='film.py'
s=open(p).read().replace('if t<2.69:doors(t)','doors(t)').replace('if v>.04:', 'if True:').replace('sleeve(-305,351,-595-240*v,784-351*v,130,101,True)','sleeve(-248-19*v,377-26*v,-359-427*v,886-439*v,129,101,True)').replace('sleeve(267,316,440+241*v,808-411*v,119,115,True)','sleeve(211+27*v,372-44*v,294+442*v,808-411*v,119,115,True)').replace('extra(-1751+611*t,1645,2.16,t*.93','extra(-449+566*t,1645,2.16,t*.93').replace('d.layer(14,closepass)','d.layer(22,closepass)').replace('P([(710,973),(1190,973),(1459,1920),(124,2000)],L(760,974,609,1840,\'28193887\',\'4a315510\'))','''for x in [835+128*min(0,T+.29),1123+590*max(0,-T)]:
            w=141+71*sm(T,.27,-.45)
            wash(x-81,1248,w,440,'38153468',.27)
            wash(x,981,w,40,'21133bb8')''').replace('v=sm(t,.19,.87)','v=sm(t,.16,.87)').replace('a=(.73-.088*i)*(1-k)+k*(.11-.1*i)','a=(.16-.044*i)*(1-k)+k*(.05-.055*i)').replace('tipy=lerp(19+i*1.3,3,k)','tipy=lerp(15+i*4,4,k)').replace('tipx=lerp(11,23+3*i,k)','tipx=lerp(16,23+2*i,k)').replace('P([(-9,3),(4,-4,6,-5,12,-4),(tipx+7,-2,tipx+3,tipy),(tipx,tipy+5,tipx-6,tipy+2),(tipx-8,tipy-2,9,6),(6,4,0,6,-5,7)]', 'P([(-9,3),(4,-4,6,-5,11,-4),(tipx+5,-3,tipx+4,tipy),(tipx+2,tipy+5,tipx-3,tipy+3),(tipx-5,tipy-1,9,6),(6,4,0,6,-5,7)]').replace('with G(15+7*i,10-i*6.3','with G(10+9*i,8-i*6.3').replace('(59,8-14*v),(69,14-17*v,48,19-24*v)','(46,8-14*v),(57,14-17*v,48,19-24*v)').replace('hand draws','hand draws')
open(p,'w').write(s)
p='terminal.py'
s=open(p).read().replace('592*opening','730*opening').replace("    aircraft(310-57*t,45+9.8*t,.31,-.095,True) if False else None\n","")
open(p,'w').write(s)
p='keepsake.py'
s=open(p).read().replace('        # Dad in','''        P("M-176 70 L-175 191 Q-201 223 -164 262 L-127 264 L-114 103","fda071",ink,3)
        P("M-180 178 L-133 184 L-125 232 L-185 229","fff2be",ink,3)
        P("M-187 214 Q-244 247 -216 272 L-141 270 Q-126 263 -128 221","b12c39",ink,4)
        # Dad in''').replace('        P("M-176 70','        P("M-176 70').replace('        # Dad in a sailor', '        # Dad in a sailor')
# her leg sits over his shirt
s1=s.index('        P("M-176 70')
s2=s.index('        # Dad in')
q=s[s1:s2];s=s[:s1]+s[s2:];s=s.replace("        P('M-71 107",q+"        P('M-71 107")
s=s.replace('with G(-51,-210,-.765,.18,.702):','''with G(-51,-210,-.713,.18,.646):
            for x in (-179,150):
                E(x,-85,65,81,"382034",ink,4)
                E(x,-67,52,63,"52253a")
                E(x*.92,-35,21,19,"ff6641",ink,3)''')
open(p,'w').write(s)

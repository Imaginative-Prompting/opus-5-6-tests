"""first arrangement test: whole car panels on the robot skeleton"""
import sys, json, numpy as np; sys.path.insert(0, 'src')
from xform import *
J = dict(pelvis=(0, 0, 3.55), hip=(0, .42, 3.45), knee=(.06, .62, 1.95), ankle=(-.06, .72, .52), waist=(0, 0, 3.9), chest=(0, 0, 4.4), neck=(-.05, 0, 5.75), shoulder=(-.05, 1.18, 5.35), elbow=(-.14, 1.48, 4.05), wrist=(.10, 1.50, 2.85), head=(.05, 0, 6.25))
P = {}
def put(names, M):
    for n in names: P[n] = M.tolist()
# chest: nose keeps orientation; centre of nose block about (1.95,0,.37)
yaw = about((2.2, 0, .4), R('z', -7))
N = T(.62-2.10, .05, 4.92-.37)@yaw
put(['nose', 'lip', 'ci_duct', 'si_duct', 'hl_glass', 'hl_bucket', 'drl', 'drl2', 'hl_proj', 'hl_ring', 'hl_bezel', 'ci_mesh', 'si_fins', 'ci_blade', 'splitter', 'stays'], N)
# hood: hinge at its front edge (2.10,0,.60), pitch rear up
put(['hood', 'hoodvent'], N@T(.02, 0, .02)@about((2.08, 0, .60), R('y', 38)@R('x', -6)))
# fender -> shoulder
F = T(-.02, 1.50, 5.48)@R('x', -24)@R('y', -18)@T(-1.30, -.80, -.62)
put(['fender'], F)
# front wheel behind the shoulder
P['wheelF'] = (T(-.42, 1.46, 5.40)@R('x', -10)).tolist()
# door -> wing: paint forward, front edge inboard, raised
D = T(-.72, .62, 5.35)@R('x', 48)@R('z', -78)@T(-.80, -.86, -.55)
put(['door', 'handle', 'sideglass', 'mirror', 'mirrorglass'], D)
# rear cabin buttress -> thigh front
put(['rearcab'], T(.34, .52, 2.75)@R('y', 90)@R('z', 0)@T(1.15, -.42, -1.0))
# quarter -> shin
put(['quarter', 'fuel', 'intake_duct'], T(.10, .80, 1.35)@R('z', -50)@R('y', 90)@T(1.10, -.80, -.62))
P['wheelR'] = (T(-.42, .95, 1.15)@R('z', 0)).tolist()
# tail -> foot
put(['tail', 'tl_glass', 'tl_bucket', 'rp_duct', 'difpanel', 'dif_tun', 'tail_bar', 'tail_seg', 'rp_mesh', 'strakes', 'exhaust'], T(.42, .78, .40)@R('y', 180+38)@T(2.15, -.45, -.60))
put(['skirt', 'blade'], T(.0, 1.72, 3.45)@R('y', -90)@T(-.0, -.92, -.15))
put(['roof', 'screen'], T(-.75, 0, 4.7)@R('y', -80)@T(-.1, 0, -1.0))
json.dump(dict(J=J, P=P), open('work/place.json', 'w'))

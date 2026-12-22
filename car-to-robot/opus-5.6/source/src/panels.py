"""where every real car piece ends up on the robot. transforms map CAR coordinates -> robot rest-pose world (left side)."""
import numpy as np
from xform import *
from robot import BL, BC, J, finger_bones
import head; finger_bones(); head.head_bones(BL, BC['head'])
G = {}          # group -> dict(names, bone, M)
def grp(name, names, bone, M): G[name] = dict(names=names, bone=bone, M=M)
def near(p, m, spread=0, c=(0, 0, 0)): return m
# --- chest: nose block. rotates only a few degrees, each half yawed outward and slid apart
N = T(.66-2.10, .045, 4.90-.37)@about((2.25, 0, .4), R('z', -8))@about((2.0, .5, .4), R('y', -3))
grp('nose', ['nosea', 'noseb', 'lip', 'ci_duct', 'si_duct', 'ci_mesh', 'si_fins', 'ci_blade', 'splitter', 'stays'], 'chest', N)
grp('headlight', ['hl_glass', 'hl_bucket', 'drl', 'drl2', 'hl_proj', 'hl_ring', 'hl_bezel'], 'chest', N@T(.012, 0, .008))
H = N@T(.035, .012, .030)@about((2.08, 0, .60), R('y', 41)@R('x', -7))
grp('hoodf', ['hooda'], 'chest', H); grp('hoodr', ['hoodb', 'hoodvent'], 'chest', H@about((1.55, 0, .71), R('y', -9))@T(-.018, .006, .020))
# --- shoulders
F = T(.06, 1.62, 5.50)@R('z', -46)@R('x', -6)@T(-1.38, -.82, -.34)              # the car's whole front corner, wheel in its arch, faces front and out
grp('fendert', ['fenderba', 'fenderbb'], 'pauld', F); grp('fenderr', ['fenderaa', 'fenderab'], 'uarm', BL['uarm']@R('z', -34)@T(.0, .245, -.66)@T(-.78, -.93, -.50))
# --- wings: upper door + glass + mirror
D = T(-.74, .50, 5.30)@R('x', 50)@R('z', -80)@T(-.86, -.86, -.62)
grp('doorup', ['doorba', 'doorbb', 'handle'], 'wing', D); grp('sideglass', ['sideglass'], 'wing', D@T(0, .0, .01)); grp('mirror', ['mirror', 'mirrorglass'], 'wing', D)
# --- forearms: lower door skins + skirts
def fa(px, rot, off): return BL['farm']@off@rot@T(*[-q for q in px])
grp('doorlof', ['dooraa'], 'farm', fa((.45, .93, .36), R('z', 0)@R('y', 90)@R('x', 0), R('z', -36)@T(.05, .292, -.36)))
grp('doorlor', ['doorab'], 'farm', fa((-.18, .92, .40), R('y', 90), R('z', -36)@T(.02, .280, -.80)))
grp('skirt', ['skirt'], 'farm', fa((.0, .93, .15), R('z', 180)@R('y', -90), T(-.10, .215, -.60)@R('z', 34))); grp('blade', ['blade'], 'farm', fa((.0, .97, .10), R('z', 180)@R('y', -90), T(-.17, .17, -.52)@R('z', 60)))
# --- thighs: rear cabin halves with louvres
TH = BL['thigh']@T(.292, .07, -.58)@R('z', 24)@R('y', 87)@T(1.24, -.33, -1.02)
grp('rearcabf', ['rearcabb'], 'thigh', TH); grp('rearcabr', ['rearcaba'], 'thigh', TH@T(-.02, 0, .012)); grp('louvres', ['louvres', 'louv_well'], 'thigh', TH@T(0, 0, -.012))
# --- shins: quarter panel pieces around the calf
def sn(px, rot, off): return BL['shin']@off@rot@T(*[-q for q in px])
Q = BL['shin']@T(.10, .10, -.60)@R('z', -52)@R('y', 90)@T(1.12, -.80, -.62)
grp('q_front', ['quarteraba', 'quarterabb', 'intake_duct', 'fuel'], 'shin', Q@T(.03, .015, .0))
grp('q_top', ['quarterbba', 'quarterbbb'], 'shin', Q@T(0, .03, .035))
grp('q_rear', ['quarterbaa', 'quarterbab'], 'shin', Q@T(-.04, .01, 0))
# --- feet: tail halves pitch right over, ducktail lip becomes the toe
FT = BL['foot']@T(.44, .02, -.17)@R('y', 180+36)@T(2.13, -.46, -.56)
grp('tail', ['tailbba', 'tailbbb', 'rp_mesh', 'exhaust'], 'foot', FT); grp('tailtop', ['tailbaa', 'tailbab'], 'foot', FT); grp('taillight', ['tl_glass', 'tail_bar', 'tail_seg'], 'foot', FT)
grp('tailstrip', ['tailaba'], 'shin', BL['shin']@T(-.20, .10, -1.02)@R('y', 180)@T(1.62, -.92, -.32))
grp('diffuser', ['difpanela', 'difpanelb'], 'foot', FT@T(.02, 0, .02))
# --- back: roof and screens fold into a spine pack
RB = T(-.64, .02, 5.36)@R('y', -84)@T(.10, 0, -1.08)
grp('roofr', ['roofba', 'roofbb'], 'chest', RB); grp('rooff', ['roofaa', 'roofab'], 'chest', T(-.07, 0, 0)@RB@about((.10, 0, 1.09), R('y', 150))); grp('screen', ['screen'], 'chest', T(-.10, 0, -.02)@RB@about((.13, 0, 1.09), R('y', 158)))
WHEEL = {'F': ('pauld', F@T(1.38, .775, .34)), 'R': ('shin', BL['shin']@T(-.26, .47, -.62)@R('z', 6))}

"""One local frame for everything.
Source data is NY State Plane feet (EPSG:2263) or lat/lon. Local frame is metres, right handed, y up:
  +x = crosstown east (towards 6th Av), -z = uptown (along the avenues), origin on 7th Av at W 45 St.
The Manhattan grid is turned about 29 degrees from true north; ROT is measured from the 7th Av centreline."""
import math
from pyproj import Transformer
FT = 0.3048006096012192
_ll = Transformer.from_crs(4326, 2263, always_xy=True)
# set by tools/calibrate (7 Av centreline, 42 St to 50 St)
O = (988256.0, 215430.0)
ROT = math.radians(28.99)
_c, _s = math.cos(ROT), math.sin(ROT)
def sp(x, y):
    """state plane feet -> local (x, z) metres"""
    dx, dy = (x - O[0]) * FT, (y - O[1]) * FT
    return (dx * _c - dy * _s, -(dx * _s + dy * _c))
def ll(lon, lat):
    return sp(*_ll.transform(lon, lat))

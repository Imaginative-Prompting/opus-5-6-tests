import sys, os; sys.path.insert(0, os.path.abspath('src'))
import blu, bpy, mats, carload
blu.clear(); blu.gpu(96, (1920, 760)); blu.world((.40, .46, .55), .55); blu.area((0, -5, 4), (2.2, 0, -.5), 2, 420, (1, .82, .62)); blu.area((6, -3, 1.5), (2.2, 0, -.5), 3, 160, (.7, .85, 1)); blu.area((2, 1.5, 3), (2.2, 0, -.5), 3, 120)
carload.load('work/kit.npz', side=False); blu.camera((2.25, -6.2, -.1), (2.25, 0, -.58), 46); os.makedirs('work/rob', exist_ok=True); blu.render('work/rob/kit.png')

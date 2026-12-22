"""Master configuration for the Airport Arrivals Hug film."""
import os

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX_DIR = os.path.join(ROOT_DIR, "textures")
WORK_DIR = os.path.join(ROOT_DIR, "work")
CACHE_DIR = os.path.join(WORK_DIR, "caches")
FRAMES_DIR = os.path.join(ROOT_DIR, "frames")
OUT_DIR = os.path.join(ROOT_DIR, "out")

for d in (TEX_DIR, WORK_DIR, CACHE_DIR, FRAMES_DIR, OUT_DIR):
    os.makedirs(d, exist_ok=True)

FPS = 24
TOTAL_FRAMES = 816  # 34.0 seconds @ 24fps
RES_X = 1920
RES_Y = 1080

# Key timeline beats (frames @ 24fps)
BEAT = {
    "door_open_start": 56,
    "door_open_end": 104,
    "arthur_spot": 132,        # Arthur spots Maya through the open doors
    "maya_emerge": 164,        # Maya clears the sliding doors
    "maya_spot": 196,          # Maya spots Arthur in the crowd
    "suitcase_release": 216,   # Maya lets go of her rolling suitcase
    "maya_run_start": 218,     # Maya breaks into an eager hurried run
    "arthur_step_out": 244,    # Arthur steps eagerly forward
    "bouquet_drop": 258,       # Arthur lets the kraft-paper bouquet slip from his fingers
    "hug_impact": 296,         # Chest-to-chest physical impact!
    "arthur_catch_step": 304,  # Arthur's right foot plants half a step back absorbing her weight
    "arms_locked": 324,        # Both pairs of arms tightly closed around backs
    "weight_settle": 356,      # Combined weight rocks back then settles into slow coupled sway
    "hand_clench_start": 432,  # Shot 6: Arthur's fingers clench deeper into her golden coat
    "hand_clench_peak": 484,
    "face_nuzzle_start": 524,  # Shot 7: Maya exhales & buries face deeper into his shoulder/scarf
    "face_nuzzle_peak": 584,
    "maya_grip_tighten": 636,  # Shot 8: Maya's hands grip tighter on Arthur's navy coat back
    "fade_out_start": 792,
    "fade_out_end": 816,
}

# Shot list: (id, name, start_frame, end_frame, camera_name, lens_mm)
SHOTS = [
    (1, "shot01_the_wait",       1,   96,  "Cam_01_Wait",        35.0),
    (2, "shot02_searching",      97,  168, "Cam_02_ArthurCU",    85.0),
    (3, "shot03_through_doors",  169, 240, "Cam_03_MayaMed",     65.0),
    (4, "shot04_closing_in",     241, 312, "Cam_04_SideTrack",   50.0),
    (5, "shot05_impact_embrace", 313, 416, "Cam_05_EmbraceArc",  64.0),
    (6, "shot06_hands_fabric",   417, 504, "Cam_06_HandsMacro",  105.0),
    (7, "shot07_face_shoulder",  505, 616, "Cam_07_FaceClose",   100.0),
    (8, "shot08_her_hands",      617, 696, "Cam_08_HerHands",    88.0),
    (9, "shot09_holding_on",     697, 816, "Cam_09_Pullback",    40.0),
]

# World layout constants (meters, Z up)
WORLD = {
    "door_y": 7.4,             # Automatic Arrivals sliding glass doors plane
    "barrier_y": 1.85,         # Waiting crowd glass/steel barrier plane
    "curtain_wall_x": -6.8,    # Giant rainy twilight glass facade on the left
    "right_wall_x": 8.5,       # Interior terminal wall / shops / signage right
    "ceiling_z": 5.4,          # Architectural ceiling height
    "hug_pos": (-0.30, 1.18),  # (X, Y) world center where they embrace
}

# Color palette (linear-friendly RGB tuples for reference)
PALETTE = {
    "arthur_coat": (0.045, 0.068, 0.115),     # Deep slate-navy heavy wool
    "arthur_sweater": (0.76, 0.71, 0.62),     # Warm oatmeal cream cable knit
    "arthur_scarf": (0.34, 0.065, 0.085),     # Deep burgundy/wine ribbed knit
    "arthur_pants": (0.09, 0.095, 0.105),     # Charcoal wool trousers
    "arthur_shoes": (0.14, 0.085, 0.055),     # Worn espresso leather
    "maya_coat": (0.64, 0.41, 0.11),          # Rich honey-ochre / golden mustard wool
    "maya_scarf": (0.84, 0.79, 0.70),         # Soft warm cream knit
    "maya_pants": (0.06, 0.08, 0.13),         # Deep indigo jeans
    "maya_boots": (0.12, 0.075, 0.05),        # Dark chestnut ankle boots
    "suitcase": (0.075, 0.24, 0.28),          # Scuffed vintage deep-teal hardshell
}

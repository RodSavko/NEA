#import pygame as pg


class Move:

    def __init__(self, name, command, priority,startup,active,recovery,hitbox = 0, lungex = 0, lungey = 0, knockbackx=0,knockbacky=0,damage=0,stun=0, y_offset = 50, startstates = ("idle","crouch","walking"), jugglecost = 0,):
        self.name = name
        self.command = command
        self.priority = priority
        self.startup =  startup
        self.active = active
        self.recovery = recovery
        self.hitbox = hitbox
        self.total = self.startup + self.active + self.recovery
        self.lungex = lungex
        self.lungey = lungey
        self.knockbackx = knockbackx
        self.knockbacky = knockbacky
        self.damage = damage
        self.stun = stun
        self.y_offset = y_offset
        self.startstates = startstates
        self.jugglecost = jugglecost

# =========================
# NORMAL ATTACKS
# priority = 1
# =========================

st_lp = Move(
    "st lp",
    "i",
    1,
    4, 3, 8,
    (38, 20),
    0, 0,
    10, 0,
    20, 3,
    25,
    ("idle")
)

st_mp = Move(
    "st mp",
    "j",
    1,
    5, 4, 9,
    (45, 22),
    0, 0,
    15, 0,
    100, 11,
    50,
    ("idle")
)

st_lk = Move(
    "st lk",
    "k",
    1,
    4, 3, 8,
    (27, 35),
    0, 0,
    10, 0,
    30, 3,
    170,
    ("idle")
)

st_mk = Move(
    "st mk",
    "l",
    1,
    6, 4, 12,
    (75, 20),
    0, 0,
    15, 0,
    80, 7,
    100,
    ("idle")
)


cr_lp = Move(
    "cr lp",
    "i",
    1,
    3, 3, 6,
    (35, 17),
    0, 0,
    8, 0,
    20, 3,
    50,
    ("crouch")
)

cr_mp = Move(
    "cr mp",
    "j",
    1,
    5, 4, 7,
    (40, 22),
    0, 0,
    15, 0,
    90, 7,
    48,
    ("crouch")
)

cr_lk = Move(
    "cr lk",
    "k",
    1,
    3, 5, 8,
    (50, 13),
    0, 0,
    8, 0,
    30, 3,
    200,
    ("crouch")
)

cr_mk = Move(
    "Crouching Medium Kick",
    "l",
    1,
    7, 5, 16,
    (48, 15),
    0, 0,
    18, 0,
    80, 7,
    70,
    ("crouch")
)


# =========================
# HEAVY ATTACKS
# priority = 2
# =========================

st_hp = Move(
    "st hp",
    "j",
    2,
    11, 3, 18,
    (43, 28),
    0, 0,
    25, 0,
    130, 13,
    15,
    ("walking",)
)

st_hk = Move(
    "st hk",
    "l",
    2,
    7, 8, 18,
    (30, 60),
    0, 0,
    25, 0,
    140, 13,
    -80,
    ("walking")
)

cr_hp = Move(
    "cr hp",
    "j",
    2,
    6, 6, 21,
    (20, 50),
    0, 0,
    25, 20,
    130, 13,
    -150,
    ("crouch",)
)

cr_hk = Move(
    "cr hk",
    "l",
    2,
    8, 7, 20,
    (55, 15),
    0, 0,
    30, -5,
    100, 12,
    150,
    ("crouch",)
)


# =========================
# COMMAND NORMALS
# priority = 3
# Cannot start from idle
# =========================

sakotsu_wari = Move(
    "sakotsu wari",
    "i",
    3,
    7, 5, 25,
    (35, 60),
    0, 0,
    15, 15,
    100, 16,
    20,
    ("walking",)
)

kyuubi_kudaki = Move(
    "kyuubi kudaki",
    "k",
    3,
    12, 8, 25,
    (45, 25),
    0, 0,
    25, 8,
    120, 16,
    100,
    ("walking",)
)
j_lp = Move(
    "ju lp",
    "i",
    1,
    4, 8, 0,
    (30, 25),
    0, 0,
    10, 0,
    25, 3,
    40,
    ("airborne")
)

j_mp = Move(
    "ju mp",
    "j",
    1,
    3, 9, 0,
    (38, 30),
    0, 0,
    15, 0,
    90, 7,
    40,
    ("airborne")
)

j_mk = Move(
    "ju mk",
    "k",
    1,
    6, 8, 0,
    (45, 30),
    0, 0,
    15, 0,
    85, 7,
    80,
    ("airborne")
)
j_hk = Move(
    "ju hk",
    "l",
    1,
    12, 6, 0,
    (50, 35),
    0, 0,
    20, 0,
    120, 11,
    85,
    ("airborne")
)

dashbackwards = Move("dash backwards","44",3,0,15,0, 0, -15)
dashforwards = Move("dash forwards","66",3,0,15,0,0,15)
jump = Move("jump", "8",1,3,1,0,0,0,35, startstates=("idle","walking"))


MoveList = (st_lp,cr_lp,st_mp,st_hp,cr_hp,st_lk,cr_lk,st_mk,st_hk,cr_hk,sakotsu_wari,kyuubi_kudaki,dashbackwards,dashforwards,jump,j_lp,j_mp,j_mk,j_hk)





    
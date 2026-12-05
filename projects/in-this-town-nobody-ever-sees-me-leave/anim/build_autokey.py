#!/usr/bin/env python3
"""
build_autokey.py — anim/autokey.json for `in-this-town-nobody-ever-sees-me-leave`.

Channel identity: in-this-town (mc-pixel captions at y 0.715, InThisTownMusic.aac, 0-1 cut max).
Camera brain: cam_director.py shot presets, chained from the previous live pose, one hard cut only.
Every beat sits in its own physical pocket so SCENE_REUSE can never trigger.

Act words in `f: "@word"` are resolved by autokey.py against the word-aligned narration.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

CAST = {
    "kid":   {"mob": "player", "skin": "wide/itt_red", "h": 1.8, "motion": "vanilla"},
    "mayor": {"mob": "villager", "overlays": ["type/plains", "profession/cartographer"], "h": 1.95},
    "lum":   {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "farmer":{"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "smith": {"mob": "villager", "overlays": ["type/plains", "profession/toolsmith"], "h": 1.95},
    "w1":    {"mob": "villager", "overlays": ["type/plains", "profession/butcher"], "h": 1.95},
    "w2":    {"mob": "villager", "overlays": ["type/plains", "profession/cleric"], "h": 1.95},
    "w3":    {"mob": "villager", "overlays": ["type/plains", "profession/weaponsmith"], "h": 1.95},
}

SHOTS = {
 "01": {
  "set": "town-gate",
  "cam": {
   "subject": "kid",
   "shot": "wide",
   "azimuth": -12,
   "azimuthTo": 8,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 52,
   "fovTo": 46,
   "blend": 0.4
  },
  "figs": {
   "kid": {
    "at": [
     0.6,
     0.0,
     9.5
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "kid": [
    {
     "kind": "wave",
     "f": 6,
     "len": 22
    },
    {
     "kind": "talk",
     "f": 20,
     "len": 46
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "kid"
    }
   ],
   "open": True
  },
  "tags": []
 },
 "02": {
  "set": "town-gate",
  "cam": {
   "subject": "kid",
   "shot": "wide",
   "azimuth": 10,
   "azimuthTo": -8,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 52,
   "fovTo": 46,
   "blend": 0.4
  },
  "figs": {
   "kid": {
    "at": [
     0.6,
     0.0,
     9.5
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "kid": [
    {
     "kind": "talk",
     "f": 2,
     "len": 70
    },
    {
     "kind": "lift",
     "f": "@torches",
     "len": 34
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "kid"
    }
   ],
   "open": True
  },
  "tags": []
 },
 "03": {
  "set": "town-gate",
  "cam": {
   "subject": "mayor",
   "shot": "medium",
   "azimuth": 0,
   "azimuthTo": 8,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 48,
   "fovTo": 44,
   "blend": 0.4
  },
  "figs": {
   "mayor": {
    "at": [
     0.6,
     0.0,
     12.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "mayor": [
    {
     "kind": "talk",
     "f": 2,
     "len": 40
    }
   ],
   "kid": [
    {
     "kind": "talk",
     "f": 20,
     "len": 30
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "mayor"
    }
   ],
   "open": True
  }
 },
 "04": {
  "set": "town-gate",
  "cam": {
   "subject": "mayor",
   "shot": "medium",
   "azimuth": 6,
   "azimuthTo": -6,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 46,
   "fovTo": 40,
   "blend": 0.4
  },
  "figs": {
   "mayor": {
    "at": [
     0.6,
     0.0,
     12.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "mayor": [
    {
     "kind": "talk",
     "f": 2,
     "len": 40
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "mayor"
    }
   ],
   "open": True
  },
  "tags": []
 },
 "05": {
  "set": "town-dawn",
  "cam": {
   "subject": "mayor",
   "shot": "medium",
   "azimuth": 12,
   "azimuthTo": -10,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 48,
   "fovTo": 42,
   "blend": 0.36
  },
  "figs": {
   "mayor": {
    "at": [
     0.6,
     0.0,
     8.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "kid": [
    {
     "kind": "talk",
     "f": 2,
     "len": 56
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "mayor"
    }
   ],
   "open": True
  },
  "tags": [],
  "cut": True
 },
 "06": {
  "set": "night-road",
  "cam": {
   "subject": "kid",
   "shot": "wide",
   "azimuth": -14,
   "azimuthTo": 10,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 54,
   "fovTo": 48,
   "blend": 0.4
  },
  "figs": {
   "kid": {
    "at": [
     0.6,
     0.0,
     20.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "kid": [
    {
     "kind": "talk",
     "f": 2,
     "len": 64
    }
   ]
  },
  "tags": [
   "lead:kid"
  ],
  "compose": {
   "see": [
    {
     "id": "kid"
    }
   ],
   "open": True
  }
 },
 "07": {
  "set": "night-road",
  "cam": {
   "subject": "kid",
   "shot": "medium",
   "azimuth": 8,
   "azimuthTo": -8,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 48,
   "fovTo": 42,
   "blend": 0.4
  },
  "figs": {
   "kid": {
    "at": [
     0.6,
     0.0,
     26.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "kid": [
    {
     "kind": "talk",
     "f": 2,
     "len": 60
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "kid"
    }
   ],
   "open": True
  },
  "tags": []
 },
 "08": {
  "set": "night-road",
  "cam": {
   "subject": "kid",
   "shot": "wide",
   "azimuth": -12,
   "azimuthTo": 12,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 54,
   "fovTo": 48,
   "blend": 0.4
  },
  "figs": {
   "kid": {
    "at": [
     0.6,
     0.0,
     30.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "kid": [
    {
     "kind": "talk",
     "f": 2,
     "len": 60
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "kid"
    }
   ],
   "open": True
  },
  "tags": []
 },
 "09": {
  "set": "night-road",
  "cam": {
   "subject": "kid",
   "shot": "medium",
   "azimuth": 12,
   "azimuthTo": -10,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 48,
   "fovTo": 42,
   "blend": 0.4
  },
  "figs": {
   "kid": {
    "at": [
     0.6,
     0.0,
     30.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "kid": [
    {
     "kind": "talk",
     "f": 2,
     "len": 60
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "kid"
    }
   ],
   "open": True
  },
  "tags": []
 },
 "10": {
  "set": "night-road",
  "cam": {
   "subject": "lum",
   "shot": "medium",
   "azimuth": 6,
   "azimuthTo": -6,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 46,
   "fovTo": 40,
   "blend": 0.4
  },
  "figs": {
   "lum": {
    "at": [
     0.6,
     0.0,
     34.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "lum": [
    {
     "kind": "talk",
     "f": 2,
     "len": 54
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "lum"
    }
   ],
   "open": True
  },
  "tags": []
 },
 "11": {
  "set": "night-road",
  "cam": {
   "subject": "lum",
   "shot": "wide",
   "azimuth": -10,
   "azimuthTo": 10,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 52,
   "fovTo": 48,
   "blend": 0.4
  },
  "figs": {
   "lum": {
    "at": [
     0.6,
     0.0,
     34.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "lum": [
    {
     "kind": "talk",
     "f": 2,
     "len": 56
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "lum"
    }
   ],
   "open": True
  },
  "tags": []
 },
 "12": {
  "set": "night-road",
  "cam": {
   "subject": "kid",
   "shot": "medium",
   "azimuth": 12,
   "azimuthTo": -10,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 48,
   "fovTo": 42,
   "blend": 0.36
  },
  "figs": {
   "kid": {
    "at": [
     0.6,
     0.0,
     30.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "kid": [
    {
     "kind": "talk",
     "f": 2,
     "len": 60
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "kid"
    }
   ],
   "open": True
  },
  "tags": [],
  "cut": True
 },
 "13": {
  "set": "town-dawn",
  "cam": {
   "subject": "kid",
   "shot": "medium",
   "azimuth": 12,
   "azimuthTo": -10,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 48,
   "fovTo": 42,
   "blend": 0.36
  },
  "figs": {
   "kid": {
    "at": [
     0.6,
     0.0,
     8.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "kid": [
    {
     "kind": "talk",
     "f": 2,
     "len": 70
    }
   ]
  },
  "tags": [],
  "compose": {
   "see": [
    {
     "id": "kid"
    }
   ],
   "open": True
  },
  "cut": True
 },
 "14": {
  "set": "town-dawn",
  "cam": {
   "subject": "mayor",
   "shot": "medium",
   "azimuth": 8,
   "azimuthTo": -8,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 46,
   "fovTo": 40,
   "blend": 0.4
  },
  "figs": {
   "mayor": {
    "at": [
     0.6,
     0.0,
     9.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "mayor": [
    {
     "kind": "talk",
     "f": 2,
     "len": 40
    },
    {
     "kind": "lift",
     "f": "@faster",
     "len": 26
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "mayor"
    }
   ],
   "open": True
  },
  "tags": []
 },
 "15": {
  "set": "town-dawn",
  "cam": {
   "subject": "mayor",
   "shot": "medium",
   "azimuth": -6,
   "azimuthTo": 8,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 46,
   "fovTo": 42,
   "blend": 0.4
  },
  "figs": {
   "mayor": {
    "at": [
     0.6,
     0.0,
     9.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "mayor": [
    {
     "kind": "talk",
     "f": 2,
     "len": 60
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "mayor"
    }
   ],
   "open": True
  },
  "tags": []
 },
 "16": {
  "set": "town-dawn",
  "cam": {
   "subject": "kid",
   "shot": "wide",
   "azimuth": -14,
   "azimuthTo": 10,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 54,
   "fovTo": 48,
   "blend": 0.4
  },
  "figs": {
   "kid": {
    "at": [
     0.6,
     0.0,
     8.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "kid": [
    {
     "kind": "talk",
     "f": 2,
     "len": 40
    },
    {
     "kind": "wave",
     "f": "@stopped",
     "len": 28
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "kid"
    }
   ],
   "open": True
  },
  "tags": []
 }
}


PROJECT = {
    "continuous": True,
    "maxCuts": 1,
    "shader": "default",
    "cameraStyle": "in-this-town",
    "captions": {"style": "mc-pixel", "y": 0.715, "size": 0.86, "letterCase": "keep", "motion": "on-beat"},
    "cast": CAST,
    "shots": SHOTS,
}


def main() -> None:
    (HERE / "autokey.json").write_text(json.dumps(PROJECT, indent=2) + "\n", encoding="utf-8")
    print(f"wrote anim/autokey.json ({len(SHOTS)} shots, cast {len(CAST)})")
    proj = {
        "slug": "in-this-town-nobody-ever-sees-me-leave",
        "topic": "in-this-town",
        "stage": "public/mc-preview/in-this-town-nobody-ever-sees-me-leave",
        "voice": "audio/vo.wav",
        "comp": "InThisTownNobodyEverSeesMeLeave",
        "comp60": "InThisTownNobodyEverSeesMeLeave-60",
        "sections": {"1": ["01", "04"], "2": ["05", "08"], "3": ["09", "12"], "4": ["13", "16"]},
        "skins": {"kid": "wide/itt_red"},
        "motion": "vanilla",
        "gaitSync": True,
        "direction": {
            "continuous": True,
            "maxCuts": 1,
            "shader": "default",
            "cameraStyle": "in-this-town",
            "captions": {"style": "mc-pixel", "y": 0.715, "size": 0.86, "letterCase": "keep", "motion": "on-beat"},
        },
    }
    (HERE / "project.json").write_text(json.dumps(proj, indent=2) + "\n", encoding="utf-8")
    print("wrote anim/project.json")


if __name__ == "__main__":
    main()

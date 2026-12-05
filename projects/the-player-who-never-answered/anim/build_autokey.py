#!/usr/bin/env python3
"""
build_autokey.py — anim/autokey.json + anim/project.json for `the-player-who-never-answered`.

Channel identity: server-lore (server-shaders, smp-pixel captions y 0.575 size 0.88, inOut glides,
chatHud, crouch + badge acts, up_happy.m4a <-> up_sad.m4a, 3-cut budget).

Spine: hook -> wrong label -> IRL secret -> cruel break -> owner `!` -> rally -> homecoming -> story CTA.
Every beat sits in its own pocket (spawn sign wall / plaza / half-built house / rebuilt door), so
SCENE_REUSE cannot fire; each character that is on screen stays on (`exit:` tags when a body changes place).
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

CAST = {
    "finn":   {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
    "bro":    {"mob": "player", "skin": "wide/server_hero", "h": 1.45, "baby": False},
    "owner":  {"mob": "player", "skin": "wide/server_owner", "h": 1.8},
    "mom":    {"mob": "player", "skin": "wide/server_mom", "h": 1.8},
    "bully":  {"mob": "player", "skin": "wide/server_bully", "h": 1.8},
    "grief":  {"mob": "player", "skin": "wide/server_griefer", "h": 1.8},
    "fa":     {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
    "fb":     {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8},
    "fc":     {"mob": "player", "skin": "wide/server_friend_c", "h": 1.8},
    "v1":     {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
}

SHOTS = {
 "01": {
  "set": "server-spawn",
  "cam": {
   "shot": "wide",
   "subject": "finn",
   "azimuth": -18,
   "azimuthTo": 8,
   "elevation": 8,
   "elevationTo": 5,
   "fov": 52,
   "fovTo": 46
  },
  "figs": {
   "finn": {
    "at": [
     0.0,
     0.0,
     -4.0
    ],
    "facing": 180,
    "look": "cam"
   },
   "mom": {
    "at": [
     -4.6,
     0.0,
     0.6
    ],
    "facing": 20,
    "look": "finn"
   },
   "owner": {
    "at": [
     4.4,
     0.0,
     -1.2
    ],
    "facing": 340,
    "look": "finn"
   }
  },
  "acts": {
   "finn": [
    {
     "kind": "talk",
     "f": 2,
     "len": 40
    },
    {
     "kind": "handsBehindBack",
     "f": "@every",
     "len": 30
    }
   ],
   "mom": [
    {
     "kind": "wave",
     "f": "@day",
     "len": 22
    }
   ],
   "owner": [
    {
     "kind": "armsCrossed",
     "f": 6,
     "len": 60
    }
   ]
  },
  "raw": {
   "chatHud": {
    "lines": [
     {
      "f": 8,
      "sender": "Maya",
      "senderColor": "#55ffff",
      "text": "hey finn!"
     },
     {
      "f": 26,
      "text": "Finn joined the game"
     },
     {
      "f": 40,
      "sender": "Kai",
      "senderColor": "#ff5555",
      "text": "of course"
     }
    ]
   }
  },
  "compose": {
   "see": [
    {
     "id": "finn"
    },
    {
     "name": "sign",
     "at": [
      0.0,
      2.0,
      -6.0
     ]
    }
   ],
   "open": True
  }
 },
 "02": {
  "set": "server-spawn",
  "cam": {
   "shot": "medium",
   "subject": "finn",
   "blend": 0.3,
   "azimuth": 14,
   "azimuthTo": -10,
   "fov": 44,
   "fovTo": 40
  },
  "figs": {
   "finn": {
    "at": [
     0.0,
     0.0,
     -4.0
    ],
    "facing": 200,
    "look": "cam"
   }
  },
  "acts": {
   "finn": [
    {
     "kind": "talk",
     "f": 2,
     "len": 84
    },
    {
     "kind": "shakeHead",
     "f": "@server",
     "len": 24
    }
   ]
  },
  "raw": {
   "chatHud": {
    "lines": [
     {
      "f": 6,
      "sender": "Maya",
      "senderColor": "#55ffff",
      "text": "finn?"
     },
     {
      "f": 30,
      "sender": "Kai",
      "senderColor": "#ff5555",
      "text": "still nothing"
     },
     {
      "f": 58,
      "text": "..."
     }
    ]
   }
  },
  "compose": {
   "see": [
    {
     "id": "finn"
    }
   ],
   "open": False
  }
 },
 "03": {
  "set": "server-spawn",
  "cam": {
   "shot": "over_shoulder",
   "subject": "finn",
   "blend": 0.3,
   "azimuth": 150,
   "azimuthTo": 130,
   "fov": 46,
   "fovTo": 42
  },
  "figs": {
   "finn": {
    "at": [
     0.0,
     0.0,
     -4.0
    ],
    "facing": 180,
    "look": "cam"
   },
   "bully": {
    "at": [
     1.8,
     0.0,
     -3.6
    ],
    "facing": 320,
    "look": "finn"
   }
  },
  "acts": {
   "finn": [
    {
     "kind": "talk",
     "f": 2,
     "len": 50
    }
   ],
   "bully": [
    {
     "kind": "point",
     "f": "@there",
     "len": 24,
     "target": [
      0.0,
      1.6,
      -5.0
     ]
    }
   ]
  },
  "raw": {
   "signs": [
    {
     "id": "rude",
     "text": "the rude one",
     "at": [
      0.0,
      1.6,
      -5.4
     ],
     "size": 1.0,
     "f": [
      0,
      "end"
     ]
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "finn"
    },
    {
     "name": "sign",
     "at": [
      0.0,
      1.7,
      -5.4
     ]
    }
   ],
   "open": False
  }
 },
 "04": {
  "set": "finn-room",
  "cam": {
   "shot": "two_shot",
   "subject": "two:finn,bro",
   "blend": 0.32,
   "azimuth": -14,
   "azimuthTo": 12,
   "fov": 44,
   "fovTo": 40
  },
  "figs": {
   "finn": {
    "at": [
     0.0,
     0.0,
     1.6
    ],
    "facing": 180,
    "look": "bro"
   },
   "bro": {
    "at": [
     0.0,
     0.0,
     -1.8
    ],
    "facing": 0,
    "look": "finn"
   }
  },
  "acts": {
   "finn": [
    {
     "kind": "talk",
     "f": 2,
     "len": 56
    }
   ],
   "bro": [
    {
     "kind": "talk",
     "f": 4,
     "len": 44
    },
    {
     "kind": "wave",
     "f": "@put",
     "len": 20
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "finn"
    },
    {
     "id": "bro"
    }
   ],
   "open": True
  }
 },
 "05": {
  "set": "finn-house",
  "cam": {
   "shot": "dolly_focus",
   "subject": "finn",
   "blend": 0.34,
   "azimuth": -22,
   "azimuthTo": 6,
   "elevation": 7,
   "elevationTo": 4,
   "fov": 48,
   "fovTo": 44
  },
  "figs": {
   "finn": {
    "at": [
     0.0,
     0.0,
     2.4
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "finn": [
    {
     "kind": "talk",
     "f": 2,
     "len": 70
    },
    {
     "kind": "handsBehindBack",
     "f": "@that",
     "len": 30
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "finn"
    },
    {
     "name": "door",
     "at": [
      0.0,
      1.4,
      -2.0
     ]
    }
   ],
   "open": True
  }
 },
 "06": {
  "set": "finn-house",
  "cam": {
   "shot": "face_closeup",
   "subject": "face:finn",
   "blend": 0.3,
   "azimuth": 10,
   "azimuthTo": -8,
   "fov": 42,
   "fovTo": 36
  },
  "figs": {
   "finn": {
    "at": [
     0.0,
     0.0,
     2.0
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "finn": [
    {
     "kind": "talk",
     "f": 2,
     "len": 50
    },
    {
     "kind": "expr",
     "f": "@sat",
     "expr": "sad"
    }
   ]
  },
  "raw": {
   "chatHud": {
    "lines": [
     {
      "f": 10,
      "text": "Finn: Sorry."
     },
     {
      "f": 34,
      "text": "Finn left the game"
     }
    ]
   }
  },
  "compose": {
   "see": [
    {
     "id": "finn"
    }
   ],
   "open": False
  }
 },
 "07": {
  "set": "server-spawn",
  "cam": {
   "shot": "reaction_closeup",
   "subject": "face:owner",
   "blend": 0.3,
   "azimuth": 12,
   "azimuthTo": -10,
   "fov": 42,
   "fovTo": 36
  },
  "figs": {
   "owner": {
    "at": [
     4.4,
     0.0,
     -1.2
    ],
    "facing": 200,
    "look": "cam"
   }
  },
  "acts": {
   "owner": [
    {
     "kind": "talk",
     "f": 0,
     "len": 20
    },
    {
     "kind": "expr",
     "f": "@said",
     "expr": "shock"
    },
    {
     "kind": "talk",
     "f": "@the",
     "len": 40
    }
   ]
  },
  "raw": {
   "chatHud": {
    "lines": [
     {
      "f": 6,
      "text": "Owner: wait."
     },
     {
      "f": 40,
      "text": "login log opened"
     }
    ]
   }
  },
  "compose": {
   "see": [
    {
     "id": "owner"
    }
   ],
   "open": False
  }
 },
 "08": {
  "set": "server-spawn",
  "cam": {
   "shot": "two_shot",
   "subject": "two:owner,mom",
   "blend": 0.32,
   "azimuth": -16,
   "azimuthTo": 10,
   "fov": 46,
   "fovTo": 42
  },
  "figs": {
   "owner": {
    "at": [
     -4.8,
     0.0,
     3.0
    ],
    "facing": 160,
    "look": "mom"
   },
   "mom": {
    "at": [
     -1.6,
     0.0,
     4.2
    ],
    "facing": 200,
    "look": "owner"
   },
   "bro": {
    "at": [
     1.8,
     0.0,
     4.2
    ],
    "facing": 220,
    "look": "owner"
   }
  },
  "acts": {
   "owner": [
    {
     "kind": "talk",
     "f": 2,
     "len": 48
    }
   ],
   "mom": [
    {
     "kind": "nod",
     "f": "@logged",
     "len": 22
    }
   ],
   "bro": [
    {
     "kind": "walk",
     "f": "@one",
     "len": 40
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "owner"
    },
    {
     "id": "mom"
    },
    {
     "id": "bro"
    }
   ],
   "open": False
  }
 },
 "09": {
  "set": "finn-house",
  "cam": {
   "shot": "prop_closeup",
   "subject": {
    "at": [
     -6.0,
     0.6,
     11.0
    ],
    "h": 0.9
   },
   "blend": 0.3,
   "azimuth": 8,
   "azimuthTo": -6,
   "fov": 42,
   "fovTo": 34
  },
  "figs": {
   "grief": {
    "at": [
     -10.6,
     0.0,
     9.4
    ],
    "facing": 160,
    "look": "cam"
   }
  },
  "acts": {
   "grief": [
    {
     "kind": "mine",
     "f": 4,
     "len": 46
    },
    {
     "kind": "walk",
     "f": "@The",
     "len": 40
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "grief"
    },
    {
     "name": "chest",
     "at": [
      -6.4,
      0.4,
      10.4
     ]
    }
   ],
   "open": False
  }
 },
 "10": {
  "set": "spawn-rally",
  "cam": {
   "shot": "establishing",
   "subject": "owner",
   "blend": 0.35,
   "azimuth": -26,
   "azimuthTo": -8,
   "elevation": 9,
   "elevationTo": 5,
   "fov": 52,
   "fovTo": 46
  },
  "figs": {
   "owner": {
    "at": [
     0.0,
     0.0,
     -3.7
    ],
    "facing": 180,
    "look": "cam"
   },
   "fa": {
    "at": [
     -3.4,
     0.0,
     1.4
    ],
    "facing": 20,
    "look": "owner"
   },
   "fb": {
    "at": [
     3.4,
     0.0,
     1.4
    ],
    "facing": 340,
    "look": "owner"
   },
   "fc": {
    "at": [
     0.0,
     0.0,
     3.6
    ],
    "facing": 0,
    "look": "owner"
   }
  },
  "acts": {
   "owner": [
    {
     "kind": "talk",
     "f": 2,
     "len": 40
    },
    {
     "kind": "point",
     "f": "@So",
     "len": 26,
     "target": [
      0.0,
      0.6,
      2.0
     ]
    }
   ],
   "fa": [
    {
     "kind": "walk",
     "f": "@asked",
     "len": 50
    }
   ],
   "fb": [
    {
     "kind": "walk",
     "f": "@asked",
     "len": 50
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "owner"
    },
    {
     "id": "fa"
    },
    {
     "id": "fb"
    }
   ],
   "open": True
  }
 },
 "11": {
  "set": "spawn-rally",
  "cam": {
   "shot": "prop_closeup",
   "subject": {
    "at": [
     0.0,
     1.4,
     9.0
    ],
    "h": 1.2
   },
   "blend": 0.3,
   "azimuth": -10,
   "azimuthTo": 8,
   "fov": 40,
   "fovTo": 34
  },
  "figs": {
   "owner": {
    "at": [
     0.0,
     0.0,
     5.2
    ],
    "facing": 0,
    "look": "cam"
   }
  },
  "acts": {
   "owner": [
    {
     "kind": "talk",
     "f": 2,
     "len": 46
    },
    {
     "kind": "point",
     "f": "@and",
     "len": 24,
     "target": [
      0.0,
      1.6,
      9.0
     ]
    }
   ]
  },
  "raw": {
   "signs": [
    {
     "id": "names",
     "text": "Finn  |  Bro",
     "at": [
      0.0,
      1.6,
      9.0
     ],
     "size": 1.1,
     "f": [
      0,
      "end"
     ]
    }
   ]
  },
  "compose": {
   "see": [
    {
     "name": "sign",
     "at": [
      0.0,
      1.6,
      9.0
     ]
    }
   ],
   "open": False
  }
 },
 "12": {
  "set": "spawn-rally",
  "cam": {
   "shot": "two_shot",
   "subject": "two:finn,owner",
   "blend": 0.32,
   "azimuth": -16,
   "azimuthTo": 12,
   "fov": 46,
   "fovTo": 42
  },
  "figs": {
   "finn": {
    "at": [
     0.0,
     0.0,
     -0.6
    ],
    "facing": 180,
    "look": "owner"
   },
   "owner": {
    "at": [
     0.0,
     0.0,
     4.7
    ],
    "facing": 0,
    "look": "finn"
   }
  },
  "acts": {
   "finn": [
    {
     "kind": "talk",
     "f": 2,
     "len": 60
    },
    {
     "kind": "wave",
     "f": "@and",
     "len": 26
    }
   ],
   "owner": [
    {
     "kind": "talk",
     "f": 4,
     "len": 50
    }
   ]
  },
  "raw": {
   "chatHud": {
    "lines": [
     {
      "f": 8,
      "text": "Finn joined the game"
     },
     {
      "f": 26,
      "sender": "Owner",
      "senderColor": "#ffd84d",
      "text": "welcome back"
     },
     {
      "f": 44,
      "text": "Finn: hello."
     }
    ]
   }
  },
  "compose": {
   "see": [
    {
     "id": "finn"
    },
    {
     "id": "owner"
    }
   ],
   "open": False
  }
 },
 "13": {
  "set": "spawn-rally",
  "cam": {
   "shot": "wide",
   "subject": "finn",
   "blend": 0.34,
   "azimuth": 22,
   "azimuthTo": -6,
   "elevation": 8,
   "elevationTo": 5,
   "fov": 50,
   "fovTo": 44
  },
  "figs": {
   "finn": {
    "at": [
     0.0,
     0.0,
     -0.6
    ],
    "facing": 180,
    "look": "cam"
   },
   "owner": {
    "at": [
     4.6,
     0.0,
     2.2
    ],
    "facing": 340,
    "look": "finn"
   },
   "fa": {
    "at": [
     -2.8,
     0.0,
     2.4
    ],
    "facing": 20,
    "look": "finn"
   }
  },
  "acts": {
   "finn": [
    {
     "kind": "talk",
     "f": 2,
     "len": 56
    }
   ],
   "owner": [
    {
     "kind": "wave",
     "f": "@the",
     "len": 28
    }
   ],
   "fa": [
    {
     "kind": "jump",
     "f": "@the",
     "len": 24
    }
   ]
  },
  "raw": {
   "chatHud": {
    "lines": [
     {
      "f": 4,
      "text": "Welcome home, Finn."
     },
     {
      "f": 30,
      "sender": "Finn",
      "senderColor": "#55ffff",
      "text": "this is the first time anyone asked my name"
     }
    ]
   }
  },
  "compose": {
   "see": [
    {
     "id": "finn"
    },
    {
     "id": "owner"
    }
   ],
   "open": False
  }
 },
 "14": {
  "set": "spawn-rally",
  "cam": {
   "shot": "face_closeup",
   "subject": "face:finn",
   "blend": 0.3,
   "azimuth": -8,
   "azimuthTo": 8,
   "fov": 42,
   "fovTo": 36
  },
  "figs": {
   "finn": {
    "at": [
     0.0,
     0.0,
     -3.6
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "finn": [
    {
     "kind": "talk",
     "f": 2,
     "len": 44
    },
    {
     "kind": "expr",
     "f": "@and",
     "expr": "smile"
    }
   ]
  },
  "raw": {
   "chatHud": {
    "lines": [
     {
      "f": 6,
      "text": "Finn: this is the first time anyone asked my name"
     }
    ]
   }
  },
  "compose": {
   "see": [
    {
     "id": "finn"
    }
   ],
   "open": False
  }
 },
 "15": {
  "set": "server-spawn",
  "cam": {
   "shot": "wide",
   "subject": "finn",
   "blend": 0.34,
   "azimuth": -20,
   "azimuthTo": 6,
   "elevation": 7,
   "elevationTo": 4,
   "fov": 50,
   "fovTo": 44
  },
  "figs": {
   "finn": {
    "at": [
     0.0,
     0.0,
     -3.2
    ],
    "facing": 180,
    "look": "cam"
   },
   "owner": {
    "at": [
     4.5,
     0.0,
     -0.8
    ],
    "facing": 340,
    "look": "finn"
   }
  },
  "acts": {
   "finn": [
    {
     "kind": "talk",
     "f": 2,
     "len": 40
    },
    {
     "kind": "look",
     "f": "@on",
     "len": 30,
     "at": [
      0.0,
      1.7,
      -5.4
     ]
    }
   ],
   "owner": [
    {
     "kind": "nod",
     "f": "@on",
     "len": 22
    }
   ]
  },
  "raw": {
   "signs": [
    {
     "id": "finnsign",
     "text": "Finn",
     "at": [
      0.0,
      1.7,
      -5.4
     ],
     "size": 1.1,
     "f": [
      0,
      "end"
     ]
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "finn"
    },
    {
     "name": "sign",
     "at": [
      0.0,
      1.8,
      -5.4
     ]
    }
   ],
   "open": False
  }
 },
 "16": {
  "set": "server-spawn",
  "cam": {
   "shot": "medium",
   "subject": "finn",
   "blend": 0.3,
   "azimuth": 10,
   "azimuthTo": -8,
   "fov": 46,
   "fovTo": 42
  },
  "figs": {
   "finn": {
    "at": [
     0.0,
     0.0,
     -3.2
    ],
    "facing": 180,
    "look": "cam"
   },
   "owner": {
    "at": [
     2.2,
     0.0,
     -3.5
    ],
    "facing": 340,
    "look": "cam"
   }
  },
  "acts": {
   "finn": [
    {
     "kind": "talk",
     "f": 2,
     "len": 40
    },
    {
     "kind": "wave",
     "f": "@have",
     "len": 30
    }
   ],
   "owner": [
    {
     "kind": "wave",
     "f": "@have",
     "len": 28
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "finn"
    },
    {
     "id": "owner"
    }
   ],
   "open": True
  }
 }
}


PROJECT = {
    "continuous": True,
    "maxCuts": 3,
    "shader": "server-shaders",
    "cameraStyle": "server-lore",
    "captions": {"style": "smp-pixel", "y": 0.575, "size": 0.88, "letterCase": "upper",
                 "accentColor": "#ffd84d", "motion": "on-beat"},
    "cast": CAST,
    "shots": SHOTS,
}


def main() -> None:
    (HERE / "autokey.json").write_text(json.dumps(PROJECT, indent=2) + "\n", encoding="utf-8")
    print(f"wrote anim/autokey.json ({len(SHOTS)} shots, cast {len(CAST)})")
    proj = {
        "slug": "the-player-who-never-answered",
        "topic": "server-lore",
        "stage": "public/mc-preview/the-player-who-never-answered",
        "voice": "audio/vo.wav",
        "comp": "ThePlayerWhoNeverAnswered",
        "comp60": "ThePlayerWhoNeverAnswered-60",
        "sections": {"1": ["01", "04"], "2": ["05", "08"], "3": ["09", "11"], "4": ["12", "13"]},
        "skins": {"finn": "wide/server_hero", "owner": "wide/server_owner"},
        "motion": "vanilla",
        "gaitSync": True,
        "direction": {
            "continuous": True,
            "maxCuts": 3,
            "shader": "server-shaders",
            "cameraStyle": "server-lore",
            "captions": {"style": "smp-pixel", "y": 0.575, "size": 0.88, "letterCase": "upper",
                         "accentColor": "#ffd84d", "motion": "on-beat"},
        },
    }
    (HERE / "project.json").write_text(json.dumps(proj, indent=2) + "\n", encoding="utf-8")
    print("wrote anim/project.json")


if __name__ == "__main__":
    main()

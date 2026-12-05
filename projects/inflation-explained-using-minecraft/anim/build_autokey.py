#!/usr/bin/env python3
"""
build_autokey.py — anim/autokey.json + anim/project.json for `inflation-explained-using-minecraft`.

Channel identity: explainer (explainer-clean shader, clean-sans captions y 0.59, lateral slide camera,
explainer_bgm_loop.wav @ -12 dB, 6-cut budget).
Craft rules honoured per the playbook: two contrasting leads (Felint = CitizenLead, Sterling = EliteLead),
a physical metaphor moving on EVERY line (price board flips 10 -> 20 -> 5, pickaxe pyramid, emerald
fountain, balance), never two identical angles back to back, seamless-ish Frame-0 loop on the stall.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

CAST = {
    "felint":   {"mob": "player", "skin": "wide/felint", "h": 1.8},
    "sterling": {"mob": "player", "skin": "wide/sterling", "h": 1.8},
    "sam":      {"mob": "player", "skin": "wide/explainer_sam", "h": 1.8},
    "maya":     {"mob": "player", "skin": "wide/explainer_maya", "h": 1.8},
    "builder":  {"mob": "player", "skin": "wide/explainer_builder", "h": 1.8},
    "v1":       {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "v2":       {"mob": "villager", "overlays": ["type/plains", "profession/butcher"], "h": 1.95},
    "v3":       {"mob": "villager", "overlays": ["type/plains", "profession/cleric"], "h": 1.95},
    "v4":       {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
}

# The price board is a 3D sign the renderer draws; the board flips on the emerald/vein words.
SHOTS = {
 "01": {
  "set": "market-square",
  "cam": {
   "shot": "two_shot",
   "subject": "two:felint,sterling",
   "azimuth": -16,
   "azimuthTo": 16,
   "elevation": 4,
   "elevationTo": 3,
   "fov": 46,
   "fovTo": 42
  },
  "figs": {
   "felint": {
    "at": [
     0.0,
     0.0,
     2.4
    ],
    "facing": 180,
    "look": "sterling"
   },
   "sterling": {
    "at": [
     0.0,
     0.0,
     -3.4
    ],
    "facing": 0,
    "look": "felint"
   }
  },
  "acts": {
   "felint": [
    {
     "kind": "talk",
     "f": 2,
     "len": 44
    },
    {
     "kind": "present",
     "f": "@ten",
     "len": 28,
     "target": [
      0.0,
      1.3,
      0.0
     ]
    }
   ],
   "sterling": [
    {
     "kind": "talk",
     "f": "@ten",
     "len": 34
    },
    {
     "kind": "expr",
     "f": "@ten",
     "expr": "shock"
    }
   ]
  },
  "raw": {
   "signs": [
    {
     "id": "price",
     "text": "10",
     "at": [
      0.0,
      2.72,
      -0.55
     ],
     "size": 1.5,
     "f": [
      0,
      "@ten"
     ]
    },
    {
     "id": "price2",
     "text": "20",
     "at": [
      0.0,
      2.72,
      -0.55
     ],
     "size": 1.5,
     "f": [
      "@ten",
      "end"
     ]
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "felint"
    },
    {
     "id": "sterling"
    },
    {
     "name": "board",
     "at": [
      0.0,
      2.7,
      -0.4
     ]
    }
   ],
   "open": True
  }
 },
 "02": {
  "set": "market-square",
  "cam": {
   "shot": "wide",
   "subject": "felint",
   "blend": 0.32,
   "azimuth": 14,
   "azimuthTo": -12,
   "elevation": 8,
   "elevationTo": 5,
   "fov": 52,
   "fovTo": 46
  },
  "figs": {
   "felint": {
    "at": [
     0.0,
     0.0,
     2.4
    ],
    "facing": 180,
    "look": "cam"
   },
   "sterling": {
    "at": [
     -3.0,
     0.0,
     -2.6
    ],
    "facing": 20,
    "look": "felint"
   },
   "v1": {
    "at": [
     -6.4,
     0.0,
     -1.2
    ],
    "facing": 35,
    "look": "felint"
   }
  },
  "acts": {
   "felint": [
    {
     "kind": "talk",
     "f": 4,
     "len": 70
    },
    {
     "kind": "present",
     "f": "@Nothing",
     "len": 30,
     "target": [
      0.0,
      1.3,
      0.0
     ]
    }
   ],
   "sterling": [
    {
     "kind": "idle",
     "f": 0,
     "len": 90
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "felint"
    },
    {
     "id": "sterling"
    }
   ],
   "open": False
  }
 },
 "03": {
  "set": "market-square",
  "cam": {
   "shot": "over_shoulder",
   "subject": "sterling",
   "blend": 0.3,
   "azimuth": 132,
   "azimuthTo": 112,
   "fov": 46,
   "fovTo": 42
  },
  "figs": {
   "felint": {
    "at": [
     0.0,
     0.0,
     2.4
    ],
    "facing": 180,
    "look": "sterling"
   },
   "sterling": {
    "at": [
     0.0,
     0.0,
     -3.4
    ],
    "facing": 0,
    "look": "felint"
   }
  },
  "acts": {
   "felint": [
    {
     "kind": "talk",
     "f": 0,
     "len": 42
    }
   ],
   "sterling": [
    {
     "kind": "talk",
     "f": 3,
     "len": 40
    },
    {
     "kind": "reach",
     "f": "@pickaxes",
     "len": 26,
     "side": "r"
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "sterling"
    },
    {
     "id": "felint"
    }
   ],
   "open": True
  }
 },
 "04": {
  "set": "market-square",
  "cam": {
   "shot": "prop_closeup",
   "subject": {
    "at": [
     0.0,
     2.5,
     0.0
    ],
    "h": 0.9
   },
   "blend": 0.3,
   "azimuth": 12,
   "azimuthTo": -8,
   "fov": 42,
   "fovTo": 34
  },
  "figs": {
   "sterling": {
    "at": [
     0.0,
     0.0,
     -3.4
    ],
    "facing": 0,
    "look": "cam"
   }
  },
  "raw": {
   "signs": [
    {
     "id": "price",
     "text": "10",
     "at": [
      0.0,
      2.72,
      -0.55
     ],
     "size": 1.5,
     "f": [
      0,
      "end"
     ]
    }
   ]
  },
  "acts": {
   "sterling": [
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
     "name": "board",
     "at": [
      0.0,
      2.7,
      -0.4
     ]
    }
   ],
   "open": False
  }
 },
 "05": {
  "set": "market-square",
  "cam": {
   "shot": "medium",
   "subject": "sterling",
   "blend": 0.28,
   "azimuth": -12,
   "azimuthTo": 10,
   "fov": 44,
   "fovTo": 40
  },
  "figs": {
   "felint": {
    "at": [
     0.0,
     0.0,
     2.4
    ],
    "facing": 180,
    "look": "sterling"
   },
   "sterling": {
    "at": [
     0.0,
     0.0,
     -3.4
    ],
    "facing": 0,
    "look": "felint"
   }
  },
  "acts": {
   "felint": [
    {
     "kind": "talk",
     "f": 2,
     "len": 52
    },
    {
     "kind": "present",
     "f": "@the",
     "len": 30,
     "target": [
      0.0,
      1.3,
      0.0
     ]
    }
   ],
   "sterling": [
    {
     "kind": "nod",
     "f": "@settles",
     "len": 24
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "sterling"
    },
    {
     "id": "felint"
    }
   ],
   "open": False
  }
 },
 "06": {
  "set": "market-square",
  "cam": {
   "shot": "push",
   "subject": {
    "at": [
     0.0,
     2.4,
     0.0
    ],
    "h": 1.1
   },
   "blend": 0.3,
   "azimuth": -6,
   "azimuthTo": 6,
   "fov": 42,
   "fovTo": 36
  },
  "figs": {
   "felint": {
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
   "felint": [
    {
     "kind": "talk",
     "f": 2,
     "len": 64
    },
    {
     "kind": "point",
     "f": "@above",
     "len": 26,
     "target": [
      0.0,
      2.7,
      -0.4
     ]
    }
   ]
  },
  "raw": {
   "signs": [
    {
     "id": "price",
     "text": "10",
     "at": [
      0.0,
      2.72,
      -0.55
     ],
     "size": 1.5,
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
     "name": "board",
     "at": [
      0.0,
      2.7,
      -0.4
     ]
    },
    {
     "id": "felint"
    }
   ],
   "open": False
  }
 },
 "07": {
  "set": "mine-morning",
  "cam": {
   "shot": "wide",
   "subject": "sam",
   "blend": 0.36,
   "azimuth": -24,
   "azimuthTo": 12,
   "elevation": 10,
   "elevationTo": 4,
   "fov": 54,
   "fovTo": 48
  },
  "figs": {
   "sam": {
    "at": [
     -0.5,
     0.0,
     2.0
    ],
    "facing": 200,
    "look": "cam"
   }
  },
  "acts": {
   "sam": [
    {
     "kind": "talk",
     "f": 2,
     "len": 60
    },
    {
     "kind": "mine",
     "f": "@ten",
     "len": 34
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "sam"
    },
    {
     "name": "vein",
     "at": [
      1.4,
      1.2,
      4.0
     ]
    }
   ],
   "open": True
  }
 },
 "08": {
  "set": "market-square",
  "cam": {
   "shot": "reaction_closeup",
   "subject": "face:sterling",
   "blend": 0.3,
   "azimuth": 10,
   "azimuthTo": -8,
   "fov": 42,
   "fovTo": 36
  },
  "figs": {
   "felint": {
    "at": [
     0.0,
     0.0,
     2.4
    ],
    "facing": 180,
    "look": "sterling"
   },
   "sterling": {
    "at": [
     0.0,
     0.0,
     -3.4
    ],
    "facing": 0,
    "look": "felint"
   }
  },
  "acts": {
   "felint": [
    {
     "kind": "talk",
     "f": 2,
     "len": 54
    }
   ],
   "sterling": [
    {
     "kind": "expr",
     "f": "@the",
     "expr": "realize"
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "sterling"
    },
    {
     "id": "felint"
    }
   ],
   "open": False
  }
 },
 "09": {
  "set": "market-square",
  "cam": {
   "shot": "two_shot",
   "subject": "two:felint,sterling",
   "blend": 0.34,
   "azimuth": 16,
   "azimuthTo": -14,
   "fov": 46,
   "fovTo": 42
  },
  "figs": {
   "felint": {
    "at": [
     0.0,
     0.0,
     2.4
    ],
    "facing": 180,
    "look": "sterling"
   },
   "sterling": {
    "at": [
     -1.6,
     0.0,
     -3.0
    ],
    "facing": 0,
    "look": "felint"
   },
   "v1": {
    "at": [
     1.2,
     0.0,
     -1.4
    ],
    "facing": 300,
    "look": "felint"
   },
   "v2": {
    "at": [
     4.0,
     0.0,
     -2.2
    ],
    "facing": 310,
    "look": "felint"
   }
  },
  "acts": {
   "felint": [
    {
     "kind": "talk",
     "f": 2,
     "len": 56
    },
    {
     "kind": "armsCrossed",
     "f": "@fifteen",
     "len": 40
    }
   ],
   "sterling": [
    {
     "kind": "talk",
     "f": 4,
     "len": 50
    }
   ],
   "v1": [
    {
     "kind": "raise",
     "f": "@Ten",
     "len": 26,
     "side": "r"
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "felint"
    },
    {
     "id": "sterling"
    }
   ],
   "open": False
  }
 },
 "10": {
  "set": "market-square",
  "cam": {
   "shot": "medium",
   "subject": "sterling",
   "blend": 0.3,
   "azimuth": -14,
   "azimuthTo": 8,
   "fov": 44,
   "fovTo": 40
  },
  "figs": {
   "sterling": {
    "at": [
     0.0,
     0.0,
     -3.4
    ],
    "facing": 0,
    "look": "felint"
   },
   "v1": {
    "at": [
     1.3,
     0.0,
     -2.0
    ],
    "facing": 300,
    "look": "felint"
   },
   "v2": {
    "at": [
     3.6,
     0.0,
     -2.8
    ],
    "facing": 310,
    "look": "felint"
   }
  },
  "acts": {
   "sterling": [
    {
     "kind": "talk",
     "f": 2,
     "len": 54
    }
   ],
   "v1": [
    {
     "kind": "raise",
     "f": "@Felint",
     "len": 22,
     "side": "r"
    }
   ],
   "v2": [
    {
     "kind": "raise",
     "f": "@Felint",
     "len": 22,
     "side": "l"
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "sterling"
    },
    {
     "id": "v2"
    }
   ],
   "open": False
  }
 },
 "11": {
  "set": "market-square",
  "cam": {
   "shot": "establishing",
   "subject": "felint",
   "blend": 0.32,
   "azimuth": -28,
   "azimuthTo": -10,
   "elevation": 9,
   "elevationTo": 5,
   "fov": 52,
   "fovTo": 46
  },
  "figs": {
   "felint": {
    "at": [
     0.0,
     0.0,
     2.4
    ],
    "facing": 180,
    "look": "cam"
   },
   "sterling": {
    "at": [
     -3.0,
     0.0,
     -2.6
    ],
    "facing": 20,
    "look": "felint"
   }
  },
  "acts": {
   "felint": [
    {
     "kind": "talk",
     "f": 2,
     "len": 60
    },
    {
     "kind": "shakeHead",
     "f": "@the",
     "len": 28
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "felint"
    },
    {
     "name": "board",
     "at": [
      0.0,
      2.7,
      -0.4
     ]
    }
   ],
   "open": True
  }
 },
 "12": {
  "set": "mine-morning",
  "cam": {
   "shot": "wide",
   "subject": "sam",
   "blend": 0.36,
   "azimuth": 20,
   "azimuthTo": -8,
   "elevation": 8,
   "elevationTo": 3,
   "fov": 54,
   "fovTo": 48
  },
  "figs": {
   "sam": {
    "at": [
     -1.2,
     0.0,
     2.4
    ],
    "facing": 180,
    "look": "cam"
   }
  },
  "acts": {
   "sam": [
    {
     "kind": "talk",
     "f": 2,
     "len": 66
    },
    {
     "kind": "shrug",
     "f": "@floods",
     "len": 30
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "sam"
    }
   ],
   "open": True
  }
 },
 "13": {
  "set": "market-square",
  "cam": {
   "shot": "two_shot",
   "subject": "two:felint,sterling",
   "blend": 0.34,
   "azimuth": -16,
   "azimuthTo": 14,
   "elevation": 3,
   "elevationTo": 4,
   "fov": 42,
   "fovTo": 46
  },
  "figs": {
   "felint": {
    "at": [
     0.0,
     0.0,
     2.4
    ],
    "facing": 180,
    "look": "sterling"
   },
   "sterling": {
    "at": [
     0.0,
     0.0,
     -3.4
    ],
    "facing": 0,
    "look": "felint"
   }
  },
  "acts": {
   "felint": [
    {
     "kind": "talk",
     "f": 2,
     "len": 56
    }
   ],
   "sterling": [
    {
     "kind": "reach",
     "f": "@Felint",
     "len": 30,
     "side": "r"
    }
   ]
  },
  "raw": {
   "signs": [
    {
     "id": "price",
     "text": "5",
     "at": [
      0.0,
      2.72,
      -0.55
     ],
     "size": 1.5,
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
     "id": "felint"
    },
    {
     "id": "sterling"
    },
    {
     "name": "board",
     "at": [
      0.0,
      2.7,
      -0.4
     ]
    }
   ],
   "open": False
  }
 },
 "14": {
  "set": "market-square",
  "cam": {
   "shot": "push",
   "subject": {
    "at": [
     0.0,
     2.5,
     0.0
    ],
    "h": 1.0
   },
   "blend": 0.3,
   "azimuth": 8,
   "azimuthTo": -6,
   "fov": 42,
   "fovTo": 36
  },
  "figs": {
   "sterling": {
    "at": [
     0.0,
     0.0,
     -3.4
    ],
    "facing": 0,
    "look": "cam"
   }
  },
  "acts": {
   "sterling": [
    {
     "kind": "talk",
     "f": 2,
     "len": 58
    },
    {
     "kind": "point",
     "f": "@into",
     "len": 24,
     "target": [
      0.0,
      2.7,
      -0.4
     ]
    }
   ]
  },
  "compose": {
   "see": [
    {
     "name": "board",
     "at": [
      0.0,
      2.7,
      -0.4
     ]
    }
   ],
   "open": False
  }
 },
 "15": {
  "set": "market-square",
  "cam": {
   "shot": "medium",
   "subject": "felint",
   "blend": 0.3,
   "azimuth": -10,
   "azimuthTo": 12,
   "fov": 44,
   "fovTo": 40
  },
  "figs": {
   "felint": {
    "at": [
     0.0,
     0.0,
     2.4
    ],
    "facing": 180,
    "look": "cam"
   },
   "sterling": {
    "at": [
     -2.4,
     0.0,
     -2.8
    ],
    "facing": 25,
    "look": "felint"
   }
  },
  "acts": {
   "felint": [
    {
     "kind": "talk",
     "f": 2,
     "len": 62
    },
    {
     "kind": "present",
     "f": "@lighter",
     "len": 26,
     "target": [
      0.0,
      1.3,
      0.0
     ]
    }
   ]
  },
  "raw": {
   "signs": [
    {
     "id": "price",
     "text": "20",
     "at": [
      0.0,
      2.72,
      -0.55
     ],
     "size": 1.5,
     "f": [
      0,
      "@lighter"
     ]
    },
    {
     "id": "price2",
     "text": "5",
     "at": [
      0.0,
      2.72,
      -0.55
     ],
     "size": 1.5,
     "f": [
      "@lighter",
      "end"
     ]
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "felint"
    },
    {
     "id": "sterling"
    },
    {
     "name": "board",
     "at": [
      0.0,
      2.7,
      -0.4
     ]
    }
   ],
   "open": False
  }
 },
 "16": {
  "set": "market-square",
  "cam": {
   "shot": "two_shot",
   "subject": "two:felint,sterling",
   "blend": 0.3,
   "azimuth": 18,
   "azimuthTo": -12,
   "elevation": 5,
   "elevationTo": 4,
   "fov": 46,
   "fovTo": 42
  },
  "figs": {
   "felint": {
    "at": [
     0.0,
     0.0,
     2.4
    ],
    "facing": 180,
    "look": "sterling"
   },
   "sterling": {
    "at": [
     0.0,
     0.0,
     -3.4
    ],
    "facing": 0,
    "look": "felint"
   }
  },
  "acts": {
   "felint": [
    {
     "kind": "talk",
     "f": 2,
     "len": 44
    }
   ],
   "sterling": [
    {
     "kind": "nod",
     "f": "@one",
     "len": 24
    }
   ]
  },
  "raw": {
   "signs": [
    {
     "id": "price",
     "text": "10",
     "at": [
      0.0,
      2.72,
      -0.55
     ],
     "size": 1.5,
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
     "id": "felint"
    },
    {
     "id": "sterling"
    },
    {
     "name": "board",
     "at": [
      0.0,
      2.7,
      -0.4
     ]
    }
   ],
   "open": False
  }
 },
 "17": {
  "set": "market-square",
  "cam": {
   "shot": "wide",
   "subject": "felint",
   "blend": 0.34,
   "azimuth": 24,
   "azimuthTo": -6,
   "elevation": 9,
   "elevationTo": 6,
   "fov": 52,
   "fovTo": 46
  },
  "figs": {
   "felint": {
    "at": [
     0.0,
     0.0,
     2.4
    ],
    "facing": 180,
    "look": "cam"
   },
   "sterling": {
    "at": [
     -3.0,
     0.0,
     -2.6
    ],
    "facing": 20,
    "look": "felint"
   }
  },
  "acts": {
   "felint": [
    {
     "kind": "talk",
     "f": 2,
     "len": 46
    },
    {
     "kind": "wave",
     "f": "@explained",
     "len": 30
    }
   ],
   "sterling": [
    {
     "kind": "wave",
     "f": "@explained",
     "len": 30
    }
   ]
  },
  "compose": {
   "see": [
    {
     "id": "felint"
    },
    {
     "id": "sterling"
    },
    {
     "name": "board",
     "at": [
      0.0,
      2.7,
      -0.4
     ]
    }
   ],
   "open": True
  }
 }
}


PROJECT = {
    "continuous": True,
    "maxCuts": 6,
    "shader": "explainer-clean",
    "cameraStyle": "explainer",
    "captions": {"style": "clean-sans", "y": 0.59, "size": 1.0, "letterCase": "keep", "motion": "on-beat"},
    "cast": CAST,
    "shots": SHOTS,
}


def main() -> None:
    (HERE / "autokey.json").write_text(json.dumps(PROJECT, indent=2) + "\n", encoding="utf-8")
    print(f"wrote anim/autokey.json ({len(SHOTS)} shots, cast {len(CAST)})")
    proj = {
        "slug": "inflation-explained-using-minecraft",
        "topic": "explainer",
        "stage": "public/mc-preview/inflation-explained-using-minecraft",
        "voice": "audio/vo.wav",
        "comp": "InflationExplainedUsingMinecraft",
        "comp60": "InflationExplainedUsingMinecraft-60",
        "sections": {"1": ["01", "04"], "2": ["05", "08"], "3": ["09", "12"], "4": ["13", "17"]},
        "skins": {"felint": "wide/felint", "sterling": "wide/sterling"},
        "motion": "vanilla",
        "gaitSync": True,
        "direction": {
            "continuous": True,
            "maxCuts": 6,
            "shader": "explainer-clean",
            "cameraStyle": "explainer",
            "captions": {"style": "clean-sans", "y": 0.59, "size": 1.0, "letterCase": "keep", "motion": "on-beat"},
        },
    }
    (HERE / "project.json").write_text(json.dumps(proj, indent=2) + "\n", encoding="utf-8")
    print("wrote anim/project.json")


if __name__ == "__main__":
    main()

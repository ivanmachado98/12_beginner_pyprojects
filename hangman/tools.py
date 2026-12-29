# Lista de palabras para usar
HANGMAN_WORDS = ["anchor", "avalanche", "backpack", "bamboo", "banjo", "beacon", "blanket",
    "blizzard", "breeze", "cactus", "canyon", "carousel", "castle", "cavern",
    "chameleon", "chimney", "cipher", "compass", "crystal", "cyclone", "dagger",
    "dandelion", "dolphin", "dragon", "eclipse", "emerald", "enigma", "falcon",
    "feather", "firefly", "flamingo", "fortress", "fossil", "galaxy", "gazelle",
    "geyser", "glacier", "goblin", "gravity", "griffin", "hammock", "harbor",
    "harvest", "hazard", "horizon", "iceberg", "iguana", "island", "jackal",
    "jaguar", "jigsaw", "journey", "jungle", "kayak", "kestrel", "kingdom",
    "knight", "lantern", "labyrinth", "leopard", "lightning", "lizard", "magnet",
    "mammoth", "marble", "meadow", "meteor", "mirage", "monarch", "monsoon",
    "mosaic", "nebula", "nectar", "nomad", "oasis", "octopus", "oracle",
    "orchid", "oxygen", "palace", "panther", "paradox", "pebble", "pelican",
    "pendulum", "penguin", "phantom", "phoenix", "pirate", "planet", "prism",
    "pyramid", "quartz", "quiver", "raven", "rhythm", "saddle", "safari",
    "sphinx", "vortex"
]

# Dibujo del ahorcado según las vidas que quedan (7 = vacío, 0 = ahorcado).
HANGMAN_PICS = {
    7: r"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    6: r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    5: r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    4: r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    3: r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
    2: r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
    1: r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
""",
    0: r"""
  +---+
  |   |
  X   |
 /|\  |
 / \  |
      |
=========
""",
}

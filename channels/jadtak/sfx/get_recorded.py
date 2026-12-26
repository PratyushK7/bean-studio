"""Real recorded sound effects from Mixkit (free licence: commercial use allowed, no credit needed), levelled to one standard
so a cue's level_db means the same for every file: beds to -20 LUFS, one-off hits to -14 LUFS. Added 18 Dec 2026 when the
owner asked for sound that matches what is being said exactly; the synthesised placeholders (make_sfx.py) stay for older edits.
Also makes geiger.wav (Poisson-timed clicks: no library had a clean Geiger counter, and a real one is exactly that).
  python get_recorded.py"""
import subprocess, tempfile
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
BEDS = {  # file: (Mixkit id, what)
    "rec-blizzard.wav": (1153, "Blizzard cold winds"),
    "rec-mountain-wind.wav": (1276, "Wind howl exterior"),
    "rec-radio-static.wav": (1446, "Radio noise static and crackles"),
    "rec-party.wav": (981, "Large talking crowd ambience"),
    "rec-clock-pendulum.wav": (1072, "Old clock pendulum ticking"),
    "rec-clock-close.wav": (1059, "Tick tock clock close up"),
    "rec-heartbeat-slow.wav": (494, "Slow heartbeat"),
    "rec-riot.wav": (376, "Rioting crowd"),
    "rec-hall-murmur.wav": (364, "Big crowd talking loop"),
    "rec-river-sunrise.wav": (2458, "Atmosphere of a river at sunrise (birds)"),
    "rec-torrent.wav": (2461, "Strong flowing waters noise"),
    "rec-river-flow.wav": (2452, "River water flow"),
    "rec-typewriter.wav": (1372, "Old typewriter typing"),
    # video 4 (pahad-ki-shaadi, 21 Dec 2026)
    "rec-birds-morning.wav": (2472, "Morning birds (a hill village at dawn)"),
    "rec-hearth.wav": (1330, "Campfire crackles (the hearth)"),
    "rec-fair-crowd.wav": (368, "People in fair ambience and laughter (the baraat crowd)"),
    # insaan-kaise-bana (24 Dec 2026): Africa, the camp night, Laetoli's rain, Toba's ash, the high plateau
    "rec-savanna.wav": (39, "Crickets and insects in the wild ambience (the savanna)"),
    "rec-crickets-night.wav": (1787, "Summer night crickets (Lucy's camp night)"),
    "rec-rain-light.wav": (2393, "Light rain loop (rain on the Laetoli ash)"),
    "rec-wind-deep.wav": (1177, "Deep cinematic wind hum (the ash cloud, the plateau)"),
    "rec-footsteps-stones.wav": (1270, "Footsteps on stones loop (the Laetoli trail)"),
}
HITS = {
    "rec-radio-squelch.wav": (2561, "Radio static burst"),
    "rec-explosion-far.wav": (2782, "Epic impact afar explosion"),
    "rec-glasses.wav": (2836, "Glasses clinking"),
    "rec-helicopter.wav": (2715, "Helicopter flying far away"),
    "rec-hammer.wav": (833, "Metal hammer hit"),
    "rec-footsteps-snow.wav": (539, "Footsteps on the snow"),
    "rec-rumble.wav": (1296, "Thunder deep rumble (the avalanche)"),
    "rec-stones.wav": (403, "Stone debris falling"),
    "rec-rockfall.wav": (1703, "Explosion with rocks debris"),
    "rec-cave-drop.wav": (3179, "Water drop splashes in cave"),
    "rec-impact-deep.wav": (1143, "Cinematic whoosh deep impact"),
    "rec-impact-big.wav": (788, "Big cinematic impact"),
    "rec-heart-impact.wav": (498, "Deep heartbeat impact"),
    "rec-whoosh.wav": (1486, "Cinematic tunnel reverb woosh"),
    # video 4 (pahad-ki-shaadi): Mixkit has no dhol, conch or musket; these are the nearest honest stand-ins
    "rec-coins.wav": (1939, "Coins handling"),
    "rec-coins-clink.wav": (1993, "Clinking coins"),
    "rec-drums-procession.wav": (2780, "Drums of war call (big drums for the baraat)"),
    "rec-brass-horn.wav": (2289, "Warfare horn (the long horns)"),
    # insaan-kaise-bana (24 Dec 2026)
    "rec-eagle.wav": (70, "Big wild eagle calling (the Taung child's eagle)"),
    "rec-stone-scratch.wav": (3195, "Writing on a stone (Dart scraping the rock with the needle)"),
}


def fetch(name, mid, lufs):
    out = HERE / name
    if out.exists(): return "have"
    with tempfile.TemporaryDirectory() as d:
        src = Path(d) / "a.mp3"
        subprocess.run(["curl", "-s", "-f", "-m", "60", "-A", "Mozilla/5.0", "-o", str(src),
                        f"https://assets.mixkit.co/active_storage/sfx/{mid}/{mid}-preview.mp3"], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", f"loudnorm=I={lufs}:TP=-1.5:LRA=20", "-ar", "44100", "-ac", "2",
                        str(out)], check=True)
    return "ok"


for group, lufs in ((BEDS, -20), (HITS, -14)):
    for name, (mid, what) in group.items():
        print(name, fetch(name, mid, lufs), what)

# a Geiger counter: random clicks, faster in the middle, 6 s
rng = np.random.default_rng(238); sr = 44100; n = 6 * sr; x = np.zeros(n, dtype="float32"); t = 0.0
while t < 6:
    rate = 6 + 22 * np.sin(np.pi * t / 6) ** 2; t += rng.exponential(1 / rate)
    a = int(t * sr)
    if a + 200 < n: x[a:a + 200] += (rng.uniform(0.5, 1) * np.exp(-np.arange(200) / 18) * np.sign(rng.standard_normal(200))).astype("float32")
x = (x / np.abs(x).max() * 0.6).astype("float32")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-ac", "2", str(HERE / "geiger.wav")],
               input=x.tobytes(), check=True)
print("geiger.wav ok")

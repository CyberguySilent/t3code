import sys, wave, numpy as np, soundcard as sc, warnings
warnings.filterwarnings("ignore")
w = wave.open(sys.argv[2]); d = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype("float32") / 32768
next(x for x in sc.all_speakers() if x.name == sys.argv[1]).play(d, samplerate=w.getframerate())

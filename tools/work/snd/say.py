from piper import PiperVoice,SynthesisConfig
import glob,numpy as np
V={k:PiperVoice.load(glob.glob(f'/home/claude/work/snd/dl/x_*{k}*/*/*.onnx')[0]) for k in('dii','miro')}
SR=V['dii'].config.sample_rate
def say(v,t,sp=1.,ns=.7,nw=.9):
    return np.concatenate([c.audio_float_array for c in V[v].synthesize(t,SynthesisConfig(length_scale=1/sp,noise_scale=ns,noise_w_scale=nw))])

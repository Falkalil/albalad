import sherpa_onnx,soundfile as sf,json,numpy as np
from scipy.signal import resample_poly
d='dl/sherpa-onnx-whisper-base/base';r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'-encoder.int8.onnx',decoder=d+'-decoder.int8.onnx',tokens=d+'-tokens.txt',language='ar',num_threads=2)
a,sr=sf.read('vo.wav');J=json.load(open('snd.json'))['vo']
for k,L in J.items():
    for o,l in L:
        x=a[int(o*sr):int((o+l)*sr)]
        if k=='kid' or (k=='hi' and L.index([o,l])==3):x=resample_poly(x,13,10)
        x=resample_poly(x,16000,sr);x=np.concatenate([np.zeros(4000),x,np.zeros(8000)]).astype('f4');s=r.create_stream();s.accept_waveform(16000,x);r.decode_stream(s);print(k,round(l,1),s.result.text)

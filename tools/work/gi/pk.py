import numpy as np
from PIL import Image
A=np.fromfile('ga.bin','u1').reshape(9,535,630,4);B=np.fromfile('gb.bin','u1').reshape(9,535,630,4)
Image.fromarray(A[...,:3].reshape(-1,630,3)).save('../b5/t/gia.webp',quality=90,method=6);Image.fromarray(B[...,:3].reshape(-1,630,3)).save('../b5/t/gib.webp',quality=90,method=6);Image.fromarray(np.stack([A[...,3].reshape(-1,630)]*3,2)).save('../b5/t/gic.webp',quality=85,method=6);print('ok')

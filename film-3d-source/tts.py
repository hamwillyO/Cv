import sherpa_onnx as s,numpy as np,glob
D=glob.glob('sherpa-onnx-supertonic-3*/')[0]
c=s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(D+'duration_predictor.int8.onnx',D+'text_encoder.int8.onnx',D+'vector_estimator.int8.onnx',D+'vocoder.int8.onnx',D+'tts.json',D+'unicode_indexer.bin',D+'voice.bin'),num_threads=2))
T=s.OfflineTts(c)
def dire(t,sid,speed=1.05,steps=16,lang='fr'):
    g=s.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps;g.extra={'lang':lang}
    a=T.generate(t,g);return np.array(a.samples,dtype=np.float32),a.sample_rate
W='sherpa-onnx-whisper-small/small-'
R=s.OfflineRecognizer.from_whisper(W+'encoder.int8.onnx',W+'decoder.int8.onnx',W+'tokens.txt',language='fr',num_threads=2)
def ecoute(a,sr):
    st=R.create_stream();st.accept_waveform(sr,np.pad(a,(8000,20000)));R.decode_stream(st);return st.result.text
def f0(a,sr):
    v=[]
    for i in range(0,len(a)-2048,1024):
        x=a[i:i+2048]
        if (x**2).mean()<4e-4:continue
        x=x-x.mean();r=np.correlate(x,x,'full')[2047:];lo,hi=int(sr/400),int(sr/65)
        k=lo+r[lo:hi].argmax()
        if r[k]>.45*r[0]:v.append(sr/k)
    return (np.percentile(v,[10,50,90]).round() if v else None)

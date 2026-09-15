import zipfile,numpy as np,json,sys,time
cfg=sys.argv[1]; base=f"{__import__('os').environ['HOME']}/mnt/instacart_product/outputs_mlp/{cfg}"
meta=json.load(open(f"{base}/run_meta.json")); n_tr=meta["n_train"]
pos_tr=np.array(meta["n_pos_per_label_all"],float)[meta["top_label_pos"]]; pi=np.clip(pos_tr/n_tr,1e-7,1-1e-7)
z=zipfile.ZipFile(f"{base}/predictions.npz")
def opener(name):
    f=z.open(name); v=np.lib.format.read_magic(f); shape,fo,dt=np.lib.format._read_array_header(f,v); return f,shape,dt
Y=np.load(z.open("Y_te.npy")) if False else None
fy,shy,dty=opener("Y_te.npy"); fp,shp,dtp=opener("p_te.npy")
n,L=shp; CH=4000; rng=np.random.default_rng(0); sub=np.sort(rng.choice(n,40000,replace=False))
eps=1e-7; bce_m=np.zeros(L); bce_c=np.zeros(L); sum_p=np.zeros(L); sum_y=np.zeros(L)
sum_z=np.zeros(L); sum_z2=np.zeros(L); rows_mean_z=[]; rows_npos=[]; Zs=[]; Ys=[]; i=0; t=time.time()
while i<n:
    m=min(CH,n-i)
    P=np.frombuffer(fp.read(m*L*4),dtype=dtp).reshape(m,L).astype(np.float64)
    Yc=np.frombuffer(fy.read(m*L*np.dtype(dty).itemsize),dtype=dty).reshape(m,L).astype(np.float64)
    Pc=np.clip(P,eps,1-eps); Zc=np.log(Pc)-np.log1p(-Pc)
    bce_m+=-(Yc*np.log(Pc)+(1-Yc)*np.log1p(-Pc)).sum(0)
    bce_c+=-(Yc*np.log(pi)+(1-Yc)*np.log1p(-pi)).sum(0)
    sum_p+=P.sum(0); sum_y+=Yc.sum(0); sum_z+=Zc.sum(0); sum_z2+=(Zc**2).sum(0)
    rows_mean_z.append(Zc.mean(1)); rows_npos.append(Yc.sum(1))
    sel=sub[(sub>=i)&(sub<i+m)]-i
    if len(sel): Zs.append(Zc[sel].astype(np.float32)); Ys.append(Yc[sel].astype(np.int8))
    i+=m
    if i%20000<CH: print("rows",i,round(time.time()-t),flush=True)
rmz=np.concatenate(rows_mean_z); rnp=np.concatenate(rows_npos)
Zs=np.concatenate(Zs); Ys=np.concatenate(Ys)
np.savez(f"{__import__('os').environ['HOME']}/diag/{cfg}_acc.npz",bce_m=bce_m,bce_c=bce_c,sum_p=sum_p,sum_y=sum_y,sum_z=sum_z,sum_z2=sum_z2,rmz=rmz,rnp=rnp,Zs=Zs,Ys=Ys,pi=pi,sub=sub,n=n)
print("done",round(time.time()-t))

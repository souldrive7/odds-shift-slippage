import numpy as np,json,os
H=os.environ['HOME']+'/diag'
def rankavg(a):
    u,inv,cnt=np.unique(a,return_inverse=True,return_counts=True)
    cum=np.cumsum(cnt); return (cum-(cnt-1)/2.0)[inv]
def auc(score,y):
    p=y.sum(); q=len(y)-p
    if p==0 or q==0: return np.nan
    r=rankavg(score); return (r[y==1].sum()-p*(p+1)/2)/(p*q)
def corr(a,b): a=a-a.mean(); b=b-b.mean(); return float((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()))
out={}
for c in ["w1","wr"]:
    d=np.load(f"{H}/{c}_acc.npz"); n=int(d["n"]); L=len(d["pi"])
    Zs=d["Zs"]; Ys=d["Ys"]
    res={}
    res["test_bce_model_mean"]=float(d["bce_m"].sum()/(n*L)); res["test_bce_trainprior_const_mean"]=float(d["bce_c"].sum()/(n*L))
    res["frac_labels_model_bce_worse_than_prior"]=float(np.mean(d["bce_m"]>d["bce_c"]))
    mp=d["sum_p"]/n; prev=d["sum_y"]/n
    res["median_ratio_meanpred_over_testprev"]=float(np.median(mp[prev>0]/prev[prev>0]))
    res["corr_logmeanpred_logtrainprior"]=corr(np.log(mp+1e-12),np.log(d["pi"]))
    # variance decomposition of logits (subsample): row effect vs label effect vs residual
    g=float(Zs.mean(dtype=np.float64)); row=Zs.mean(1,dtype=np.float64)-g; col=Zs.mean(0,dtype=np.float64)-g
    tv=float(np.mean([((Zs[k:k+2000].astype(np.float64)-g)**2).mean() for k in range(0,len(Zs),2000)]))
    vr=float((row**2).mean()); vc=float((col**2).mean())
    res["logit_var_share_row"]=vr/tv; res["logit_var_share_label"]=vc/tv; res["logit_var_share_interaction"]=1-(vr+vc)/tv
    # within-label: corr of score with row mean score; row activity
    rm=Zs.mean(1); npos=Ys.sum(1)
    res["corr_rowmeanlogit_vs_rownpos_all_test"]=corr(d["rmz"],d["rnp"])
    aucs=[];aucs_rowmean=[];aucs_res=[]; prevs=[]
    for j in range(L):
        y=Ys[:,j]
        if y.sum()<5: continue
        aucs.append(auc(Zs[:,j],y)); aucs_rowmean.append(auc(rm,y)); aucs_res.append(auc(Zs[:,j].astype(np.float64)-rm,y)); prevs.append(y.mean())
    aucs=np.array(aucs);aucs_rowmean=np.array(aucs_rowmean);aucs_res=np.array(aucs_res);prevs=np.array(prevs)
    res["n_labels_auc"]=int(len(aucs)); res["auc_mean"]=float(np.nanmean(aucs)); res["auc_rowmean_only_mean"]=float(np.nanmean(aucs_rowmean)); res["auc_score_minus_rowmean_mean"]=float(np.nanmean(aucs_res))
    res["frac_labels_auc_below_0.5"]=float(np.mean(aucs<0.5))
    q=np.quantile(prevs,[0,1/3,2/3,1]); res["auc_by_prev_tercile"]=[float(np.nanmean(aucs[(prevs>=q[k])&(prevs<=q[k+1])])) for k in range(3)]
    res["auc_npos_row_only"]=float(np.nanmean([auc(-npos.astype(float)+0,Ys[:,j]) for j in range(0,L,10) if Ys[:,j].sum()>=5]))
    out[c]=res
print(json.dumps(out,indent=1))
json.dump(out,open(f"{H}/diag_result.json","w"),indent=1)

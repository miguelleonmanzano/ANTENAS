import PyNEC as P,numpy as np
F=433.775;lam=299.792458/F
def run(L,d,f=F,mast=None,top=0.,pat=False,refz=50):
    c=P.nec_context();g=c.get_geometry();n=31
    g.wire(1,n,0,0,-L/2,0,0,L/2,.002,1,1); tot=n
    if d: # mastil: z de top-mast a top
        m=int(mast/lam*24)|1
        g.wire(2,m,0,d,top-mast,0,d,top,.025,1,1)
    c.geometry_complete(0);c.gn_card(-1,0,0,0,0,0,0,0)
    c.fr_card(0,1,f,0);c.ex_card(0,1,16,0,1,0,0,0,0,0)
    c.rp_card(0,1,360,0,5,0,0,90,0,0,1,0,0)
    z=c.get_input_parameters(0).get_impedance()[0]
    G=c.get_radiation_pattern(0).get_gain()[0]
    s=abs((z-50)/(z+50));return z,(1+s)/(1-s),G
def tune(d,**k): # largo para X=0
    a,b=.28,.345
    for _ in range(22):
        m=(a+b)/2
        if run(m,d,**k)[0].imag>0:b=m
        else:a=m
    return m
z,s,G=run(tune(None),None);print('libre',round(tune(None)*1e3),np.round(z,1),round(s,2),'G',round(G.max(),2))
for d in(.06,.1,.13,.15,.173,.188,.21,.23,.26,.3,.35):
  for mast,top in((3,1.5),(3,.15)):
    L=tune(d,mast=mast,top=top);z,s,G=run(L,d,mast=mast,top=top)
    # phi=-90 (270) es frente, 90 detras
    print(d,'sobre'if top>1 else'punta',round(L*1e3),np.round(z,1),'ROE%.2f'%s,'frente%.1f lado%.1f detras%.1f min%.1f'%(G[270],G[0],G[90],G.min()))

import sys
sys.path.append("sdk")
from makefun_bars import run, USDC
closes=[]
def ema(v,p):
 k=2.0/(p+1); e=v[0]
 for x in v[1:]: e=x*k+e*(1-k)
 return e
def rsi(v,p=14):
 if len(v)<p+1: return 50.0
 g=sum(max(0,v[i]-v[i-1]) for i in range(-p,0)); l=sum(max(0,v[i-1]-v[i]) for i in range(-p,0))
 return 100.0 if l==0 else 100.0-(100.0/(1.0+(g/l)))
def on_batch(s,b):
 if not b: return []
 sym=b[-1]["symbol"]; closes.append(float(b[-1]["close"]))
 if len(closes)<26: return []
 f,sl,r=ema(closes[-20:],9),ema(closes[-35:],21),rsi(closes,14)
 pos,cash=int(s.positions.get(sym,0)),int(s.cash)
 if f>sl and 45<=r<=72 and cash>100*USDC: return [{"side":"buy","symbol":sym,"notional_quote_units":str(int(cash*0.9)),"max_slippage_bps":50}]
 if (f<sl or r>78) and pos>0: return [{"side":"sell","symbol":sym,"base_units":str(pos),"max_slippage_bps":50}]
 return []
if __name__=="__main__": run(on_batch)

"""Descriptive statistics and regression from scratch."""
import math
def mean(xs): return sum(xs)/len(xs)
def median(xs):
    s=sorted(xs); n=len(s); return s[n//2] if n%2 else (s[n//2-1]+s[n//2])/2
def mode(xs):
    freq={x:xs.count(x) for x in set(xs)}; m=max(freq.values())
    return sorted(x for x,c in freq.items() if c==m)
def variance(xs,sample=True):
    mu=mean(xs); return sum((x-mu)**2 for x in xs)/(len(xs)-1 if sample else len(xs))
def stdev(xs,sample=True): return math.sqrt(variance(xs,sample))
def percentile(xs,p):
    s=sorted(xs); k=(len(s)-1)*p/100; f=int(k); c=min(f+1,len(s)-1)
    return s[f]+(s[c]-s[f])*(k-f)
def quartiles(xs): return percentile(xs,25),percentile(xs,50),percentile(xs,75)
def outliers(xs):
    q1,_,q3=quartiles(xs); iqr=q3-q1
    return [x for x in xs if x<q1-1.5*iqr or x>q3+1.5*iqr]
def correlation(xs,ys):
    mx,my=mean(xs),mean(ys)
    num=sum((x-mx)*(y-my) for x,y in zip(xs,ys))
    den=math.sqrt(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))
    return num/den
def regression(xs,ys):
    mx,my=mean(xs),mean(ys)
    slope=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
    return slope,my-slope*mx
def normal_cdf(z): return 0.5*(1+math.erf(z/math.sqrt(2)))

if __name__=="__main__":
    scores=[72,85,90,85,78,92,88,85,95,67,85,100]
    print("Scores:",scores)
    print(f"mean={mean(scores):.2f} median={median(scores)} mode={mode(scores)}")
    print(f"sample sd={stdev(scores):.2f} population sd={stdev(scores,False):.2f}")
    print("Q1,Q2,Q3 =",quartiles(scores)," outliers:",outliers(scores))
    hours=[1,2,3,4,5,6,7,8]; marks=[45,52,58,65,72,78,85,91]
    slope,intercept=regression(hours,marks)
    print(f"Study hours vs marks: r={correlation(hours,marks):.4f}, marks = {slope:.2f}*hours + {intercept:.2f}")
    print("Predicted marks for 10 hours:",round(slope*10+intercept,1))
    print("P(Z < 1.96) =",round(normal_cdf(1.96),4))

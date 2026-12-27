"""Check individual reflected exponential fields in scaled wedge coordinates."""
import mpmath as mp


def dot(u, v):
    return sum(x*y for x,y in zip(u,v))


def reflect(u, normal):
    return tuple(x-2*dot(u,normal)*y for x,y in zip(u,normal))


def wall(q):
    a=mp.pi/(2*q)
    return mp.sin(a),mp.cos(a)


def surface(q,s,wrong=False):
    # Incident wave and reflected exponents generated in Cartesian coordinates.
    v=(-mp.j*s,mp.mpf(1))
    c=1
    waves=[(c,v)]
    for j in range(1,q+1):
        v=reflect(v,wall(q))
        waves.append((c,v))
        if j<q:
            c*= (v[1]-1)/(v[1]+1)
            if wrong and j==1:
                c=-c
            v=(v[0],-v[1])
            waves.append((c,v))
    return waves


def edge(q,m):
    a=mp.pi/(2*q)
    p=1/mp.sin((2*m+1)*a)
    def vector(j, sign):
        return (-p*mp.cos(j*a),sign*p*mp.sin(j*a))
    waves=[(mp.mpf(1), vector(1,1))]
    c=mp.mpf(1)
    for j in range(1,m+1):
        c*=-mp.tan((m-j+1)*a)/mp.tan((m+j)*a)
        waves.extend([(c,vector(2*j-1,-1)),(c,vector(2*j+1,1))])
    return waves


def defects(q,waves,lam2):
    a=mp.pi/(2*q)
    scale=sum(abs(c) for c,v in waves)
    errors=[abs(dot(v,v)-lam2) for c,v in waves]
    for x in map(mp.mpf,["0","0.13","0.83","2.01"]):
        side=(x*mp.cos(a),-x*mp.sin(a))
        errors.append(abs(sum(c*mp.exp(v[0]*x)*(v[1]-1) for c,v in waves))/scale)
        errors.append(abs(sum(c*mp.exp(dot(v,side))*dot(v,wall(q))
                              for c,v in waves))/scale)
    return max(errors)

def verify(dps):
    mp.mp.dps=dps
    tol=mp.power(10,9-dps)
    counts=[0,0,0]
    worst=0
    for q in range(2,13):
        a=mp.pi/(2*q)
        csc=mp.fsum(1/mp.sin(j*a) for j in range(1,2*q))/4
        shift=sum(mp.tan(mp.pi/4-j*a/2) for j in range(1,q))/2
        edge_sum=sum(1/mp.sin((2*j+1)*a) for j in range(q//2))
        assert abs(csc-(edge_sum+(q%2)/2-mp.mpf("0.25")-shift))<tol
        for s in map(mp.mpf,["0.0001","0.27","0.83","0.9999","1"]):
            waves=surface(q,s)
            err=defects(q,waves,1-s*s)
            ph=sum(mp.atan(s/mp.tan(j*a)) for j in range(1,q))
            err=max(err,abs(waves[-1][0]-(-1)**(q-1)*mp.exp(-2j*ph)))
            worst=max(worst,err)
            assert err<tol
            assert defects(q,surface(q,s,True),1-s*s)>mp.mpf("1e-18")
            counts[0]+=1
        for m in range((q+1)//2):
            waves=edge(q,m)
            err=defects(q,waves,mp.csc((2*m+1)*a)**2)
            worst=max(worst,err)
            assert err<tol
            counts[1]+=1
        for r in range(2,18):
            kappa=mp.mpf((q+r)%2)/2
            extra=q//2+r//2+((q*r)%2)
            assert extra+kappa==mp.mpf(q+r)/2
            assert mp.floor(mp.mpf("123.121")-(q+r-2)/4+kappa)+extra==mp.floor(
                mp.mpf("123.121")+mp.mpf("0.5")+(q+r)/4)
            counts[2]+=1
    print("digits",dps,"surface edge parity",counts,"maximum defect",mp.nstr(worst,5))


if __name__=="__main__":
    for digits in (40,80):
        verify(digits)

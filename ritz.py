"""Independent Ritz check in physical triangles. Diagnostics, not enclosures."""
import numpy as np
from scipy.special import roots_legendre, eval_jacobi, eval_legendre
from scipy.linalg import eigvalsh
from scipy.optimize import brentq
from scipy.integrate import quad

pi = np.pi


def c_wedge(q):
    n = 2*q

    def integrand(u):
        if u < 1.e-4:
            return (n*n-1)/3 - ((n**4-1)/45+(n*n-1)/18)*u*u
        return (n/np.tanh(n*u)-1/np.tanh(u))/np.sinh(u)

    return quad(integrand,0,45,epsabs=1e-10)[0]/(2*pi)


def ritz(deg):
    # s is the orientation along a horizontal slice. w grows from the
    # vertex (0) toward the full free boundary (1).
    t, v = roots_legendre(deg+2)
    s = w = (t+1)/2
    quadrature = np.sqrt(np.outer(v/2,v*w/2)).ravel()
    iw = []
    dw = []
    top = []
    for i in range(deg+1):
        angular = eval_legendre(i,t) * np.sqrt(2*i+1)
        grad = (i+1)*eval_jacobi(i-1,1,1,t)*np.sqrt(2*i+1) if i else t*0
        for j in range(deg-i+1):
            weight = np.sqrt(2*(i+j+1))
            a = eval_jacobi(j,0,2*i+1,t)*weight
            b = ((j+2*i+2)*eval_jacobi(j-1,1,2*i+2,t)*weight
                 if j else t*0)
            iw.append(quadrature*np.outer(grad,w**(i-1)*a).ravel())
            dw.append(quadrature*np.outer(angular,i*w**(i-1)*a+w**i*b).ravel())
            top.append(np.eye(deg+1)[i]*weight)
    x = np.asarray(iw)
    z = np.asarray(dw)-x*np.repeat(s,len(s))
    return x@x.T, x@z.T+z@x.T, z@z.T, np.asarray(top)@np.asarray(top).T


def targets(q,r,T):
    # L=M=1. Roots in the horizontal wavenumber, not Steklov eigenvalues.
    vals = []
    angles=[]
    for k in (q,r):
        vals.extend([-T*T/np.sin((2*m+1)*pi/(2*k))**2 for m in range(k//2)])
        angles.extend([pi*j/(2*k) for j in range(1,k)])
    if (q*r)%2:
        vals.append(-T*T)
    c=1/np.tan(angles)
    shift=0.5*((q+r)%2)
    assert T>np.sum(c)
    def phase(x):
        return (x-np.sum(np.arctan(c*x/T)))/pi+shift
    for m in range(1,int(phase(T))+1):
        k = brentq(lambda x: phase(x)-m,0,T)
        vals.append(k*k-T*T)
    return np.sort(vals)


def solve(data,q,r,T):
    Kxx,Kxz,Kzz,top=data
    a,b=pi/(2*q),pi/(2*r)
    height=1/(1/np.tan(a)+1/np.tan(b))
    apex=height/np.tan(a)
    H=Kxx+(Kzz+apex*Kxz+apex**2*Kxx)/height**2 - T*top/height
    return eigvalsh(H,subset_by_value=(-np.inf,-1.e-8))


if __name__=="__main__":
    for degree in (28,40,52):
        data=ritz(degree)
        for q,r in [(2,2),(2,3),(3,3),(2,4),(3,4),(2.5,3.5)]:
            T=35.7
            values=solve(data,q,r,T)
            count=np.ceil(np.sqrt(-values)/pi).sum()
            trend=T*T/(4*pi)+T*(0.5+c_wedge(q)+c_wedge(r))/pi
            discrepancy="off-grid"
            if isinstance(q,int):
                ref=targets(q,r,T)
                discrepancy=(np.max(abs(ref-values)) if len(values)==len(ref)
                             else "count mismatch")
            print(degree,q,r,len(values),int(count),round(trend,4),discrepancy,flush=True)

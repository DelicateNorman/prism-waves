"""Test the regularized wedge expression against truncated radial heat integrals."""
import numpy as np
from scipy.special import ive
from scipy.integrate import quad
from ritz import c_wedge


def heat(p, upper, modes):
    def difference(t):
        u=t*t
        terms=ive(np.arange(1,modes+1)*p,u)
        return (p*(ive(0,u)+2*terms.sum())-1)/np.sqrt(2*np.pi)
    return quad(difference,0,upper,epsabs=1e-11)[0]


for p in [2.5,3,4,np.sqrt(23),7.96]:
    exact_form=c_wedge(p/2)
    a=heat(p,12,139)
    b=heat(p,18,215)
    print("wedge",round(p,6),"angle integral",round(exact_form,12),
          "two heat differences",a-exact_form,b-exact_form)
    assert abs(a-exact_form)<1e-9 and abs(b-exact_form)<1e-9

for p in range(2,31):
    image_sum=np.sum(1/np.sin(np.pi*np.arange(1,p)/p))/4
    assert abs(c_wedge(p/2)-image_sum)<1e-9
print("29 finite image checks passed")

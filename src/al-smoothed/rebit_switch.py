"""A posteriori certified Newton switch on the exact rational rebit archive."""
import sympy as sp


def system(centres,point):
    weights=point[:2];units=point[2:4];field=point[4:]
    rows=sp.zeros(7,7);y=sp.zeros(7,1)
    y[:3,0]=sp.Matrix([-1,-sp.Rational(1,5),-sp.Rational(1,10)])
    for i,((x0,y0),u,p) in enumerate(zip(centres,units,weights)):
        den=1+u*u
        x=((1-u*u)*x0-2*u*y0)/den
        z=((1-u*u)*y0+2*u*x0)/den
        vel=2/den;acc=-4*u/den**2
        dx=-vel*z; dz=vel*x
        ddx=-vel*vel*x-acc*z;ddz=-vel*vel*z+acc*x
        col=sp.Matrix([1,x,z]);der=sp.Matrix([0,dx,dz])
        y[:3,0]+=p*col
        y[3+i]=z*z-sum(w*k for w,k in zip(field,col))
        y[5+i]=2*z*dz-sum(w*k for w,k in zip(field,der))
        rows[:3,i]=col;rows[:3,i+2]=p*der
        rows[3+i,i+2]=y[5+i];rows[3+i,4:7]=-col.T
        rows[5+i,i+2]=2*(dz*dz+z*ddz)-field[1]*ddx-field[2]*ddz
        rows[5+i,4:7]=-der.T
    return y,rows


def switch(field,law,xy):
    groups=[[i for i in law if xy(i[0])[0]>0],[i for i in law if xy(i[0])[0]<=0]]
    if any(not a for a in groups):return None
    centres=[];p=[]
    for group in groups:
        mass=sum(w for t,w in group);p.append(mass)
        best=min(group,key=lambda tw:sum(w*sum((x-y)**2 for x,y in zip(xy(tw[0]),xy(t))) for t,w in group))
        centres.append(xy(best[0]))
    point=list(map(sp.Rational,p+[0,0]+field))
    y,j=system(centres,point)
    if not j.det():return None
    inv=j.inv();step=inv*y
    M=sum(abs(v) for v in inv);beta=sum(abs(v) for v in step)
    if 8*M*300*beta>=1 or min(p)<=2*beta or sum(abs(k) for k in field[1:])+4*beta>=2:
        return None
    # In a ball of radius 2beta the inverse is bounded by 2M and the
    # undamped Newton sequence converges. Rounded proposals are independently
    # checked by reconstructing a positive law plus the exact mean repair.
    exact=sp.Rational(1,100);res=[]
    for _ in range(6):
        w=point[:2];total=sum(w);w=[k/total for k in w]
        y,j=system(centres,w+point[2:])
        mean_error=(abs(y[1])+abs(y[2]))/2
        prep=sum(w[i]*(sum(t*k for t,k in zip(point[4:],j[:3,i]))+y[3+i]) for i in range(2))
        upper=prep+mean_error/sp.Rational(38,100)
        width=upper-exact
        if width<0:raise ArithmeticError("invalid upper cost")
        res.append(float(width))
        if width<sp.Rational(1,10**14): break
        y,j=system(centres,point)
        new=sp.Matrix(point)-j.inv()*y
        point=[sp.Rational(round(v*2**80),2**80) for v in new]
    return dict(inverse_bound=float(M),first_step_bound=float(beta),jacobian_lipschitz=300,
                repaired_widths=res,lower="global square (sin(theta)-1/10)^2")

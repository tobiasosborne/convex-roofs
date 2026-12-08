"""Exact contact, identifiability and Fisher checks for the algebraic geometry examples.
From the repository root: bin/light -- .venv/bin/python explore/measures-on-cpn-2/checks/algebra_examples.py
All input coordinates and assertions are exact in SymPy.
"""
from sympy import I, Matrix, Rational, diag, eye, expand, factor, kronecker_product, simplify, sqrt, symbols, trace

x, y, t = symbols("x y t", real=True)
oval = (x*x - 1)**2 + y*y - Rational(1,4)
assert factor(oval.subs(y,Rational(1,2))) == (x-1)**2*(x+1)**2
for contact in (-1,1):
    assert oval.diff(x).subs(x,contact) == 0
    assert oval.diff(y).subs(y,Rational(1,2)) == 1

qubit_cost = Matrix([[0,1,0],[1,1,0],[0,0,0]])
least = (1-sqrt(5))/2
assert expand(qubit_cost.charpoly(t).as_expr().subs(qubit_cost.charpoly(t).gen,least)).simplify() == 0
assert all(value.is_nonnegative for value in (qubit_cost-least*eye(3)).eigenvals())

# In a quadratic two-ray moment, the holomorphic kernel form z0*z1 isolates the poles.
q = Rational(2,7)
moment = diag(q,0,1-q)
assert moment.nullspace() == [Matrix([0,1,0])]
assert Matrix([1,sqrt(2)*t,t*t]).dot(moment.nullspace()[0]) == sqrt(2)*t

# Direct SLD solve and Yu's diagonal expression at a rational, non-diagonal qutrit.
rotation = Matrix([[3,-4,0],[4,3,0],[0,0,5]])/5
s = [Rational(1,2), Rational(1,3), Rational(1,6)]
rho = rotation * diag(*s) * rotation.T
A = Matrix([[1,I,1],[-I,0,2],[1,2,3]])
comm = -I*(A*rho-rho*A)
superoperator = (kronecker_product(rho,eye(3))+kronecker_product(eye(3),rho.T))/2
sld = (superoperator.inv()*comm.reshape(9,1)).reshape(3,3)
spectral_A = rotation.T*A*rotation
expected = sum((s[i]-s[j])**2*abs(spectral_A[i,j])**2/(2*(s[i]+s[j]))
               for i in range(3) for j in range(3))
roof = simplify(trace(comm*sld)/4)
assert roof == expected and roof.is_rational
print("exact bitangent, qubit quadratic, two-pole quadratic moment and qutrit Fisher checks passed",
      "Fisher roof =", roof)

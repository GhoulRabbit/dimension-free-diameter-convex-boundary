"""Integer checks for the polynomial deformation. Python 3, standard library."""
from math import comb, prod
from fractions import Fraction as Q

# Rows are indexed by powers of X. Entries in a row use ascending powers of Y.
U = [[1, -917, 1000, -655, 172], [-95, 629, -739, 297],
     [-37, 481, -449], [67, -46], [-35]]
W = [[606, -1000, 741, -207], [-363, 523, -239], [-565, 597], [54]]
gain = 45 + sum(Q(row[0], 2*i+1) for i, row in enumerate(U))
assert gain == Q(3974, 315)

def plus(*terms):
    ans = {}
    for factor, poly in terms:
        for key, value in poly.items():
            ans[key] = ans.get(key, 0) + factor*value
    return {k:v for k,v in ans.items() if v}

def mul(f, g):
    ans = {}
    for (i,j), a in f.items():
        for (k,l), b in g.items():
            key = (i+k, j+l)
            ans[key] = ans.get(key, 0) + a*b
    return ans

def rows(array):
    return {(i,j):v for i,row in enumerate(array) for j,v in enumerate(row)}

u, w = rows(U), rows(W)
v = plus((1,u), (1,mul({(0,1):1},w)))

def D(f, axis):
    return {(i-1+axis,j-axis):a*(i,j)[axis]
            for (i,j),a in f.items() if (i,j)[axis]}

def second(f, axis):
    return {(i-1+axis,j-axis):2*(i,j)[axis]*(2*(i,j)[axis]-1)*a
            for (i,j),a in f.items() if (i,j)[axis]}

def lap(f):
    return plus((1,second(f,0)), (1,second(f,1)))

# The matrix has entries A, sqrt(XY) B, D. H is the angular coefficient.
A = plus((-1,second(v,0)), (-2,D(u,1)))
B = plus((-4,D(D(v,0),1)), (-2,D(w,0)))
C = plus((-1,second(v,1)), (-4,D(v,1)), (2,D(u,1)))
H = plus((-2,w), (-4,D(v,1)))
base = plus((-1,lap(u)))
A1 = plus((1,A), (1,base))
C1 = plus((1,C), (1,base))
H1 = plus((-1,lap(v)), (-4,D(v,1)))

def det(a,c):
    return plus((1,mul(a,c)), (-1,mul({(1,1):1},mul(B,B))))

def on_edge(f):
    return plus(*[(a*(-1)**k*comb(j,k), {(i+k,0):1})
                  for (i,j),a in f.items() for k in range(j+1)])

def radial(f):
    return {(i,j):2*(i+j)*a for (i,j),a in f.items()}

axial = plus((1,on_edge(plus((1,radial(u)), (-1,u)))),
             (405,{(5,0):1}), (-4050,{(4,0):1,(5,0):-1}))
angular = plus((1,on_edge(plus((1,radial(v)), (-1,u)))), (405,{(5,0):1}))

def falling(j,k):
    return prod(range(j-k+1,j+1))

def minimum(f, N, edge=False):
    d = max(i+j for i,j in f)
    F = [[falling(i,k) for k in range(d+1)] for i in range(N+1)]
    terms = [(a*falling(N-i-j,d-i-j),i,j) for (i,j),a in f.items()]
    small = min(sum(a*F[s][i]*F[t][j] for a,i,j in terms)
                for s in range(N+1) for t in range(1 if edge else N+1-s))
    return Q(small,falling(N,d))

names = ('A1','C1','det1','H1','A','C','det','H','axial','angular')
cases = [A1,C1,det(A1,C1),H1,A,C,det(A,C),H,axial,angular]
if __name__ == '__main__':
    for name, poly, N, expected in zip(names, cases,
            [128,64,128,4,4,16,16,16,32,16],
            [8,8,187,659,290,1,2224,1,4,5]):
        z = minimum(poly, N, name in ('axial','angular'))
        assert z.numerator//z.denominator == expected > 0
        print(name, N, z, 'floor', expected)
    print('All signs certified. Axial gain per half diameter', gain)


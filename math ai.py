#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════╗
║     🧠 TECHGLOBAL ULTIMATE MATH SOLVER v3.0              ║
║     Built by Vinnias Mbuthia (TechGlobal)                ║
║     Portfolio: https://vinnius-portfolio-4bcd.vercel.app  ║
║     Kenya Government Cybersecurity Division              ║
║                                                          ║
║     Covers: Primary, Secondary, University,               ║
║     Engineering, Medical, Agriculture, Finance,           ║
║     Computer Science, Physics, Chemistry, Statistics      ║
╚══════════════════════════════════════════════════════════╝
"""

import os, sys, math as m, random, json, time
import numpy as np
import sympy as sp
from sympy import symbols, solve, diff, integrate, limit, series, simplify, expand, factor
from sympy import sin, cos, tan, log, exp, sqrt, pi, E, oo

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

class C:
    H = '\033[95m'; B = '\033[94m'; C = '\033[96m'; G = '\033[92m'
    Y = '\033[93m'; R = '\033[91m'; W = '\033[0m'; BD = '\033[1m'

def hdr(t):
    print(f"\n{C.BD}{C.C}{'═'*55}{C.W}")
    print(f"{C.BD}{C.C}  {t}{C.W}")
    print(f"{C.BD}{C.C}{'═'*55}{C.W}\n")

def res(l, v): print(f"  {C.G}{l}:{C.W} {C.BD}{v}{C.W}")
def inf(l, v): print(f"  {C.Y}{l}:{C.W} {v}")
def err(m): print(f"  {C.R}Error: {m}{C.W}")

x, y, z, t = sp.symbols('x y z t')

# ================================================
# 1. ARITHMETIC & NUMBER THEORY
# ================================================
def arithmetic():
    hdr("🔢 BASIC ARITHMETIC")
    print("  +, -, *, /, **, sqrt, %, // (floor div)")
    expr = input("  Expression: ").strip().replace('sqrt','m.sqrt').replace('^','**')
    try:
        r = eval(expr, {"__builtins__": None}, {"m": m, "pi": m.pi, "e": m.e})
        res("Result", r)
    except Exception as e: err(e)

def num_theory():
    hdr("🔐 NUMBER THEORY")
    try:
        n = int(input("  Number: "))
        res("Factors", [i for i in range(1,n+1) if n%i==0])
        res("Prime Factors", sp.factorint(n))
        res("Is Prime?", sp.isprime(n))
        res("Factorial (!)", sp.factorial(n))
        res("Is Perfect?", sum([i for i in range(1,n) if n%i==0])==n)
        res("Is Square?", int(m.sqrt(n))**2==n)
        res("Digits Sum", sum(int(d) for d in str(n)))
        res("GCD/HCF (with 60)", m.gcd(n,60))
        res("LCM (with 60)", (n*60)//m.gcd(n,60))
        phi = sum(1 for i in range(1,n) if m.gcd(i,n)==1)
        res("Euler φ(n)", phi)
        print(f"\n  {C.Y}Sequences:{C.W}")
        res(f"Triangular T({n})", n*(n+1)//2)
        res(f"Fibonacci F({n})", round((((1+m.sqrt(5))/2)**n)/m.sqrt(5)))
        res(f"Catalan C({n})", int(sp.binomial(2*n,n)//(n+1)))
    except Exception as e: err(e)

# ================================================
# 2. ALGEBRA
# ================================================
def algebra():
    hdr("📐 ALGEBRA SOLVER")
    print("  1. Linear Equation    2. Quadratic    3. System of Eqs")
    print("  4. Simplify           5. Expand       6. Factor")
    print("  7. Polynomial Roots   8. Inequalities")
    c = input("\n  Choose: ").strip()
    try:
        if c=='1':
            eq = input("  Equation (e.g., 3*x+7=22): ")
            l,r = eq.split('='); s = sp.solve(sp.Eq(eval(l),eval(r)),x)
            res("x =", s)
        elif c=='2':
            a=float(input("a: ")); b=float(input("b: ")); c2=float(input("c: "))
            D=b**2-4*a*c2
            inf("Discriminant", D)
            if D>=0:
                r1=(-b+m.sqrt(D))/(2*a); r2=(-b-m.sqrt(D))/(2*a)
                res("Roots", f"x₁={r1:.4f}, x₂={r2:.4f}")
            else:
                real=-b/(2*a); imag=m.sqrt(-D)/(2*a)
                res("Complex Roots", f"{real:.4f} ± {imag:.4f}i")
        elif c=='3':
            e1=input("Eq1 (e.g., 2*x+y=7): "); e2=input("Eq2 (e.g., x-y=2): ")
            l1,r1=e1.split('='); l2,r2=e2.split('=')
            s=sp.solve((sp.Eq(eval(l1),eval(r1)),sp.Eq(eval(l2),eval(r2))),(x,y))
            res("Solution", s)
        elif c=='4': res("Simplified", sp.simplify(input("Expression: ")))
        elif c=='5': res("Expanded", sp.expand(input("Expression: ")))
        elif c=='6': res("Factored", sp.factor(input("Expression: ")))
        elif c=='7':
            p=input("Polynomial (e.g., x**3-6*x**2+11*x-6): ")
            rts=sp.solve(p,x); res("Roots", rts)
        elif c=='8':
            ieq=input("Inequality (e.g., x**2-4>0): ")
            res("Solution", sp.solve_univariate_inequality(eval(ieq),x))
    except Exception as e: err(e)

# ================================================
# 3. CALCULUS
# ================================================
def calculus():
    hdr("∫ CALCULUS")
    print("  1. Derivative  2. Integral  3. Definite Integral")
    print("  4. Limit       5. Series    6. Partial Derivative")
    c = input("\n  Choose: ").strip()
    try:
        if c in ['1','2','3','4','5']:
            expr = input("  f(x) = ").strip()
            fx = eval(expr) if 'x' in expr else sp.sympify(expr)
            if c=='1':
                o = input("  Order (default 1): ") or '1'
                res(f"d{'' if o=='1' else o}f/dx{'' if o=='1' else o}", sp.diff(fx,x,int(o)))
            elif c=='2': res("∫ f(x) dx", sp.integrate(fx,x))
            elif c=='3':
                a=float(input("  From a: ")); b=float(input("  To b: "))
                r=sp.integrate(fx,(x,a,b))
                res("Result", f"{r} = {float(r):.6f}")
            elif c=='4':
                pt=input("  x → (0, oo, -oo): ").strip()
                pv=sp.oo if pt=='oo' else (-sp.oo if pt=='-oo' else float(pt))
                res("Limit", sp.limit(fx,x,pv))
            elif c=='5':
                pt=input("  Around x = ").strip() or '0'
                od=input("  Order: ").strip() or '6'
                res("Series", sp.series(fx,x,float(pt),int(od)))
        elif c=='6':
            y2=sp.symbols('y')
            expr=input("  f(x,y) = ").strip()
            fx=eval(expr)
            res("∂f/∂x", sp.diff(fx,x))
            res("∂f/∂y", sp.diff(fx,y2))
    except Exception as e: err(e)

# ================================================
# 4. GEOMETRY (2D & 3D)
# ================================================
def geometry():
    hdr("📐 GEOMETRY")
    print("  1. Triangle    2. Circle     3. Rectangle")
    print("  4. Sphere      5. Cylinder   6. Cone")
    print("  7. Cuboid      8. Pyramid    9. Regular Polygon")
    c = input("\n  Choose: ").strip()
    try:
        if c=='1':
            b=float(input("Base: ")); h=float(input("Height: "))
            s1=float(input("Side1: ")); s2=float(input("Side2: ")); s3=float(input("Side3: "))
            res("Area", f"{0.5*b*h:.4f}"); res("Perimeter", f"{s1+s2+s3:.4f}")
            s=(s1+s2+s3)/2; res("Area (Heron)", f"{m.sqrt(s*(s-s1)*(s-s2)*(s-s3)):.4f}")
        elif c=='2':
            r=float(input("Radius: "))
            res("Area", f"{m.pi*r**2:.4f}"); res("Circumference", f"{2*m.pi*r:.4f}")
            res("Sector Area (60°)", f"{m.pi*r**2*60/360:.4f}")
        elif c=='3':
            l=float(input("Length: ")); w=float(input("Width: "))
            res("Area", f"{l*w:.4f}"); res("Perimeter", f"{2*(l+w):.4f}"); res("Diagonal", f"{m.sqrt(l**2+w**2):.4f}")
        elif c=='4':
            r=float(input("Radius: "))
            res("Surface Area", f"{4*m.pi*r**2:.4f}"); res("Volume", f"{(4/3)*m.pi*r**3:.4f}")
        elif c=='5':
            r=float(input("Radius: ")); h=float(input("Height: "))
            res("Curved SA", f"{2*m.pi*r*h:.4f}"); res("Total SA", f"{2*m.pi*r*(r+h):.4f}")
            res("Volume", f"{m.pi*r**2*h:.4f}")
        elif c=='6':
            r=float(input("Radius: ")); h=float(input("Height: "))
            l=m.sqrt(r**2+h**2)
            res("Slant Height", f"{l:.4f}"); res("Curved SA", f"{m.pi*r*l:.4f}")
            res("Volume", f"{(1/3)*m.pi*r**2*h:.4f}")
        elif c=='7':
            l=float(input("Length: ")); w=float(input("Width: ")); h=float(input("Height: "))
            res("Surface Area", f"{2*(l*w+w*h+l*h):.4f}")
            res("Volume", f"{l*w*h:.4f}"); res("Diagonal", f"{m.sqrt(l**2+w**2+h**2):.4f}")
        elif c=='8':
            b=float(input("Base Area: ")); h=float(input("Height: "))
            res("Volume", f"{(1/3)*b*h:.4f}")
        elif c=='9':
            n=int(input("Number of sides: ")); s=float(input("Side length: "))
            area=(n*s**2)/(4*m.tan(m.pi/n))
            res("Area", f"{area:.4f}"); res("Perimeter", f"{n*s:.4f}")
            res("Interior Angle", f"{(n-2)*180/n:.2f}°")
    except Exception as e: err(e)

# ================================================
# 5. TRIGONOMETRY
# ================================================
def trigonometry():
    hdr("📐 TRIGONOMETRY")
    print("  1. Evaluate   2. Inverse   3. Solve Equation")
    print("  4. Identities  5. Triangle Solver (SSS/SAS/ASA)")
    c = input("\n  Choose: ").strip()
    try:
        if c=='1':
            f=input("Function (sin/cos/tan): ").strip().lower()
            a=float(input("Angle (degrees): "))
            rad_val=m.radians(a)
            r={'sin':m.sin(rad_val),'cos':m.cos(rad_val),'tan':m.tan(rad_val)}.get(f,0)
            res(f"{f}({a}°)", r)
        elif c=='2':
            v=float(input("Value: "))
            res("arcsin (deg)", f"{m.degrees(m.asin(v)):.4f}°")
            res("arccos (deg)", f"{m.degrees(m.acos(v)):.4f}°")
            res("arctan (deg)", f"{m.degrees(m.atan(v)):.4f}°")
        elif c=='3':
            eq=input("Equation (e.g., sin(x)-0.5): ").strip()
            res("Solutions [0,2π]", sp.solve(eq,x))
        elif c=='4':
            print(f"\n  {C.Y}Fundamental Identities:{C.W}")
            print("    sin²θ + cos²θ = 1"); print("    1 + tan²θ = sec²θ")
            print("    1 + cot²θ = csc²θ"); print("    sin(2θ) = 2sinθcosθ")
            print("    cos(2θ) = cos²θ - sin²θ")
            a=float(input("\n  Verify with angle (°): "))
            rad_val=m.radians(a)
            s,c2,t2=m.sin(rad_val),m.cos(rad_val),m.tan(rad_val)
            res("sin²+cos²", f"{s**2+c2**2:.10f} (should be 1)")
        elif c=='5':
            print("  Known values (0 for unknown):")
            a=float(input("Side a: ")); b=float(input("Side b: ")); c2=float(input("Side c: "))
            A=float(input("Angle A (°): ")); B=float(input("Angle B (°): ")); C=float(input("Angle C (°): "))
            # SSS - Law of Cosines
            if a>0 and b>0 and c2>0 and A==0:
                A=m.degrees(m.acos((b**2+c2**2-a**2)/(2*b*c2)))
                res("Angle A", f"{A:.2f}°")
            if a>0 and b>0 and C>0 and c2==0:
                c2=m.sqrt(a**2+b**2-2*a*b*m.cos(m.radians(C)))
                res("Side c (Law of Cosines)", f"{c2:.2f}")
            # Area
            if a>0 and b>0 and C>0:
                area=0.5*a*b*m.sin(m.radians(C))
                res("Area", f"{area:.2f}")
    except Exception as e: err(e)

# ================================================
# 6. STATISTICS & PROBABILITY
# ================================================
def statistics():
    hdr("📊 STATISTICS")
    d=input("  Data (comma-separated, e.g., 45,67,89,23): ").strip()
    try:
        data=sorted([float(x.strip()) for x in d.split(',')])
        n=len(data)
        mean=np.mean(data); med=np.median(data); std=np.std(data); var=np.var(data)
        res("Count", n); res("Sum", sum(data)); res("Mean", f"{mean:.4f}")
        res("Median", f"{med:.4f}"); res("Mode", "See frequency distribution")
        res("Range", f"{max(data)-min(data):.4f}")
        res("Variance (σ²)", f"{var:.4f}"); res("Std Dev (σ)", f"{std:.4f}")
        res("Q1 (25th)", f"{np.percentile(data,25):.4f}")
        res("Q2 (50th)", f"{np.percentile(data,50):.4f}")
        res("Q3 (75th)", f"{np.percentile(data,75):.4f}")
        res("IQR", f"{np.percentile(data,75)-np.percentile(data,25):.4f}")
        res("Min", f"{min(data):.4f}"); res("Max", f"{max(data):.4f}")
        res("Sum of Squares", f"{sum(x**2 for x in data):.4f}")
        res("RMS", f"{m.sqrt(sum(x**2 for x in data)/n):.4f}")
        # Frequency
        from collections import Counter
        freq=Counter(data)
        print(f"\n  {C.Y}Frequency:{C.W}")
        for v,count in sorted(freq.items()): print(f"    {v:10.2f}: {'█'*count} ({count})")
    except Exception as e: err(e)

# ================================================
# 7. LINEAR ALGEBRA
# ================================================
def linear_algebra():
    hdr("📐 LINEAR ALGEBRA")
    print("  1. Matrix Ops  2. Determinant  3. Inverse")
    print("  4. Eigenvalues  5. Solve Ax=b  6. Rank")
    c=input("\n  Choose: ").strip()
    try:
        r=int(input("  Rows: ")); col=int(input("  Columns: "))
        print("  Enter matrix row by row (space-separated):")
        M=[]
        for i in range(r):
            row=[float(x) for x in input(f"  Row {i+1}: ").split()]
            M.append(row)
        M=np.array(M)
        if c=='1':
            res("Matrix", f"\n{M}")
            res("Transpose", f"\n{M.T}")
            res("Trace", f"{np.trace(M):.4f}")
        elif c=='2':
            if r==col: res("det(A)", f"{np.linalg.det(M):.6f}")
            else: err("Need square matrix")
        elif c=='3':
            if r==col:
                try: res("A⁻¹", f"\n{np.linalg.inv(M)}")
                except: err("Singular matrix")
        elif c=='4':
            if r==col:
                vals,vecs=np.linalg.eig(M)
                res("Eigenvalues", vals)
                res("Eigenvectors", f"\n{vecs}")
        elif c=='5':
            b=[float(x) for x in input("  Constants b: ").split()]
            res("x =", np.linalg.solve(M,b))
        elif c=='6': res("Rank", np.linalg.matrix_rank(M))
    except Exception as e: err(e)

# ================================================
# 8. PHYSICS
# ================================================
def physics():
    hdr("⚡ PHYSICS")
    print("  1. Kinematics      2. Force/Newton    3. Energy/Work")
    print("  4. Electricity     5. Waves           6. Gravitation")
    print("  7. Thermodynamics  8. Optics          9. Fluid Mechanics")
    c=input("\n  Choose: ").strip()
    try:
        if c=='1':
            u=input("Initial u (m/s): ").strip(); v=input("Final v (m/s): ").strip()
            a=input("Accel a (m/s²): ").strip(); t2=input("Time t (s): ").strip()
            s=input("Displacement s (m): ").strip()
            u=float(u) if u else None; v=float(v) if v else None
            a=float(a) if a else None; t2=float(t2) if t2 else None
            s=float(s) if s else None
            if u!=None and t2!=None and a!=None and v==None: v=u+a*t2; res("v (v=u+at)", f"{v:.2f} m/s")
            if u!=None and t2!=None and a!=None and s==None: s=u*t2+0.5*a*t2**2; res("s (ut+½at²)", f"{s:.2f} m")
            if u!=None and v!=None and a!=None and s==None: s=(v**2-u**2)/(2*a); res("s (v²=u²+2as)", f"{s:.2f} m")
            if u!=None and v!=None and t2!=None and a==None: a=(v-u)/t2; res("a", f"{a:.2f} m/s²")
        elif c=='2':
            m2=float(input("Mass (kg): ")); a=float(input("Acceleration (m/s²): "))
            res("Force F=ma", f"{m2*a:.2f} N")
            w=m2*9.81; res("Weight W=mg", f"{w:.2f} N")
            mu=float(input("Friction coeff μ: ")); res("Friction f=μN", f"{mu*w:.2f} N")
        elif c=='3':
            m2=float(input("Mass (kg): ")); v=float(input("Velocity (m/s): "))
            res("KE=½mv²", f"{0.5*m2*v**2:.2f} J")
            h=float(input("Height (m): ")); res("PE=mgh", f"{m2*9.81*h:.2f} J")
            res("Total Mechanical Energy", f"{0.5*m2*v**2+m2*9.81*h:.2f} J")
        elif c=='4':
            V=input("Voltage (V): ").strip(); I=input("Current (A): ").strip()
            R=input("Resistance (Ω): ").strip()
            if V and I: res("Power P=VI", f"{float(V)*float(I):.2f} W")
            if V and I and not R: res("R=V/I", f"{float(V)/float(I):.2f} Ω")
            if V and R: res("I=V/R", f"{float(V)/float(R):.4f} A")
        elif c=='5':
            f2=float(input("Frequency (Hz): ")); wl=float(input("Wavelength (m): "))
            res("v=fλ", f"{f2*wl:.2f} m/s"); res("Period T=1/f", f"{1/f2:.4f} s")
        elif c=='6':
            m1=float(input("Mass 1 (kg): ")); m2v=float(input("Mass 2 (kg): "))
            r=float(input("Distance (m): ")); G=6.67430e-11
            F=G*m1*m2v/r**2; res("F=Gm₁m₂/r²", f"{F:.6e} N")
            res("g on Earth", f"{G*5.972e24/(6.371e6)**2:.2f} m/s²")
        elif c=='7':
            T2=float(input("Temperature (°C): ")); res("Kelvin", f"{T2+273.15:.2f} K")
            res("Fahrenheit", f"{T2*9/5+32:.2f} °F")
            m2=float(input("Mass (kg): ")); c2=float(input("Specific heat (J/kgK): "))
            dT=float(input("ΔT (K): ")); res("Q=mcΔT", f"{m2*c2*dT:.2f} J")
        elif c=='8':
            f2=float(input("Focal length (m): ")); res("Power (diopters)", f"{1/f2:.2f} D")
            u2=float(input("Object distance u (m): ")); v2=float(input("Image distance v (m): "))
            res("1/f = 1/u + 1/v", f"f = {1/(1/u2+1/v2):.4f} m")
        elif c=='9':
            rho=float(input("Density (kg/m³): ")); V2=float(input("Volume (m³): "))
            res("Mass=ρV", f"{rho*V2:.2f} kg")
            P=float(input("Pressure (Pa): ")); A=float(input("Area (m²): "))
            res("F=PA", f"{P*A:.2f} N")
            h=float(input("Depth (m): ")); res("P=ρgh", f"{rho*9.81*h:.2f} Pa")
    except Exception as e: err(e)

# ================================================
# 9. CHEMISTRY
# ================================================
def chemistry():
    hdr("🧪 CHEMISTRY")
    masses={'H':1.008,'He':4.003,'Li':6.941,'Be':9.012,'B':10.811,'C':12.011,'N':14.007,'O':15.999,'F':18.998,'Ne':20.180,'Na':22.990,'Mg':24.305,'Al':26.982,'Si':28.086,'P':30.974,'S':32.065,'Cl':35.453,'K':39.098,'Ca':40.078,'Fe':55.845,'Cu':63.546,'Zn':65.380,'Br':79.904,'Ag':107.868,'I':126.904,'Ba':137.327,'Au':196.967,'Hg':200.590,'Pb':207.200}
    print("  1. Molar Mass  2. Moles  3. Concentration")
    print("  4. Dilution    5. pH     6. Gas Laws")
    print("  7. Stoichiometry")
    c=input("\n  Choose: ").strip()
    try:
        if c=='1':
            f=input("Formula (e.g., H2O): ").strip()
            mass,i=0.0,0
            while i<len(f):
                e=f[i]; i+=1
                while i<len(f) and f[i].islower(): e+=f[i]; i+=1
                cnt=0
                while i<len(f) and f[i].isdigit(): cnt=cnt*10+int(f[i]); i+=1
                if cnt==0: cnt=1
                if e in masses: mass+=masses[e]*cnt
            res(f"Molar Mass of {f}", f"{mass:.4f} g/mol")
        elif c=='2':
            m2=float(input("Mass (g): ")); M=float(input("Molar mass (g/mol): "))
            n=m2/M; res("Moles n", f"{n:.4f} mol")
            res("Particles", f"{n*6.022e23:.4e}")
        elif c=='3':
            n=float(input("Moles: ")); V=float(input("Volume (L): "))
            res("C=n/V", f"{n/V:.4f} mol/L"); res("ppm (if in water)", f"{n/V*1000:.2f}")
        elif c=='4':
            C1=float(input("C₁ (mol/L): ")); V1=float(input("V₁ (L): "))
            C2=float(input("C₂ (mol/L): ")); V2=C1*V1/C2
            res("V₂ = C₁V₁/C₂", f"{V2:.4f} L")
        elif c=='5':
            ph=float(input("pH: ")); res("[H⁺]", f"{10**(-ph):.6e} mol/L")
            pOH=14-ph; res("pOH", f"{pOH:.2f}")
            res("[OH⁻]", f"{10**(-pOH):.6e} mol/L")
            if ph<7: inf("Nature", "ACIDIC")
            elif ph==7: inf("Nature", "NEUTRAL")
            else: inf("Nature", "BASIC")
        elif c=='6':
            P=float(input("Pressure (atm): ")); V=float(input("Volume (L): "))
            n=float(input("Moles: ")); T2=float(input("Temp (K): ")); R2=0.08206
            res("PV", f"{P*V:.4f}"); res("nRT", f"{n*R2*T2:.4f}")
            res("Match?", f"{'YES' if abs(P*V-n*R2*T2)<0.01 else 'NO'}")
        elif c=='7':
            a=input("Reactant A (formula): ").strip()
            b=input("Reactant B (formula): ").strip()
            mA=input("Mass of A (g): ").strip()
            print("  Enter balanced coefficients (e.g., 2H2 + O2 → 2H2O)")
            cA=int(input("Coeff of A: ")); cB=int(input("Coeff of B: "))
            inf("Ratio", f"{cA}:{cB}")
    except Exception as e: err(e)

# ================================================
# 10. FINANCE & BUSINESS
# ================================================
def finance():
    hdr("💰 FINANCE")
    print("  1. Simple Interest  2. Compound Interest  3. EMI")
    print("  4. Profit/Loss      5. Depreciation       6. VAT/Tax")
    print("  7. Currency Convert  8. Investment Returns")
    c=input("\n  Choose: ").strip()
    try:
        if c=='1':
            P=float(input("Principal (KSh): ")); R=float(input("Rate (%): "))
            T=float(input("Time (years): ")); SI=P*R*T/100
            res("Interest", f"KSh {SI:,.2f}"); res("Total", f"KSh {P+SI:,.2f}")
        elif c=='2':
            P=float(input("Principal: ")); r=float(input("Rate (%): "))/100
            n=int(input("Times compounded/year: ")); t2=float(input("Years: "))
            A=P*(1+r/n)**(n*t2)
            res("Amount", f"KSh {A:,.2f}"); res("Interest", f"KSh {A-P:,.2f}")
        elif c=='3':
            P=float(input("Loan (KSh): ")); r=float(input("Annual rate (%): "))/1200
            n=int(input("Months: "))
            EMI=P*r*(1+r)**n/((1+r)**n-1)
            res("Monthly EMI", f"KSh {EMI:,.2f}")
            res("Total Payment", f"KSh {EMI*n:,.2f}")
            res("Total Interest", f"KSh {EMI*n-P:,.2f}")
        elif c=='4':
            CP=float(input("Cost Price: ")); SP=float(input("Selling Price: "))
            if SP>CP: res("Profit", f"KSh {SP-CP:,.2f} ({(SP-CP)/CP*100:.2f}%)")
            else: res("Loss", f"KSh {CP-SP:,.2f} ({(CP-SP)/CP*100:.2f}%)")
        elif c=='5':
            V=float(input("Initial Value: ")); r=float(input("Depreciation rate (%): "))
            t2=float(input("Years: ")); val=V*(1-r/100)**t2
            res("Value after", f"KSh {val:,.2f}")
        elif c=='6':
            amt=float(input("Amount: ")); vat=float(input("VAT rate (%): "))
            res("VAT Amount", f"KSh {amt*vat/100:,.2f}")
            res("Total incl VAT", f"KSh {amt*(1+vat/100):,.2f}")
        elif c=='7':
            kes=float(input("Amount in KSh: ")); rate=float(input("Exchange rate (1 USD = ? KSh): "))
            res("In USD", f"${kes/rate:,.2f}"); res("In EUR", f"€{kes/(rate*1.08):,.2f}")
        elif c=='8':
            inv=float(input("Investment: ")); ret=float(input("Annual return (%): "))
            yrs=float(input("Years: ")); fv=inv*(1+ret/100)**yrs
            res("Future Value", f"KSh {fv:,.2f}"); res("ROI", f"{(fv-inv)/inv*100:.2f}%")
    except Exception as e: err(e)

# ================================================
# 11. AGRICULTURE MATH
# ================================================
def agriculture():
    hdr("🌾 AGRICULTURE")
    print("  1. Land Area    2. Seed Rate      3. Fertilizer")
    print("  4. Crop Yield   5. Irrigation     6. Animal Feed")
    print("  7. Profit/Loss  8. Soil pH/Lime")
    c=input("\n  Choose: ").strip()
    try:
        if c=='1':
            l=float(input("Length (m): ")); w=float(input("Width (m): "))
            area=l*w; res("Area (m²)", f"{area:,.2f}")
            res("Area (acres)", f"{area/4046.86:.4f}"); res("Area (ha)", f"{area/10000:.4f}")
        elif c=='2':
            area=float(input("Area (acres): ")); rate=float(input("Seed rate (kg/acre): "))
            res("Seed needed", f"{area*rate:,.2f} kg")
        elif c=='3':
            area=float(input("Area (acres): ")); rate=float(input("Fertilizer (kg/acre): "))
            total=area*rate; res("Total", f"{total:,.2f} kg")
            res("50kg Bags", f"{total/50:.0f}"); res("Cost at KSh 3500/bag", f"KSh {total/50*3500:,.2f}")
        elif c=='4':
            area=float(input("Area (acres): ")); yld=float(input("Yield (kg/acre): "))
            total=area*yld; res("Total yield", f"{total:,.2f} kg")
            res("Revenue at KSh 60/kg", f"KSh {total*60:,.2f}")
        elif c=='5':
            area=float(input("Area (acres): ")); cw=float(input("Crop water need (mm/day): "))
            days=float(input("Days: ")); vol=area*4046.86*(cw/1000)*days
            res("Water needed", f"{vol:,.2f} m³ ({vol*1000:,.2f} L)")
        elif c=='6':
            cows=int(input("Number of cows: ")); feed=float(input("Feed/cow/day (kg): "))
            days=int(input("Days: ")); res("Total feed", f"{cows*feed*days:,.2f} kg")
        elif c=='7':
            cost=float(input("Total cost (KSh): ")); rev=float(input("Revenue (KSh): "))
            profit=rev-cost; res("Profit", f"KSh {profit:,.2f}")
            res("Margin", f"{profit/rev*100:.2f}%" if rev>0 else "N/A")
        elif c=='8':
            ph=float(input("Soil pH: "))
            if ph<5.5: lime=2.0; inf("Recommendation", f"Apply {lime} tons lime/acre")
            elif ph<6.5: lime=1.0; inf("Recommendation", f"Apply {lime} ton lime/acre")
            else: inf("Recommendation", "pH is optimal. No lime needed.")
    except Exception as e: err(e)

# ================================================
# 12. COMPUTER SCIENCE
# ================================================
def computer_science():
    hdr("💻 COMPUTER SCIENCE")
    print("  1. Number Systems   2. Boolean Algebra")
    print("  3. IP Subnet        4. Big-O Reference")
    print("  5. Data Size        6. Color Converter")
    print("  7. ASCII/Unicode    8. Hashing (SHA/MD5)")
    c=input("\n  Choose: ").strip()
    try:
        if c=='1':
            n=input("Number: ").strip(); b=int(input("Base (2/10/16): "))
            if b==2: d=int(n,2); res("Decimal",d); res("Hex",hex(d)); res("Octal",oct(d))
            elif b==10: d=int(n); res("Binary",bin(d)); res("Hex",hex(d)); res("Octal",oct(d))
            elif b==16: d=int(n,16); res("Decimal",d); res("Binary",bin(d))
        elif c=='2':
            a=input("A (0/1): ").strip(); b=input("B (0/1): ").strip()
            a=int(a); b=int(b)
            res("AND", a&b); res("OR", a|b); res("XOR", a^b)
            res("NOT A", 1-a); res("NAND", 1-(a&b)); res("NOR", 1-(a|b))
        elif c=='3':
            ip=input("IP (e.g., 192.168.1.0): ").strip()
            cidr=int(input("CIDR (/24): ")); hosts=2**(32-cidr)-2
            res("Subnet Mask", f"/{cidr}"); res("Usable Hosts", hosts)
            res("Total IPs", 2**(32-cidr))
        elif c=='4':
            print(f"\n  {C.Y}Big-O Complexity:{C.W}")
            print("    O(1) - Array access, Hash lookup")
            print("    O(log n) - Binary search, Balanced BST")
            print("    O(n) - Linear search, Simple loop")
            print("    O(n log n) - Merge sort, Heap sort")
            print("    O(n²) - Bubble sort, Nested loops")
            print("    O(2ⁿ) - Recursive Fibonacci, Subsets")
            print("    O(n!) - Permutations, TSP")
        elif c=='5':
            size=float(input("Size: ")); unit=input("Unit (B/KB/MB/GB/TB): ").upper()
            factors={'B':1,'KB':1024,'MB':1024**2,'GB':1024**3,'TB':1024**4}
            bytes_val=size*factors.get(unit,1)
            res("Bytes",f"{bytes_val:,.0f}"); res("KB",f"{bytes_val/1024:,.2f}")
            res("MB",f"{bytes_val/1024**2:,.4f}"); res("GB",f"{bytes_val/1024**3:,.6f}")
        elif c=='6':
            r=int(input("Red (0-255): ")); g=int(input("Green (0-255): ")); b=int(input("Blue (0-255): "))
            hex_c=f"#{r:02X}{g:02X}{b:02X}"
            res("HEX", hex_c)
            res("RGB", f"rgb({r},{g},{b})")
            res("HSL (approx)", f"hsl({int((r+g+b)/3*360/255)},{50}%,{int((r+g+b)/3*100/255)}%)")
        elif c=='7':
            ch=input("Character: ").strip()
            if ch: res("ASCII", ord(ch[0])); res("Hex", hex(ord(ch[0])))
        elif c=='8':
            import hashlib
            txt=input("Text to hash: ").strip()
            res("MD5", hashlib.md5(txt.encode()).hexdigest())
            res("SHA256", hashlib.sha256(txt.encode()).hexdigest())
            res("SHA512", hashlib.sha512(txt.encode()).hexdigest())
    except Exception as e: err(e)

# ================================================
# 13. MEDICAL & HEALTH
# ================================================
def medical():
    hdr("🏥 MEDICAL MATH")
    print("  1. BMI Calculator    2. BMR (Calories)")
    print("  3. Dosage Calc       4. IV Flow Rate")
    print("  5. Pregnancy Due Date 6. Body Fat %")
    c=input("\n  Choose: ").strip()
    try:
        if c=='1':
            w=float(input("Weight (kg): ")); h=float(input("Height (m): "))
            bmi=w/h**2; res("BMI", f"{bmi:.1f}")
            if bmi<18.5: inf("Category","Underweight")
            elif bmi<25: inf("Category","Normal")
            elif bmi<30: inf("Category","Overweight")
            else: inf("Category","Obese")
        elif c=='2':
            w=float(input("Weight (kg): ")); h=float(input("Height (cm): "))
            age=int(input("Age: ")); gender=input("Gender (m/f): ").strip().lower()
            if gender=='m': bmr=10*w+6.25*h-5*age+5
            else: bmr=10*w+6.25*h-5*age-161
            res("BMR", f"{bmr:.0f} cal/day")
            res("Sedentary (x1.2)", f"{bmr*1.2:.0f}"); res("Active (x1.55)", f"{bmr*1.55:.0f}")
        elif c=='3':
            w=float(input("Weight (kg): ")); dose=float(input("Dose (mg/kg): "))
            res("Total dose", f"{w*dose:.2f} mg")
        elif c=='4':
            vol=float(input("Volume (mL): ")); hrs=float(input("Time (hours): "))
            rate=vol/hrs; res("Flow rate", f"{rate:.2f} mL/hr")
            res("Drops/min (20 drops/mL)", f"{rate*20/60:.1f}")
        elif c=='5':
            lmp=input("LMP date (DD/MM/YYYY): ").strip()
            from datetime import datetime, timedelta
            d=datetime.strptime(lmp,"%d/%m/%Y")
            edd=d+timedelta(days=280)
            res("Estimated Due Date", edd.strftime("%d/%m/%Y"))
        elif c=='6':
            w=float(input("Weight (kg): ")); h=float(input("Height (cm): "))
            waist=float(input("Waist (cm): ")); neck=float(input("Neck (cm): "))
            gender=input("Gender (m/f): ").strip().lower()
            if gender=='m': bf=86.010*m.log10(waist-neck)-70.041*m.log10(h)+36.76
            else: hip=float(input("Hip (cm): ")); bf=163.205*m.log10(waist+hip-neck)-97.684*m.log10(h)-78.387
            res("Body Fat %", f"{bf:.1f}%")
    except Exception as e: err(e)

# ================================================
# 14. ENGINEERING
# ================================================
def engineering():
    hdr("⚙️ ENGINEERING")
    print("  1. Stress/Strain   2. Beam Deflection")
    print("  3. Torque          4. Power/Energy")
    print("  5. Fluid Flow      6. Heat Transfer")
    c=input("\n  Choose: ").strip()
    try:
        if c=='1':
            F=float(input("Force (N): ")); A=float(input("Area (m²): "))
            stress=F/A; res("Stress σ=F/A", f"{stress:.2f} Pa")
            E=float(input("Young's Modulus (Pa): ")); strain=stress/E
            res("Strain ε=σ/E", f"{strain:.6e}")
        elif c=='2':
            F=float(input("Force (N): ")); L=float(input("Length (m): "))
            E=float(input("E (Pa): ")); I=float(input("I (m⁴): "))
            deflection=F*L**3/(3*E*I); res("δ (cantilever)", f"{deflection:.6f} m")
        elif c=='3':
            F=float(input("Force (N): ")); r=float(input("Radius (m): "))
            tau=F*r; res("Torque τ=Fr", f"{tau:.2f} Nm")
        elif c=='4':
            P=float(input("Power (W): ")); t2=float(input("Time (s): "))
            E=P*t2; res("Energy E=Pt", f"{E:.2f} J ({E/3.6e6:.4f} kWh)")
        elif c=='5':
            Q=float(input("Flow rate (m³/s): ")); A=float(input("Cross area (m²): "))
            v=Q/A; res("Velocity v=Q/A", f"{v:.4f} m/s")
        elif c=='6':
            k=float(input("Thermal conductivity (W/mK): ")); A=float(input("Area (m²): "))
            dT=float(input("ΔT (K): ")); d=float(input("Thickness (m): "))
            Q2=k*A*dT/d; res("Heat transfer Q", f"{Q2:.2f} W")
    except Exception as e: err(e)

# ================================================
# MAIN MENU
# ================================================
def main():
    while True:
        clear()
        print(f"{C.BD}{C.C}")
        print("╔" + "═"*53 + "╗")
        print("║  🧠 TECHGLOBAL ULTIMATE MATH SOLVER v3.0     ║")
        print("║  Built by Vinnias Mbuthia                     ║")
        print("║  Kenya Government Cybersecurity Division      ║")
        print("╠" + "═"*53 + "╣")
        print("║  PRIMARY & SECONDARY                          ║")
        print("║   1. 🔢 Arithmetic & Number Theory            ║")
        print("║   2. 📐 Algebra                               ║")
        print("║   3. 📐 Geometry (2D & 3D)                    ║")
        print("║   4. 📐 Trigonometry                          ║")
        print("║   5. 📊 Statistics & Probability              ║")
        print("╠" + "═"*53 + "╣")
        print("║  UNIVERSITY & ADVANCED                        ║")
        print("║   6. ∫  Calculus                              ║")
        print("║   7. 📐 Linear Algebra (Matrices)             ║")
        print("║   8. ⚡ Physics                                ║")
        print("║   9. 🧪 Chemistry                              ║")
        print("╠" + "═"*53 + "╣")
        print("║  PROFESSIONAL & APPLIED                       ║")
        print("║  10. 💰 Finance & Business                    ║")
        print("║  11. 🌾 Agriculture                           ║")
        print("║  12. 💻 Computer Science                      ║")
        print("║  13. 🏥 Medical & Health                      ║")
        print("║  14. ⚙️  Engineering                           ║")
        print("╠" + "═"*53 + "╣")
        print("║  15. 🚪 Exit                                  ║")
        print("╚" + "═"*53 + "╝")
        print(f"{C.W}")
        
        ch = input(f"  {C.BD}Choose (1-15):{C.W} ").strip()
        
        if ch == '1':
            print("\n  1. Basic Arithmetic\n  2. Number Theory")
            sub = input("  > ").strip()
            arithmetic() if sub == '1' else num_theory() if sub == '2' else None
        elif ch == '2': algebra()
        elif ch == '3': geometry()
        elif ch == '4': trigonometry()
        elif ch == '5': statistics()
        elif ch == '6': calculus()
        elif ch == '7': linear_algebra()
        elif ch == '8': physics()
        elif ch == '9': chemistry()
        elif ch == '10': finance()
        elif ch == '11': agriculture()
        elif ch == '12': computer_science()
        elif ch == '13': medical()
        elif ch == '14': engineering()
        elif ch == '15':
            print(f"\n  {C.G}👋 Thank you for using TechGlobal Math Solver!{C.W}")
            print(f"  {C.C}Portfolio: https://vinnius-portfolio-4bcd.vercel.app/{C.W}")
            print(f"  {C.Y}Built with ❤️ in Kenya 🇰🇪{C.W}")
            break
        else:
            print(f"  {C.R}Invalid choice!{C.W}")
        
        if ch != '15':
            input(f"\n  {C.Y}Press Enter to continue...{C.W}")

if __name__ == "__main__":
    main()

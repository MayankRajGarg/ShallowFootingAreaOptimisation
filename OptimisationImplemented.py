import math
from scipy.optimize import minimize

# ---------------- HELPER FUNCTION ----------------

def compute_value(m):
    root_term = math.sqrt(1 - (12*m*m))
    numerator = (1/6) * (2 - root_term) * (1 + 2*m + root_term)
    value = 0.5 - (numerator / (1 + 4*m))
    return value

def compute_value2(m):
    cube_term = math.pow((m-0.25),3)
    value = 0.25 + ((16/3)*cube_term)
    return value

# ---------------- ZONE CHECK ----------------

def zone(p,mx,my,l,b):

    ex=my/p
    ey=mx/p
    m=abs(ex)/l
    n=abs(ey)/b

    if (m>0.25 and n>0.25):
        return 1

    elif (6*m+6*n)<=1:
        return 2

    elif (n<=0.25 and m>= compute_value(n)):
        return 4

    elif (m<=0.25 and n>= compute_value(m)):
        return 3

    elif (n<=compute_value2(m) and m<=compute_value2(n)):
        return 5

    return 6

# ---------------- ZONEWISE FORMULAS & CALCULATIONS----------------

def zone1(p,ex,ey,l,b,total_area):

    x1 =(2*l)-(4*ex)
    y1 =(2*b)-(4*ey)

    area_of_contact = 0.5*x1*y1
    area_of_uplift = total_area - area_of_contact
    uplift = (area_of_uplift/total_area)*100

    qa = 6*p/(x1*y1)
    qb=qc=qd=0

    return qa,qb,qc,qd,uplift

def zone2(p,m,n,l,b):

    qa = p*(1+6*m+6*n)/(l*b)
    qb = p*(1+6*m-6*n)/(l*b)
    qc = p*(1-6*m+6*n)/(l*b)
    qd = p*(1-6*m-6*n)/(l*b)

    uplift=0
    return qa,qb,qc,qd,uplift

def zone3(p,ex,ey,l,b,total_area):

    inside = (b*b)/(ey*ey) - 12
    s1 = (b/12) *(math.sqrt(abs(inside)) + (b/ey))

    tana = 1.5*((l-2*ex)/(s1+ey))
    x1 = (s1 + 0.5*b)*tana
    x2 = (s1 - 0.5*b)*tana

    area_of_contact = total_area - ((b*(l-x1))+(0.5*b*(x1-x2)))
    area_of_uplift = total_area - area_of_contact
    uplift = (area_of_uplift/total_area)*100

    qa = (12 * p/(b * tana)) * ((b + 2*s1) / (b**2 + 12*(s1**2)))
    qb = ((s1 - 0.5*b) / (s1 + 0.5*b)) * qa
    qc=qd=0

    return qa,qb,qc,qd,uplift

def zone4(p,ex,ey,l,b,total_area):

    inside = (l*l)/(ex*ex) - 12
    t1 = (l/12) *(math.sqrt(abs(inside)) + (l/ex))

    tanb = 1.5*((b-2*ey)/(t1+ex))
    y1 = (t1 + 0.5*l)*tanb
    y2 = (t1 - 0.5*l)*tanb

    area_of_contact = ((y2*l)+(0.5*l*(y1-y2)))
    area_of_uplift = total_area - area_of_contact
    uplift = (area_of_uplift/total_area)*100

    qa = (12 * p/(l * tanb)) * ((l + 2*t1) / (l**2 + 12*(t1**2)))
    qb = ((t1 - 0.5*l) / (t1 + 0.5*l)) * qa
    qc=qd=0

    return qa,qb,qc,qd,uplift

def zone5(p,ex,ey,l,b,total_area,m,n):

    k=m+n

    inside = ((b*b)/(ey*ey)) - 12
    s1 = (b/12) *(math.sqrt(inside) + (b/ey))

    inside = ((l*l)/(ex*ex)) - 12
    t1 = (l/12) *(math.sqrt(inside) + (l/ex))

    x1 = (s1 - 0.5*b)*((t1 + 0.5*l)/(s1 + 0.5*b))
    y1 = (t1 - 0.5*l)*((s1 + 0.5*b)/(t1 + 0.5*l))

    area_of_contact = 0.5*(b-y1)*(l-x1)
    area_of_uplift = total_area - area_of_contact
    uplift = (area_of_uplift/total_area)*100

    qa = (p/(l*b))*k*(12 - (3.9*(6*k-1)*(1-2*k)*(2.3-2*k)))
    qb = ((s1 - 0.5*b) / (s1 + 0.5*b)) * qa
    qc = ((t1 - 0.5*l) / (t1 + 0.5*l)) * qa
    qd=0

    return qa,qb,qc,qd,uplift

# ---------------- MAIN COMPUTAION ----------------
def compute_qmax(p,mx,my,l,b):

    ex=my/p
    ey=mx/p
    m=abs(ex)/l
    n=abs(ey)/b
    total_area=l*b

    zone_id = zone(p,mx,my,l,b)

    if zone_id ==1:
        qa,qb,qc,qd,uplift = zone1(p,ex,ey,l,b,total_area)

    elif zone_id ==2:
        qa,qb,qc,qd,uplift = zone2(p,m,n,l,b)

    elif zone_id ==3:
        qa,qb,qc,qd,uplift = zone3(p,ex,ey,l,b,total_area)

    elif zone_id ==4:
        qa,qb,qc,qd,uplift = zone4(p,ex,ey,l,b,total_area)

    elif zone_id ==5:
        qa,qb,qc,qd,uplift = zone5(p,ex,ey,l,b,total_area,m,n)

    else:
        return None

    qmax = max(qa,qb,qc,qd)

    #print("\nZONE =", zone_id)
    #print("qa =", qa)
    #print("qb =", qb)
    #print("qc =", qc)
    #print("qd =", qd)
    #print("qmax =", qmax)
    #print("uplift (%) =", uplift)

    return qmax

# ---------------- OPTIMIZATION PROGRAMS & FUNCTIONS ----------------
def objective(x):
    l,b = x
    return l*b

def constraint_qmax(x,p,mx,my,qall):
    l,b = x

    if l<=0 or b<=0:
        return -1

    qmax = compute_qmax(p,mx,my,l,b)

    if qmax is None:
        return -1e6

    eps = 1e-6
    return (qall*(1-eps)) - qmax

def constraint_l_greater_b(x):
    l,b = x
    return l-b

def constraint_ratio(x):
    l,b = x
    if b<=0:
        return -1
    return 10 - (l/b)


# ---------------- MAIN PROGRAM ----------------
def main():

    p = float(input("Enter p: "))
    mx = float(input("Enter mx: "))
    my = float(input("Enter my: "))
    l = float(input("Enter l: "))
    b = float(input("Enter b: "))
    qall = float(input("Enter qall: "))

    # Initial guess
    x0 = [l,b]

    cons = [
        {'type':'ineq','fun':constraint_qmax,'args':(p,mx,my,qall)},
        {'type':'ineq','fun':constraint_l_greater_b},
        {'type':'ineq','fun':constraint_ratio}
    ]

    bounds = [(0.01,None),(0.01,None)]

    result = minimize(objective,
                      x0,
                      method='SLSQP',
                      bounds=bounds,
                      constraints=cons)

    if result.success:

        l_opt,b_opt = result.x

        qmax = compute_qmax(p,mx,my,l_opt,b_opt)

        print("\nOPTIMAL DESIGN FOUND")
        print("l =",l_opt)
        print("b =",b_opt)
        print("Minimum Area =",l_opt*b_opt)
        print("qmax =",qmax)

    else:
        print("Optimization Failed")
        print(result.message)


if __name__ == "__main__":
    main()

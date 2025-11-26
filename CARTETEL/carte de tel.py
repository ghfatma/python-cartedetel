from pickle import *
carte=dict(
    ns=str,
    m=int,
    d=str,
    op=str,
    )

def saisir():
    n=int(input("n="))
    while not (2<=n<=50):
        n=int(input("n="))
    return(n)



def remplirf1(n,f1):
    
    for i in range(n):
        c=dict()
        c["ns"]=input("Num de serie=")
        """while(len(c["ns"])!=12) or (c["ns"].isnumeric==False):
            c["ns"]=input("Num de serie=")"""
        c["m"]=int(input("Montant="))
        while(c["m"]<1000):
            c["m"]=int(input("Montant="))
        c["d"]=input("date dexpiraion:")
        c["op"]=input("Operateur: ")
        while (c["op"]!="tuntel")and (c["op"]!="orange")and(c["op"]!="ooredoo"):
            c["op"]=input("Operateur: ")
        dump(c,f1)
    f1.close()


def calcul(n,f1):
    f1=open("carte.dat","rb")
    nb=0
    for i in range(n):
        c=load(f1)
        an=c["d"][6:10]
        if(an=="2022")and(c["m"]==1000):
            nb=nb+1
    f1.close()
    return(nb)



def creerf2(n,f1,f2):
    f1=open("carte.dat","rb")
    
    for i in range (n):
        c=load(f1)
        if(c["op"]=="orange"):
            dump(c,f2)
    f1.close()
    f2.close()


def afficherf2(f2):
    f2=open("orange.dat","rb")
    fin=False
    while not(fin):
        try:
            c=load(f2)
            print(c["ns"]," ",c["m"]," ",c["d"]," ",c["op"])
        except:
            fin=True
    f2.close()
f1=open("carte.dat","wb")
n=saisir()
remplirf1(n,f1)        
print("nombre de cate nde montant 1000 expireront 2022",calcul(n,f1))
f2=open("orange.dat","wb")
creerf2(n,f1,f2)        
afficherf2(f2)        
        
        
        
        
        
    
    
    
    
    
    
    
    
    
    
    
            
            
            
            
        
            
            

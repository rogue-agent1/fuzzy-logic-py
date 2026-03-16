class FuzzySet:
    def __init__(self,name,fn): self.name=name; self.fn=fn
    def membership(self,x): return max(0,min(1,self.fn(x)))
def triangular(a,b,c):
    return lambda x: max(0,min((x-a)/(b-a) if b>a else 0,(c-x)/(c-b) if c>b else 0))
def trapezoidal(a,b,c,d):
    return lambda x: max(0,min((x-a)/(b-a) if b>a else 1,1,(d-x)/(d-c) if d>c else 1))
class FuzzyRule:
    def __init__(self,antecedent,consequent): self.ant=antecedent; self.con=consequent
class FuzzySystem:
    def __init__(self): self.rules=[]
    def add_rule(self,rule): self.rules.append(rule)
    def infer(self,inputs):
        outputs=[]
        for rule in self.rules:
            strength=min(fs.membership(inputs[i]) for i,(fs) in enumerate(rule.ant))
            outputs.append((strength,rule.con))
        if not outputs: return 0
        num=sum(s*c for s,c in outputs); den=sum(s for s,_ in outputs)
        return num/den if den>0 else 0
if __name__=="__main__":
    cold=FuzzySet("cold",trapezoidal(-10,-10,10,20))
    warm=FuzzySet("warm",triangular(15,25,35))
    hot=FuzzySet("hot",trapezoidal(30,40,50,50))
    assert cold.membership(5)>0.5
    assert warm.membership(25)==1.0
    assert hot.membership(45)>0.5
    sys=FuzzySystem()
    sys.add_rule(FuzzyRule([cold],20))  # cold -> low speed
    sys.add_rule(FuzzyRule([warm],50))  # warm -> medium
    sys.add_rule(FuzzyRule([hot],90))   # hot -> high
    result=sys.infer([25])
    assert 40<result<60
    print(f"Fuzzy: temp=25 -> fan speed={result:.1f}")
    print("All tests passed!")

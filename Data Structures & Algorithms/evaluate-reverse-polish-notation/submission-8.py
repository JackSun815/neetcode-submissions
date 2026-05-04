class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res = []
        for tok in tokens:
            print(tok)
            print(f"Resulting list:{res}")
            if tok == "+":
                num2 = res.pop()
                num1 = res.pop()
                sumN = num2 + num1 
                res.append(sumN)
            elif tok == "-":
                num2 = res.pop()
                num1 = res.pop()
                minusN = num1 - num2 
                res.append(minusN)
            elif tok == "*":
                num2 = res.pop()
                num1 = res.pop()
                productN = num2 * num1 
                res.append(productN)  
            elif tok == "/": 
                num2 = res.pop()
                num1 = res.pop()
                divN = int(num1 / num2) 
                res.append(divN)
            else:
                res.append(int(tok))
        return res[0]                  

        
        
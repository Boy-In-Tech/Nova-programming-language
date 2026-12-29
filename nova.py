"""A tiny teaching implementation of Nova: let, say, addition and literals."""
import re, json, sys
PAT = re.compile(r'"(?:[^"\\]|\\.)*"|\d+|[A-Za-z_]\w*|[=+]')
def tokenize(line):
    tokens=PAT.findall(line)
    if ''.join(tokens) != re.sub(r'\s+', '', line): # allow spaces inside string literals
        pos=0
        for m in PAT.finditer(line):
            if line[pos:m.start()].strip(): raise SyntaxError('Unexpected character')
            pos=m.end()
        if line[pos:].strip(): raise SyntaxError('Unexpected character')
    return tokens
def parse(tokens):
    if not tokens: return None
    if tokens[0]=='let' and len(tokens)>=4 and re.fullmatch(r'[A-Za-z_]\w*',tokens[1]) and tokens[2]=='=':
        return ('let',tokens[1],tokens[3:])
    if tokens[0]=='say' and len(tokens)>=2: return ('say',tokens[1:])
    raise SyntaxError('Expected let NAME = expression or say expression')
def evaluate(expr,env):
    if len(expr)==1:
        t=expr[0]
        return json.loads(t) if t.startswith('"') else int(t) if t.isdigit() else env[t]
    if len(expr)==3 and expr[1]=='+':
        return evaluate(expr[:1],env)+evaluate(expr[2:],env)
    raise SyntaxError('Unsupported expression')
def run(lines):
    env={}
    for line in lines:
        node=parse(tokenize(line))
        if node is None: continue
        if node[0]=='let': env[node[1]]=evaluate(node[2],env)
        else: print(evaluate(node[1],env))
if __name__=='__main__':
    run(open(sys.argv[1]).read().splitlines())

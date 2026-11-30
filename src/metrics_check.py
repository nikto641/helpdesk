from pathlib import Path
import ast, io, tokenize, keyword, math, json
from collections import Counter
OUT=Path(__file__).parent

def count(name):
 s=(OUT/name).read_text(encoding='utf-8-sig'); tree=ast.parse(s)
 funcs={n.name for n in ast.walk(tree) if isinstance(n,ast.FunctionDef)}|{'input','int','print'}
 op=Counter(); arg=Counter()
 for t in tokenize.generate_tokens(io.StringIO(s).readline):
  if t.type==tokenize.OP or (t.type==tokenize.NAME and (keyword.iskeyword(t.string) or t.string in funcs)):op[t.string]+=1
  elif t.type in (tokenize.NAME,tokenize.NUMBER,tokenize.STRING):arg[t.string]+=1
 n1,n2,N1,N2=len(op),len(arg),sum(op.values()),sum(arg.values())
 n=n1+n2;N=N1+N2;V=N*math.log2(n);D=n1*N2/(2*n2);E=D*V
 return dict(op=dict(sorted(op.items())),arg=dict(sorted(arg.items())),n1=n1,n2=n2,N1=N1,N2=N2,n=n,N=N,Nhat=n1*math.log2(n1)+n2*math.log2(n2),V=V,D=D,E=E,T=E/18)


for name in ['helpdesk_linear.py','helpdesk_modular.py']:
    print(name)
    print(json.dumps(count(name),ensure_ascii=False,indent=2))

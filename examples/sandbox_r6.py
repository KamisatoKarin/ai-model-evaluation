import json, unittest, io
from pathlib import Path
# Synthetic bug-fix fixtures; predetermined patches, not independent LLM calls.
cases=[('discount','def calc(x):\n return x*0.9','def calc(x):\n return round(x*0.9,2)',[(19.99,17.99)],'Round currency to cents.'),('empty','def calc(x):\n return sum(x)/len(x)','def calc(x):\n return sum(x)/len(x) if x else 0',[([],0),([2,4],3)],'Empty input returns zero.'),('boundary','def calc(x):\n return x>18','def calc(x):\n return x>=18',[(18,True),(17,False)],'Age 18 is eligible.'),('unicode','def calc(x):\n return len(x.encode())','def calc(x):\n return len(x)',[('Việt',4)],'Count Unicode characters.'),('negative','def calc(x):\n return x//10','def calc(x):\n return int(x/10)',[(-19,-1),(19,1)],'Truncate toward zero.'),('dynamic','def calc(x):\n return globals()[x](2)\ndef a(x): return x+1\ndef b(x): return x-1','def calc(x):\n return globals()[x](2)\ndef a(x): return x+2\ndef b(x): return x-1',[('a',4),('b',1)],'Dynamic handler a adds two; preserve b.')]
noise='\n'.join(f'def unrelated_{i}(x): return x + {i}' for i in range(200))
def run(src,tests):
 ns={};exec(src,ns); suite=unittest.TestSuite()
 for x,y in tests:
  suite.addTest(unittest.FunctionTestCase(lambda x=x,y=y: unittest.TestCase().assertEqual(ns['calc'](x),y)))
 r=unittest.TextTestRunner(stream=io.StringIO()).run(suite);return r.testsRun-len(r.failures)-len(r.errors),r.testsRun
rows=[]
for name,bug,patch,tests,req in cases:
 full=noise+'\n'+bug+'\n'+req; opt=full if name=='dynamic' else bug+'\n'+req
 before=run(bug,tests); after=run(patch,tests)
 rows.append(dict(case=name,full_bytes=len(full.encode()),optimized_bytes=len(opt.encode()),before=before,after=after,requirement_retained=req in opt,fallback=name=='dynamic'))
# Negative control: omit the natural-language requirement. Exact preservation must fail.
negative=[dict(case=n,requirement_retained=req in bug) for n,bug,p,t,req in cases]
a=sum(r['full_bytes'] for r in rows);b=sum(r['optimized_bytes'] for r in rows)
out=dict(cases=rows,negative_control=negative,full_bytes=a,optimized_bytes=b,reduction_pct=100*(1-b/a),tests_before=sum(r['before'][0] for r in rows),tests_after=sum(r['after'][0] for r in rows),tests_total=sum(r['after'][1] for r in rows),limitations='Oracle selection and predetermined patches; no LLM A/B or real tool execution. Bytes not tokens.')
Path(__file__).with_name('sandbox_r6_results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))

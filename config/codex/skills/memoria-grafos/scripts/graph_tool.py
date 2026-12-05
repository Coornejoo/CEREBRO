import argparse,json,os,subprocess,sys
from pathlib import Path
BASE=Path('C:/Users/guada/Documents/Codex/memoria-grafos')
NODE='C:/Users/guada/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node.exe'
SERVER=BASE/'servidor/node_modules/@modelcontextprotocol/server-memory/dist/index.js'
def call(tool,args):
 env=os.environ.copy();env['MEMORY_FILE_PATH']=str(BASE/'conocimiento.jsonl')
 p=subprocess.Popen([NODE,str(SERVER)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf-8',env=env)
 def send(data):p.stdin.write(json.dumps(data,ensure_ascii=False)+'\n');p.stdin.flush()
 def receive(identifier):
  while True:
   line=p.stdout.readline()
   if not line:raise RuntimeError('Servidor cerrado: '+p.stderr.read())
   msg=json.loads(line)
   if msg.get('id')==identifier:
    if 'error' in msg:raise RuntimeError(json.dumps(msg['error']))
    return msg['result']
 try:
  send({'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2024-11-05','capabilities':{},'clientInfo':{'name':'memoria-grafos-local','version':'1.0'}}})
  receive(1)
  send({'jsonrpc':'2.0','method':'notifications/initialized'})
  send({'jsonrpc':'2.0','id':2,'method':'tools/call','params':{'name':tool,'arguments':args}})
  result=receive(2)
  if result.get('isError'):raise RuntimeError(json.dumps(result,ensure_ascii=False))
  return result
 finally:
  p.terminate()
  try:p.wait(timeout=5)
  except subprocess.TimeoutExpired:p.kill();p.wait()
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('tool');g=parser.add_mutually_exclusive_group();g.add_argument('--args-json',default=None);g.add_argument('--args-file',type=Path);a=parser.parse_args()
 args=json.loads(a.args_file.read_text(encoding='utf-8-sig') if a.args_file else a.args_json or '{}')
 sys.stdout.reconfigure(encoding='utf-8')
 print(json.dumps(call(a.tool,args),ensure_ascii=False,indent=2))

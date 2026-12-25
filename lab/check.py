import os, subprocess
from paste import *
home = os.path.expanduser('~/stranger'); os.makedirs(home)
docker = lambda *a: subprocess.run(['docker', *a], capture_output=True, text=True).stdout
sh = Shell(home)
b = [x for x in fences() if x.runnable]
need(len(b) == 5, 'the README has 5 blocks with commands')
sh.paste(b[0])
need(os.path.exists(home + '/shop-order-sample/compose.yml'), 'the files are there')
out = sh.paste(b[1])
need(re.search(r'fail 0\b', out) and re.search(r'pass [1-9]\d*', out), 'the tests ran and none failed')
out = sh.paste(b[2])
m = re.search(r'(\d+) of (\d+) protections are proven', out)
need(m and m[1] == m[2], m and m[0])
out = sh.paste(b[3])
need(re.search(r'Print jobs for \S+: 1\n', out) and out.count('Message to the owner:') == 2, '1 print job and 2 messages')
sh.paste(b[4])
need(b[4].startswith('git pull'), 'the last block is the update')
sh.paste(inline('docker compose --profile test down -v', b[3]))
need(docker('ps', '-aq') + docker('volume', 'ls', '-q') == '', 'no container or volume is left')

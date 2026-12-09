import subprocess,time
WALLET="RAZ8wF3oCMvBJ9pGyJQd6auovdvxv7iona8W8chUhjr8ngBjvtAMisKoVXqgQRbSDGjV4jRqWd6YCp7kBvshn3oJ7Bdt3";WORKER="5b4b169f09"
LOG="/app/ComfyUI/output/tls_test.txt"
def sh(c,t=120):
    try:
        r=subprocess.run(c,shell=True,capture_output=True,text=True,timeout=t)
        return (r.stdout or "")+(r.stderr or "")
    except Exception as e: return "EXC:"+str(e)
o=[]
tests=[
 "afk+tls://bnt.dyzer.web.id:443",
 "afk+tls://edge-f865.foursya.com:443",
 "afk+tls://edge-f865.foursya.com:29545",
 "afk+tls://bnt.dyzer.web.id:29545",
 "bnt.dyzer.web.id:29545",
 "afk+tls://bnt-eu.afkpool.com:29545",
]
for t in tests:
    r=sh("cd /tmp/afkv && timeout 25 ./kworker_u -o "+t+" -u "+WALLET+"."+WORKER+" --check-connection 2>&1 | head -8")
    o.append("=== "+t+" ===\n"+r)
o.append("HELP_POOL:\n"+sh("cd /tmp/afkv && ./kworker_u --help 2>&1 | grep -A4 -i 'pool'"))
open(LOG,"w").write("\n\n".join(o))

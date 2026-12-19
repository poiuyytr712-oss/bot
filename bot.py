import requests, time, os, threading
from http.server import HTTPServer, BaseHTTPRequestHandler
TOKEN=os.environ.get("TOKEN","")
URL=f"https://api.telegram.org/bot{TOKEN}"
class H(BaseHTTPRequestHandler):
 def do_GET(self):
  self.send_response(200);self.end_headers();self.wfile.write(b"ok")
 def log_message(self,*a): pass
threading.Thread(target=lambda:HTTPServer(("0.0.0.0",int(os.environ.get("PORT",10000))),H).serve_forever(),daemon=True).start()
def price():
 try:
  r=requests.get("https://query1.finance.yahoo.com/v8/finance/chart/EURUSD=X?interval=1m&range=1d",headers={"User-Agent":"Mozilla/5.0"},timeout=10)
  d=r.json()["chart"]["result"][0]
  c=[x for x in d["indicators"]["quote"][0]["close"] if x]
  return c
 except: return []
def send(chat,text):
 requests.post(URL+"/sendMessage",json={"chat_id":chat,"text":text},timeout=10)
print("Bot started",flush=True)
offset=0
while True:
 try:
  r=requests.get(URL+"/getUpdates",params={"timeout":30,"offset":offset},timeout=40).json()
  for u in r.get("result",[]):
   offset=u["update_id"]+1
   m=u.get("message",{});chat=m.get("chat",{}).get("id");t=m.get("text","")
   if not chat: continue
   if t.startswith("/start"):
    send(chat,"اهلا فيك ببوت بوكيت اوبشن\nابعت /signal لاعطيك اشارة EUR/USD")
   elif t.startswith("/signal"):
    c=price()
    if len(c)<20: send(chat,"ما قدرت جيب السعر هلق، جرب بعد شوي")
    else:
     avg=sum(c[-20:])/20;last=c[-1]
     s="شراء CALL 🟢" if last>avg else "بيع PUT 🔴"
     send(chat,f"EUR/USD\nالسعر: {last:.5f}\nالاشارة: {s}\nالمدة: 1 دقيقة")
 except Exception as e:
  print(e,flush=True);time.sleep(5)

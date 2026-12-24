import json, os
from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import date
CONTESTS=[
{"name":"璀璨中国AI音乐","check_date":"2026-12-24","status":"已投等结果"},
{"name":"江苏消防AIGC","check_date":"2027-01-21","status":"已投等结果"},
{"name":"Chroma Awards","check_date":"2027-02-11","status":"已投等结果"},
{"name":"遂川狗牯脑茶","check_date":"2026-12-31","status":"已投等结果"},
{"name":"海南LOGO","check_date":"2026-12-31","status":"已投等结果"},
{"name":"雄安标语","check_date":"2027-01-10","status":"已投等结果"},
{"name":"万宁征文","check_date":"2027-01-31","status":"已投等结果"},
{"name":"扶绥口号","check_date":"2026-12-31","status":"已投等结果"},
{"name":"德阳配送员IP","check_date":"2026-12-31","status":"已投等结果"},
{"name":"石鼓镇口号","check_date":"2026-12-26","status":"已投等结果"},
{"name":"株洲旅发","check_date":"2026-12-28","status":"已投等结果"},
{"name":"宜春海报","check_date":"2027-01-03","status":"已投等结果"},
{"name":"雄安LOGO","check_date":"2027-01-10","status":"已投等结果"},
{"name":"技能视觉识别","check_date":"2027-01-18","status":"已投等结果"},
{"name":"都昌口号","check_date":"2026-12-28","status":"已投等结果"},
{"name":"陕西星辰杯","check_date":"2027-01-07","status":"已投等结果"}]
class H(BaseHTTPRequestHandler):
 def do_GET(self):
  body=json.dumps({"service":"contest-reminder","today":str(date.today()),"count":len(CONTESTS),"contests":sorted(CONTESTS,key=lambda x:x["check_date"])},ensure_ascii=False).encode()
  self.send_response(200);self.send_header("Content-Type","application/json; charset=utf-8");self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)
 def log_message(self,*a): pass
HTTPServer(("0.0.0.0",int(os.environ.get("PORT",10000))),H).serve_forever()

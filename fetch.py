# Yahoo Finance에서 S&P500(^GSPC) 전체 일별 시세를 받아 gspc.json으로 저장한다.
# daily_update.py의 fetch_prices()와 같은 주소·형식이라 --prices에 그대로 넣을 수 있다.
import json, time, urllib.request

url = ('https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?period1=-631152000&period2='
       + str(int(time.time()) + 86400) + '&interval=1d')
last = None
for attempt in range(5):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        j = json.load(urllib.request.urlopen(req, timeout=60))
        res = j['chart']['result'][0]
        if len(res['timestamp']) < 10000:
            raise ValueError('too few rows: %d' % len(res['timestamp']))
        break
    except Exception as e:
        last = e
        time.sleep(30)
else:
    raise SystemExit('fetch failed: %r' % last)

with open('gspc.json', 'w', encoding='utf-8') as f:
    json.dump(j, f, separators=(',', ':'))
print('rows', len(res['timestamp']))

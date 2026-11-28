"""从 B 站 wiki「跃迁/3.0」「跃迁/4.0」wikitext 生成 gacha/banners.json

数据来源：https://wiki.biligame.com/sr/跃迁 （CC BY-SA 3.0，B 站 Wiki 社区维护）
每条模板字段：期数 / 版本 / 卡池编号 / 卡池类型 / 名称 / 编号 / 开始时间 / 结束时间 / 5星角色（或5星光锥）
  编号 1=上半 2=下半 3=额外
  卡池类型 1=UP 2=复刻 3=铭心之萃（自选其一，App 侧不判歪）
"""
import re, json, datetime

TEMPLATE = re.compile(r'\{\{跃迁/(角色活动跃迁|光锥活动跃迁)\s*(.*?)\}\}', re.S)


def parse_params(body):
    out = {}
    for line in body.split("\n"):
        line = line.strip()
        if line.startswith("<!--"):
            continue
        m = re.match(r'^\|([^=]+)=(.*)$', line)
        if m:
            k = m.group(1).strip()
            v = re.sub(r'<!--.*?-->', '', m.group(2)).strip()
            out[k] = v
    return out


def to_iso(s):
    m = re.match(r'^(\d{4})/(\d{2})/(\d{2})\s+(\d{2}):(\d{2})$', s.strip())
    if not m:
        return None
    y, mo, d, h, mi = map(int, m.groups())
    return datetime.datetime(y, mo, d, h, mi).strftime('%Y-%m-%dT%H:%M:00+08:00')


def split_names(s):
    if not s:
        return []
    parts = [p.strip() for p in re.split(r'[、,，]', s)]
    return [p for p in parts if p]


def build(version):
    entries = []
    for path in ['/tmp/v30.txt', '/tmp/v40.txt']:
        text = open(path, encoding='utf-8').read()
        for m in TEMPLATE.finditer(text):
            kind, body = m.group(1), m.group(2)
            p = parse_params(body)
            if p.get('版本') != version:
                continue
            camp = 'char' if kind == '角色活动跃迁' else 'lc'
            up = split_names(p.get('5星角色' if camp == 'char' else '5星光锥'))
            start, end = to_iso(p.get('开始时间', '')), to_iso(p.get('结束时间', ''))
            if not start or not end or not up:
                continue
            mode = {'1': 'up', '2': 'rerun', '3': 'pickone'}.get(p.get('卡池类型', '1'), 'up')
            entries.append({
                'id': f"{version}-{camp}-{p.get('编号','?')}-{p.get('卡池编号','1')}",
                'type': camp,
                'version': version,
                'phase': int(p.get('编号', 1)) if p.get('编号', '1').isdigit() else 1,
                'title': p.get('名称', ''),
                'mode': mode,
                'start': start,
                'end': end,
                'up': up,
            })
    return entries


def main():
    versions = sorted({v for path in ['/tmp/v30.txt', '/tmp/v40.txt']
                       for v in re.findall(r'\|版本=([0-9.]+)', open(path, encoding='utf-8').read())},
                      key=lambda s: tuple(int(x) for x in s.split('.')))
    all_banners = []
    for v in versions:
        all_banners += build(v)

    # 版本起始时间 = 该版本最早一条的开池时间
    vstart = {}
    for b in all_banners:
        vstart[b['version']] = min(vstart.get(b['version'], b['start']), b['start'])

    seven = ["姬子", "瓦尔特", "布洛妮娅", "杰帕德", "克拉拉", "彦卿", "白露"]
    standard_sets = [
        {"start": "2023-04-26T00:00:00+08:00", "chars": seven},
        {"start": vstart.get('3.2'), "chars": seven + ["希儿", "刃", "符玄"]},
        {"start": vstart.get('4.2'), "chars": seven + ["希儿", "刃", "符玄", "云璃", "银枝", "银狼"]},
    ]
    standard_sets = [s for s in standard_sets if s["start"]]

    data = {
        "schema": 2,
        "updated": datetime.date.today().isoformat(),
        "source": "wiki.biligame.com/sr 跃迁/3.0、跃迁/4.0 (CC BY-SA)",
        "banners": all_banners,
        "standard_sets": standard_sets,
        "standard_lcs": [],
    }
    with open('/home/user/Doubao/chats/38448649853540354/starrail-data/gacha/banners.json',
              'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("versions:", len(versions), versions)
    print("banners:", len(all_banners), "char:", sum(1 for b in all_banners if b['type'] == 'char'),
          "lc:", sum(1 for b in all_banners if b['type'] == 'lc'))
    print("modes:", {m: sum(1 for b in all_banners if b['mode'] == m) for m in ('up', 'rerun', 'pickone')})


if __name__ == '__main__':
    main()

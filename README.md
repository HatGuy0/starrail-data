# starrail-data

《崩坏：星穹铁道》卡池 UP 名单数据源，供 StarRailCheckin 抽卡统计页做「歪 / 未歪」判定。

- 数据文件：`gacha/banners.json`
- raw 地址：`https://raw.githubusercontent.com/HatGuy0/starrail-data/main/gacha/banners.json`
- 生成脚本：`tools/gen_banners.py`（从 B 站 Wiki 的跃迁页解析，见下）

## 数据来源

- 主数据：B 站 Wiki「跃迁/3.0」「跃迁/4.0」（`wiki.biligame.com/sr`，CC BY-SA），含每个池的**精确开闭时间**、卡池类型、UP 名单
- 常驻池演进：3.2 起加入 希儿 / 刃 / 符玄，4.2 起加入 云璃 / 银枝 / 银狼
- 覆盖：3.0 → 4.7，共 128 条（角色 64 / 光锥 64）；3.0 之前不覆盖，App 侧回退白名单

## 结构（schema 2）

| 字段 | 说明 |
|---|---|
| `banners[].type` | `char` 角色活动跃迁 / `lc` 光锥活动跃迁 |
| `banners[].phase` | 1 上半 / 2 下半 / 3 额外 |
| `banners[].mode` | `up` 首发 / `rerun` 复刻 / `pickone` 铭心之萃（自选其一，App 不判歪） |
| `banners[].start` / `end` | ISO 时间，UTC+08:00 |
| `banners[].up` | 当期五星 UP 名单（中文名） |
| `standard_sets[]` | 常驻池五星角色，按 `start` 时间分段生效 |
| `standard_lcs` | 光锥池按「非 UP 即歪」，此字段留空 |

## 更新方式

版本更新后重跑 `python3 tools/gen_banners.py`（需先把 wiki 页抓到 `/tmp/v30.txt`、`/tmp/v40.txt`），提交即可，App 下次打开抽卡页自动拉取。

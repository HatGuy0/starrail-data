# starrail-data

《星穹铁道》卡池 UP 名单数据源，供 StarRailCheckin 抽卡统计页做「歪 / 未歪」判定使用。

- 数据文件：`gacha/banners.json`
- raw 地址：`https://raw.githubusercontent.com/HatGuy0/starrail-data/main/gacha/banners.json`
- 更新方式：直接改 `gacha/banners.json` 并提交，App 下次打开抽卡页自动拉取

## 字段

| 字段 | 说明 |
|---|---|
| `schema` | 结构版本，当前 1 |
| `updated` | 最后更新日期 |
| `banners[]` | 卡池条目：`id` / `type`(char,lc) / `version` / `start` / `end` / `up[]` |
| `standard_chars` | 常驻池五星角色（兜底判定用） |
| `standard_lcs` | 常驻池五星光锥（光锥池按「非 UP 即歪」，此字段可留空） |

时间统一 UTC+08:00。版本 42 天默认 21 天上半 / 21 天下半，有官方公告则按公告精确时刻。

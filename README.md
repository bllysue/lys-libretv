# lys-libretv

LibreTV 源列表自动构建：由 GitHub Actions 每天定时运行，拉取社区源目录、逐个实测「能否搜到结果」，过滤后生成点播源与直播源订阅文件（`sources.json`、`live.m3u`）。

## 文件结构

```
├── build_sources.py                  # 实测点播源 + 构建直播源的主脚本
└── .github/workflows/update-sources.yml   # 定时工作流（每天 UTC 18:00 / 北京 02:00）
```

## 订阅地址

```
https://raw.githubusercontent.com/13112557456/lys-libretv/main/sources.json
```

国内 raw 不通时换 jsDelivr CDN：

```
https://cdn.jsdelivr.net/gh/13112557456/lys-libretv@main/sources.json
```

在 LibreTV「设置 → 源管理 → 数据源订阅」填入即可，首次导入后超过 24 小时会自动刷新。

## 常用操作

- 立即更新：仓库 Actions → `update-sources` → Run workflow。
- 改筛选标准：编辑 `build_sources.py` 里的 `KEY`、`TIMEOUT`、`ADULT_WORDS`。
- 改执行时间：编辑 `.github/workflows/update-sources.yml` 里的 `cron`（UTC 时间）。

## 说明

脚本只读取第三方公开接口的元数据，不下载、不存储任何视频内容；源列表随时间漂移，只保证「跑的那一刻」是准的，请自行遵守当地法律法规。

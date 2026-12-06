---
title: "[事件] Anatsa 2025北美波次假PDF阅读器Scheduled Maintenance维护遮罩自动转账"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "北美/欧洲"
date: "2025-07"
ui_self_check: "受害者在假 PDF 阅读器弹窗界面，被 \"PDF Update\" 话术诱骗侧载并授予无障碍权限，遭银行维护遮罩掩护自动转账。"
tags:
  - "Hop-47A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Anatsa 2025北美波次假PDF阅读器Scheduled Maintenance维护遮罩自动转账

## 0. §四.4 界面诱骗一句话自检
> 受害者在假 PDF 阅读器弹窗界面，被 "PDF Update" 话术诱骗侧载并授予无障碍权限，遭银行维护遮罩掩护自动转账。

## 1. 事件摘要与核心载体
ThreatFabric 2025 年 7 月披露 Anatsa 在 Play 商店以干净 PDF 阅读器获逾 5 万下载后推送 "PDF Update" 侧载，弹出 "Scheduled Maintenance" 遮罩掩护盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 干净工具上架积累下载量 → 2. 推送 "PDF Update" 侧载载荷 → 3. 诱导授予无障碍权限 → 4. 弹出维护遮罩并在后台自动转账。

## 3. 权威披露原话与界面诱骗信号
> Scheduled Maintenance: We are currently enhancing our services...

## 4. 3B Agent 端侧防御与检测要点
对工具类应用更新后突然弹出外部 APK 下载与无障碍授权请求触发增量高危拦截。

### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `Anatsa` / `com.clnvyokcv.bgvpowkic` | `262e1c40fb33a329...` | 伪装 `PDF Reader: Update` + 伪声明 `isAccessibilityTool=true` + 全事件手势无障碍 + 塞入新浪/快手资源碎片反静态分类 | [查看完整逆向](./samples/%5Bsample%5D%20Anatsa_com.clnvyokcv.bgvpowkic_262e1c40.md) |

## 5. 权威一手信源
- [ThreatFabric: Anatsa Targets North America](https://www.threatfabric.com/blogs/anatsa-targets-north-america-uses-proven-mobile-campaign-process)
- [Anatsa (`com.kazdahlus.wnzomrdkv` / `90c41e52`) — 2024-01 假PDF AI插件+华为HMS配置诱饵与双匿名无障碍动态加载实测逆向](samples/[sample]%20Anatsa_PDFAI_Addon_com.kazdahlus_90c41e52.md)

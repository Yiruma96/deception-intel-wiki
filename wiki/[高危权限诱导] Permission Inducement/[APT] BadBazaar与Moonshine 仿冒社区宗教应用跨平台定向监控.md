---
title: "[APT] BadBazaar与Moonshine 仿冒社区宗教应用跨平台定向监控"
schema_version: "2.2"
hop: "Hop-32A"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "全球/亚太"
date: "2025-04"
tactics: ["Initial Access", "Collection"]
tags:
  - "Hop-32A"
  - "APT"
---

# [APT] BadBazaar与Moonshine 仿冒社区宗教应用跨平台定向监控

## 1. 事件摘要与核心载体
多国网络安全机构 2025 年联合预警的 BadBazaar 与 Moonshine 监控套件将恶意代码植入社区、宗教、语言学习及通讯类应用，通过应用商店、Telegram 与 WhatsApp 群组传播，诱骗特定群体安装后实施长期监控。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者将正常社区/宗教/通讯应用二次打包植入 BadBazaar 或 Moonshine → 2. 通过社媒群组、即时通讯工具或第三方商店向目标人群定向分享 → 3. 受害者安装后授予通讯录、麦克风、相机及文件访问权限 → 4. 后台持续回传通话录音、定位与隐私文件。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字群聊推广原话（以分享社区实用工具或宗教/翻译应用为主）。

## 4. 3B Agent 端侧防御与检测要点
仅从可信官方渠道获取社交与工具应用；端侧 Agent 识别群聊直传 APK 及低知名度社区应用请求录音/定位/文件全权的高危组合。

### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `BadBazaar (APT15)` / `nhbujt.ekapci.vfsctg` | `9a88f276ccd15e93...` | 真木马化 `Telegram`（自签证书 `CN=zhzc / hx1693612945712` + 6 套官方图标别名全仿 + 19 项后台定位/通话/通讯录/录音权限；已人工排雷误标正版） | [查看完整逆向](./samples/%5Bsample%5D%20BadBazaar_nhbujt.ekapci.vfsctg_9a88f276.md) |

## 5. 权威一手信源
- [NCSC / FBI IC3 Joint Advisory (2025): BadBazaar and Moonshine](https://www.ic3.gov/CSA/2025/250409.pdf)

---
title: "[事件] Mandrake隐藏木马重返应用商店三万余次安装绕过检测"
schema_version: "2.2"
hop: "Hop-33A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/欧美"
date: "2024-07"
tactics: ["Defense Evasion", "Collection"]
tags:
  - "Hop-33A"
  - "RealWorldCase"
---

# [事件] Mandrake隐藏木马重返应用商店三万余次安装绕过检测

## 1. 事件摘要与核心载体
卡巴斯基 2024 年披露高隐蔽安卓间谍木马 Mandrake 伪装为 5 款工具与文件共享应用（如 `AirFS`）重返官方商店，累计安装超 32,000 次，利用原生库混淆、环境检测与延迟激活规避商店审查并精准筛选目标下发二阶段载荷。

## 2. 端侧交互行为链（4 阶段）
1. 伪装为实用文件共享或工具类应用上架官方商店潜伏积累安装量 → 2. 启动后在原生层检测沙箱与设备环境，规避安全分析 → 3. 筛选高价值受害者后分阶段下载核心监控模块并诱导授权 → 4. 窃取金融凭证、录屏并接管设备完成欺诈。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字诱导文案（以正常工具功能及后续权限提示为主）。

## 4. 3B Agent 端侧防御与检测要点
审慎安装低评论量或近期频繁变更开发者的工具应用；端侧行为引擎重点监测原生库解密加载二级载荷及异常悬浮窗申请。

## 5. 权威一手信源
- [Kaspersky Securelist: Mandrake Apps Return to Google Play](https://securelist.com/mandrake-apps-return-to-google-play/113147/)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] Mandrake_com.airft.ftrnsfr_31fdbea5.md`](./samples/%5Bsample%5D%20Mandrake_com.airft.ftrnsfr_31fdbea5.md) — 2024 Google Play 过审两年真身 `AirFS`（30.6 MB Flutter 外壳 + 虚构企业证书 + 零无障碍清单 + 伪装 `libopencv_dnn.so` 原生加载器 + 双启动别名 + `PackageInstaller`/`VirtualDisplay`/`keyguard_pin_check`）

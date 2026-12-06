---
title: "[事件] Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧洲多国"
date: "2024-09"
ui_self_check: "受害者在仿冒 Chrome/NordVPN 与 Zombinder 界面，被安装 \"plugin\" 话术诱绕过 Android 13+ 受限设置并授无障碍，遭远控盗刷。"
tags:
  - "Hop-47A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒 Chrome/NordVPN 与 Zombinder 界面，被安装 "plugin" 话术诱绕过 Android 13+ 受限设置并授无障碍，遭远控盗刷。

## 1. 事件摘要与核心载体
ThreatFabric 2024 年 9 月披露 Octo2（ExobotCompact 演进版）借 Zombinder 伪装常用软件并提示安装附加 "plugin" 绕过受限设置，实施低画质 VNC 黑屏远控。

## 2. 端侧交互行为链（4 阶段）
1. 安装伪装 Chrome/NordVPN 的宿主 → 2. Zombinder 弹窗要求安装 "plugin" → 3. 引导绕过 Android 13+ 受限设置授无障碍 → 4. 截获通知并 VNC 接管。

## 3. 权威披露原话与界面诱骗信号
> Zombinder will request the installation of an additional 'plugin'

## 4. 3B Agent 端侧防御与检测要点
端侧识别外部封装应用提示下载“额外插件”并跳转应用信息解除受限设置的行为链。

## 5. 权威一手信源
- [ThreatFabric: Octo2 European Banks Under Attack](https://www.threatfabric.com/blogs/octo2-european-banks-already-under-attack-by-new-malware-variant)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] Octo_com.palm.grab_09dcc7dc.md`](./samples/%5Bsample%5D%20Octo_com.palm.grab_09dcc7dc.md) — 2025-02 实测样本（`Android Debug` 证书冒充 `Chrome` + 三大特权齐挂 + **3 项小米安全中心专属权限** + `libvixt.so` 与 157 KB 伪装密文 `assets/xBI.json` + 勿扰静音黑屏接管）
- [`[sample] Octo_com.sense.cruel_6316ca68.md`](./samples/%5Bsample%5D%20Octo_com.sense.cruel_6316ca68.md) — 2025-02 构建工厂同源实测（AOSP 测试密钥 + 3 项小米安全中心权限 + `libvixt.so` + 157 KB 伪 JSON 密文 `assets/JRY.json`，与 18 天后变体 `09dcc7dc` 实证工业化模板）
- [Octo (`com.travelabout8` / `3504d9f2`) — 冒充Google Chrome+西语完全保护设备恐吓与p021c WebView拒权重弹实测逆向](samples/[sample]%20Octo_GoogleChrome_es_3504d9f2.md)

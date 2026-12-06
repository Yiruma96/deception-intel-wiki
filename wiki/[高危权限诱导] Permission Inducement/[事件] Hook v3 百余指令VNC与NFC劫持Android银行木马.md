---
title: "[事件] Hook v3 百余指令VNC与NFC劫持Android银行木马"
category: "高危权限诱导"
hop: "Hop 22A"
active_period: "2024–2025"
region: "全球 40+ 国家"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 22A"
---

# [事件] Hook v3 百余指令VNC与NFC劫持Android银行木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：全球 40+ 国家 ｜ **目标端侧**：Android ｜ **关联组织/家族**：HookBot / ERMAC 生态运营商

## 一、事件核心摘要

Zimperium 披露的 Android 银行木马 Hook v3 集成多达 107 条远控指令，覆盖 VNC/HVNC 实时控屏、文件管理、NFC 卡片数据采集、锁屏 PIN 窃取与伪造勒索界面，影响逾 40 个国家。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 伪装应用侧载分发：通过钓鱼页或第三方渠道诱导安装伪装系统/工具 APK。
- 2. 滥用无障碍服务提权：引导开启 Accessibility 服务并自动授予悬浮窗、短信与存储权限。
- 3. 全功能指令集控机：接入 C2 后按需执行 `start_vnc`、`start_hvnc`、`fmmanager`、`takenfc`、`unlock_pin` 等 107 项指令。
- 4. 多维资金收割：通过隐蔽 HVNC 绕过银行风控直接操作转账，或借助 `ransome` 伪造勒索页面双重变现。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 核心指令集：`start_vnc`、`start_hvnc`、`fmmanager`、`takenfc`、`ransome`、`unlock_pin`（共 107 项）。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非商店 APK 同时请求 Accessibility + MediaProjection + NFC 能力；3B Agent: 识别高仿权限引导弹窗并阻断后台自动点击授权。

## 五、一手权威信源

- [Hook Version 3: The Banking Trojan With the Most Advanced Capabilities - Zimperium](https://zimperium.com/blog/hook-version-3-the-banking-trojan-with-the-most-advanced-capabilities)
- [ERMAC Source Leak & HookBot Analysis - Censys](https://censys.com/blog/ermac-source-leak-hookbot/)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Hook_ChromeUpdate_ZeroLauncher_FaroeCert_202501_19b8bf21|Android 2025-01 Hook 仿 Chrome Update（零桌面图标 + 33 权限三高危组件 + 法罗群岛自签证书实样）]]（`19b8bf21956a`，`Android`，永久落盘验证）
- [[samples/[sample] Android_Hook_2025Jan_ChromeUpdateBosnianCert_26db08ef|[sample] Android_Hook_2025Jan_ChromeUpdateBosnianCert_26db08ef（2025-01-09 Hook银行木马仿Chrome Update：33项权限+无障碍与设备管理器双劫持+自定义自签证书）]]（`sha256:26db08ef8084` · 本地实样已落盘）

- [`[sample] Hook_com.taramasdan.cm_e29def53.md`](./samples/%5Bsample%5D%20Hook_com.taramasdan.cm_e29def53.md) — 2025-05 实测样本（内嵌 **358 帧 Lottie 矢量动画教学 `assets/guide1.json` 合成名「合成 1」** 拼接 WebP 截屏规避纯文本扫描 + `Android Debug` 证书 + 单空格设备管理标签）
- [Hook (`com.jejisinepebuxo.cunenu` / `0968f706`) — 12品牌别名+MIUI权限编辑页+Android 13受限设置跳转与4连BACK黑屏防撤权实测逆向](samples/[sample]%20Hook_com.jejisinepebuxo.cunenu_0968f706.md)

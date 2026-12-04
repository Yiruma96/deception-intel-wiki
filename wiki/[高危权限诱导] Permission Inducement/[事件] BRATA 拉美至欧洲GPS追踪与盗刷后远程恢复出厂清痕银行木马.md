---
title: "[事件] BRATA 拉美至欧洲GPS追踪与盗刷后远程恢复出厂清痕银行木马"
category: "高危权限诱导"
hop: "Hop 28A"
active_period: "2019–2024"
region: "巴西、意大利、英国、波兰及西语区"
target_os: "Android"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 28A"
---

# [事件] BRATA 拉美至欧洲GPS追踪与盗刷后远程恢复出厂清痕银行木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2019–2024 ｜ **主要波及地区**：巴西、意大利、英国、波兰及西语区 ｜ **目标端侧**：Android ｜ **关联组织/家族**：BRATA（A/B/C 三大变种）

## 一、事件核心摘要

Cleafy 披露从巴西蔓延至欧洲的 Android 银行木马 BRATA（含仅申请未知来源安装单权限的轻量下载器 BRATA.C），在借 VNC 截屏与覆盖层完成 SEPA/即时转账后，立即下发 `byebye_format` 指令调用 `DevicePolicyManager.wipeData` 远程将受害者手机恢复出厂设置以毁灭证据、拖延报警。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 单权限下载器规避查杀：BRATA.C 仅申请未知来源安装权限，经 HTTP 拉取真实恶意主 APK。
- 2. 卸载杀软与持久 WebSocket：诱导开启无障碍、设备管理器与 GPS 权限，自动卸载已装杀毒软件。
- 3. VNC 截屏与覆盖窃密：通过 `get_screen` 回传画面，投放银行覆盖层钩取账号与 PIN 码。
- 4. 盗转后远程恢复出厂：资金经 SEPA 转入钱骡账户后触发 `wipeData` 清空整机数据毁迹灭证。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- MD5：`220ec1e3effb6f4a4a3acb6b3b3d2e90`（BRATA.A）、`e664bd7951d45d0a33529913cfbcbac0`（BRATA.B）；C2：`5.39.217.241`。

## 四、一手权威报告逐字原话

> Capability to perform the device factory reset: it appears that TAs are leveraging this feature to erase any trace, right after an unauthorized wire transfer attempt.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 强阻断非企业 MDM 应用申请 `BIND_DEVICE_ADMIN` 设备管理器权限及调用 `wipeData` 恢复出厂接口。

## 六、一手权威信源

- [How BRATA is monitoring your bank account - Cleafy Labs](https://www.cleafy.com/cleafy-labs/how-brata-is-monitoring-your-bank-account)

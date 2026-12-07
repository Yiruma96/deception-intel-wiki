---
title: "[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-58A"
region: "全球（欧/亚/美/土/印等）"
date: "2019-01"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-58A"
  - "端侧界面诱骗"
---

# [事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层

## 0. §四.4 界面诱骗一句话自检

> 受害者在伪装成汇率换算或省电工具的安卓应用引导弹窗中，被诱导开启无障碍服务权限，随后在银行与钱包应用前台被弹出高仿登录覆盖层诱导输入账号密码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58A` ｜ **活跃地区**：全球（欧/亚/美/土/印等） ｜ **时间**：`2019-01`
- **核心摘要**：Anubis银行木马伪装成汇率换算与省电工具上架应用商店，诱骗用户授予无障碍权限后，针对数百款银行与加密钱包弹出动态假登录覆盖层窃密，并可锁屏勒索。

## 2. 端侧用户诱导行为链（四步法）

1. 伪装汇率换算或省电工具上架商店诱导安装 → 2. 通过反复引导弹窗诱骗用户开启无障碍服务权限 → 3. 监测前台目标金融应用并实时叠加伪造登录界面窃取凭据 → 4. 拦截短信验证码并在部分变种中弹出勒索锁屏

## 3. 一手通报与诱骗话术原话

> The Anubis client uses this response to craft an overlay screen which it injects on top of the launched app in an attempt to trick the user into giving up their credentials.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应拦截非辅助类应用高频引导开启无障碍权限的行为，并对金融应用前台突发跨进程覆盖窗口进行阻断告警。

## 5. 一手核验信源

1. [Google Play Apps Drop Anubis, Use Motion-based Evasion - Trend Micro](https://www.trendmicro.com/en/research/19/a/google-play-apps-drop-anubis-banking-malware-use-motion-based-evasion-tactics.html)
2. [What You Need To Know About the Banking Trojan Anubis - Lookout](https://www.lookout.com/threat-intelligence/article/anubis-targets-hundreds-of-financial-apps)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202504_Anubis_TurkishCurrencyConverter_ZeroA11y_Dropper_FakeGoogleCert_7ce3d3aa|Android 2025-04 Anubis 土耳其汇率工具 Currency Converter（仅 10 权限零无障碍清单 + DEX 暗藏锁屏 PIN/设备管理重置 + 伪 Google 证书实样）]]（`2025-04-21` | `Android` | `7ce3d3aa7671`）

- [`[sample] Anubis_ivo.baxkjggmgror.itiukv_2d8c7e26.md`](./samples/%5Bsample%5D%20Anubis_ivo.baxkjggmgror.itiukv_2d8c7e26.md) — 全明文源码 + 真机 UTG 实测（桌面 `MX Player` vs 无障碍 `Google Play Protect` 双轨分裂 + `setCancelable(false)` 假故障索要使用情况统计 + 700ms 定时强跳 + 真机拒权后 `+2.0s` 级联补刀电池优化白名单 + `System Error 495` 防卸载）
- [AnubisDropper (`apps.mustak.sason` / `9046270d`) — 冷启动自隐图标+500ms后台轮询居中Toast与西里尔ОК假错防撤权实测逆向](samples/[sample]%20AnubisDropper_apps.mustak.sason_9046270d.md)
- [Anubis 2025 (`wocwvy.czyxoxmbauu.slsa` / `c7411c0d`) — Chrome更新自禁图标+1秒循环静默跳无障碍与自点击勾选防卸载实测逆向](samples/[sample]%20Anubis_ChromeGuncellemesi_c7411c0d.md)
- [[[sample] Anubis_AndroidUpdateStego_b4bd6552]] — 2024 年真机 UTG 实测 Anubis 样本（`Android Update`），冷启动即由 `Application` 解密伪装图片资源 `image/mediumcrop` 反射加载二阶段 DEX，在无障碍列表中伪称 `Active Secure Service` 且零用途说明，强阻断诱权。
- [[[sample] Anubis_Fattura7LangScare_c38c675a]] — 真机 UTG 实测意大利发票主题 Anubis 样本（`Fattura`），无任何业务界面、冷启动即自藏图标并借后台 `IntentService` 以 1 秒死循环配合 7 国语言系统故障恐吓弹窗、假 `Google Play Protect` 通知与空白 `excludeFromRecents` 跳板强逼开启冒名为 `Android Security` 的无障碍服务。
- [[[sample] Anubis_FlashAlarmToast_53b6cba1]] — 真机 UTG 实测 Anubis 样本（`Flash Player`），首次启动即自禁用桌面图标转由后台 `Alarm` 周期强跳设置页并叠加云端可配居中 Toast `'Enable access for Flash Player Service'`，获权即启动全量击键记录并弹假系统错误阻断卸载。
- [[[sample] Anubis_TikTok700ms25Loop_81446e6a]] — 真机 UTG 实测 Anubis 原始构建样本（包名直白残留 `anubis.bot.myapplication`，桌面与服务名冒充 `TikTok`），后台服务每 700ms 以 `NEW_TASK|CLEAR_TASK` 连续 25 次轰炸式强拉无障碍设置页，并借“系统故障需开启统计权限”不可取消弹窗施压。

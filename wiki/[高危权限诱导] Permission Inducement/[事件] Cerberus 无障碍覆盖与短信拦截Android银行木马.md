---
title: "[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马"
category: "高危权限诱导"
hop: "Hop 23A"
active_period: "2019–2024（源码流出衍生多变种）"
region: "欧美及全球多国"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 23A"
---

# [事件] Cerberus 无障碍覆盖与短信拦截Android银行木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2019–2024（源码流出衍生多变种） ｜ **主要波及地区**：欧美及全球多国 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Cerberus MaaS（后续源码开源化）

## 一、事件核心摘要

ThreatFabric 披露的经典 MaaS Android 银行木马 Cerberus（典型包名 `com.uxlgtsvfdc.zipvwntdy`），奠定了后续无障碍服务自动授权、WebView 钓鱼覆盖、Google Authenticator 2FA 窃取与短信拦截的行业蓝本。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 仿冒工具/Flash 播放器分发：通过短信或钓鱼页诱导侧载安装恶意 APK。
- 2. 滥用无障碍自授权：持续弹窗迫使开启无障碍服务，随即自动模拟点击授予短信、通讯录与悬浮窗权限。
- 3. 覆盖窃密与 2FA 截取：监测银行 App 启动并弹出钓鱼覆盖页，同时直接抓取 Google Authenticator 屏幕动态口令。
- 4. 远控与反卸载：阻止用户进入设置卸载木马，配合 C2 远程执行转账或短信转发。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型包名：`com.uxlgtsvfdc.zipvwntdy`（SHA-256 前缀 `728a6ea4...`）。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非系统应用利用 Accessibility 读取 Authenticator 窗口节点或拦截设置页卸载操作。

## 五、一手权威信源

- [Cerberus: A New Banking Trojan From the Underworld - ThreatFabric](https://www.threatfabric.com/blogs/cerberus-a-new-banking-trojan-from-the-underworld)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Cerberus_YoutubeVanced_37Perm_TripleAuth_28cf23f7|Android Cerberus 仿 YouTube Vanced（37 权限无障碍+设备管理+通知监听三件套实样）]]（`28cf23f76582`，`Android`，永久落盘验证）
- [[samples/[sample] Android_Cerberus_2024Sep_GoodbyeGoogle_MTManagerTelegram_c19cf001|[sample] Android_Cerberus_2024Sep_GoodbyeGoogle_MTManagerTelegram_c19cf001（2024-09 Cerberus挑衅包名GOOD.BYE.GOOGLE实样：仿Android Telegram+MT管理器重打包键MT_Bin_dup+51权限无障碍与设备管理）]]（`sha256:c19cf001efb8` · 本地实样已落盘）

- [`[sample] Cerberus_com.cable.liar_047e3ecd.md`](./samples/%5Bsample%5D%20Cerberus_com.cable.liar_047e3ecd.md) — 2025-01 土耳其更新变体实测（AOSP 测试密钥 + 收敛无障碍事件掩码 `0x820` + 65 份 PicsArt 大厂良性动画噪声灌水 + `wipe-data` 设备管理）
- [Cerberus 2024 (`com.wood.area` / `501eb3e8`) — 冒充Playstore+系统无障碍服务名直写土耳其语祈使句“请授予权限”与原生脱壳恐吓实测逆向](samples/[sample]%20Cerberus_Playstore_TurImperative_501eb3e8.md)
- [[[sample] Cerberus_TrailingSpaceUpdate_9d4ce9cc]] — 真机 UTG 实测 Cerberus 样本（`tail.curious.matrix`），桌面名采用末尾带尾随空格的 `'Android System Update '`、无障碍服务名用本地化意大利语 `Aggiornamento del sistema` 且零描述，并全部改用无关英文词（`label_meat`/`label_dress`）混淆资源键名。
- [[[sample] Cerberus_ThEJsonUpdate_4ff95cad]] — 真机 UTG 实测 Cerberus 样本（`scissors.boss.wide`），桌面用尾随空格 `'Android System Update '`、无障碍用俄/意双语错配 `Aggiornamento del sistema` 且零说明，核心业务全藏在 `assets/ThE.json` 运行期反射注入 `DexClassLoader` 执行。
- [[[sample] Cerberus_15SpacesBlankLabel_a8ecd437]] — 2024 年 Pool-02 实测 Cerberus 样本（`com.safe.census`），桌面应用名由 **15 个连续空格**构成实现无字隐身，搭配 4 个 `NoDisplay + excludeFromRecents` 空标签活动，而系统无障碍列表直接呈现命令式土耳其语 `'Lütfen izin Veriniz'`（请授予权限）诱骗点击。

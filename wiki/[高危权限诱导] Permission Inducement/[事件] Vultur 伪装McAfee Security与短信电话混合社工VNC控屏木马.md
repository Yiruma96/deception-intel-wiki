---
title: "[事件] Vultur 伪装McAfee Security与短信电话混合社工VNC控屏木马"
category: "高危权限诱导"
hop: "Hop 28A"
active_period: "2021–2024"
region: "意大利、澳大利亚、西班牙及欧美多国"
target_os: "Android"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 28A"
---

# [事件] Vultur 伪装McAfee Security与短信电话混合社工VNC控屏木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2021–2024 ｜ **主要波及地区**：意大利、澳大利亚、西班牙及欧美多国 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Vultur / Brunhilda 运营团伙

## 一、事件核心摘要

ThreatFabric 与 NCC Group（2024-04）披露的 Android 银行木马 Vultur 演进为短信+电话混合社工：先发虚假扣款短信诱使回电，话务员再发含篡改版 `McAfee Security` 链接的短信，借三阶段加密载荷与 41 条 FCM 指令实现无障碍实时远控（DTO）本机转账。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 短信+电话混合诱导侧载：首条短信诱骗回拨，假客服再发第二条含篡改版 `McAfee Security` 的下载链接。
- 2. 三阶段动态解密提权：经 Brunhilda 框架解密载荷、隐藏桌面图标并借 WebView 诱导开启无障碍权限。
- 3. 加密 C2 与 VNC/无障碍控屏：早期滥用 AlphaVNC/ngrok 录屏，2024 版升级加密 C2 与 41 条 FCM 指令直接无障碍控屏。
- 4. 本机设备接管（DTO）转账：直接在受害者日常手机上操作银行与加密钱包转账，绕过异地风控。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 伪装名：`McAfee Security`、`Protection Guard`（`com.protectionguard.app`）；主体 SHA-256：`f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2`。

## 四、一手权威报告逐字原话

> When the victim calls the number, the fraudster provides the victim with a second SMS that includes the link to the dropper: a modified version of the McAfee Security app.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非官方渠道安装的假安全软件动态解密载荷并请求无障碍+录屏控机；3B Agent: 拦截“短信回拨后发新链接装杀毒软件”混合社工。

### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `Vultur` / `com.wsandroid.suite` | `14f8c7b4b5ccbc4c...` | 木马化全仿 `McAfee Security`（AOSP `android@android.com` 测试密钥重签）+ 保留数据泄露恐吓文案与动效 + 11 项 DEX 高危 API | [查看完整逆向](./samples/%5Bsample%5D%20Vultur_com.wsandroid.suite_14f8c7b4.md) |

## 六、一手权威信源

- [NCC Group Fox-IT Releases New Tech Blog Analyzing Vultur Android Malware](https://www.nccgroup.com/newsroom/ncc-groups-fox-it-releases-new-tech-blog-analyzing-the-vultur-android-malware/)
- [Vultur, with a V for VNC - ThreatFabric](https://www.threatfabric.com/blogs/vultur-v-for-vnc)
- [`[sample] Vultur_PiccoloFilemanager_bca6f9f2.md`](./samples/%5Bsample%5D%20Vultur_PiccoloFilemanager_bca6f9f2.md) — 官方商店一阶段 Dropper 真身（篡改开源 Amaze File Manager + 零无障碍清单 + 伪造 Google Inc. 证书 + 死信箱 C2 `webnotes[.]pro` + `REQUEST_INSTALL_PACKAGES`）
- [Vultur (`com.trouba.terrasse` / `e907e2a4`) — Piccolo二阶段载荷+四语种Antivirus Protection说明与假Play商店不兼容卸载诱饵实测逆向](samples/[sample]%20Vultur_PiccoloStage2_com.trouba.terrasse_e907e2a4.md)
- [[[sample] Vultur_RecoverFilesDropper_4c950bb7]] — 3.45 MB 仅 12 权限零无障碍的 Vultur 一阶段释放器 `RecoverFiles`（`com.umac.recoverallfilepro`，`CN=Umair, L=Rwp`），以“免费恢复误删文件”为诱饵，仅在资源中显露 `general_conditions`（`By installing the update, you agree to...`）引导静默拉取二阶段完整 AlphaVNC 无障碍控屏载荷。

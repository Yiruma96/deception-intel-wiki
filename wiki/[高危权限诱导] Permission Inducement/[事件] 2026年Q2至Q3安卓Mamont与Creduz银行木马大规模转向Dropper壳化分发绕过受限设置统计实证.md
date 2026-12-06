---
title: "[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-98A"
ui_self_check: "2026年二三季度全球近三十八万个安卓恶意安装包实测统计表明，黑产已大规模放弃直接发送单包银行木马，转而给Mamont与新兴Creduz套上洁净外衣做成两阶段Dropper诱导点击“更新/解压”以绕过受限设置与商店扫描。"
---

# [事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证

## 0. §四.4 界面诱骗一句话自检
> 2026年二三季度全球近三十八万个安卓恶意安装包实测统计表明，黑产已大规模放弃直接发送单包银行木马，转而给Mamont与新兴Creduz套上洁净外衣做成两阶段Dropper诱导点击“更新/解压”以绕过受限设置与商店扫描。

## 1. 事件摘要与核心载体
Kaspersky在2026年8月与11月连续发布的《2026年Q2 / Q3 移动威胁统计报告》（Q3单季检出`378,456`个恶意安装样本）揭示了Android权限诱导生态的结构性迁移：随着Android 13–16受限设置（Restricted Settings）与Google Play Protect对单包侧载木马申请无障碍、通知监听及短信权限的拦截日益严密，`Trojan-Dropper`（木马释放器）攻击占比出现陡峭跃升，与独立银行木马合计已占全部被检出恶意应用的50%以上；其中主力军正是被层层“套壳打包（Packaging）”的`Mamont`以及在2026年高频迭代测试绕过特性的新兴银行家族`Creduz`——攻击者先用低敏权限洁净外壳落地诱导用户点击内部“安装组件/重装更新”按钮，借会话式安装链路为二阶段载荷解封高危权限。

## 2. 端侧交互行为链（4 阶段）
1. 面对系统受限设置对浏览器/IM直接侧载APK封禁无障碍与通知监听的防线，黑产将Mamont与Creduz核心载荷加密塞入洁净Dropper外壳 → 2. 一阶段外壳仅申请基础存储与`REQUEST_INSTALL_PACKAGES`权限，顺利绕过云端与端侧首轮静态高危权限画像拦截 → 3. 用户启动外壳后看到“需更新必要组件”内部诱骗弹窗，点击确认触发Session-based会话式包安装器释放二阶段真身 → 4. 二阶段银行木马借非浏览器直接侧载来源身份避开受限设置灰化锁死，顺畅弹出无障碍、短信与控屏授权框接管设备

## 3. 权威披露原话与界面诱骗信号
> Kaspersky 2026年Q2与Q3移动威胁报告统计证实，单季37.8万余个安卓恶意样本中Trojan-Dropper占比急剧攀升并与银行木马合计过半，核心驱动力系攻击者将Mamont及高频迭代的新家族Creduz封装进多阶段Dropper中以测试和绕过系统防护机制。

## 4. 3B Agent 端侧防御与检测要点
端侧SG + HSDR必须建立“父子安装包血缘追踪（Installer Provenance Chain）”：凡源头来自浏览器或IM侧载的一阶段Dropper，其通过`PackageInstaller.Session`释放的二阶段子包必须强制继承父包的`Restricted Settings`受限标记。

## 5. 权威一手信源
- [Mobile Threat Report for Q3 2026: Surge in Packaged Banking Droppers (Mamont & Creduz) - Securelist](https://securelist.com/malware-report-q3-2026-mobile-statistics/121844/)
- [Q2 2026 Android Threat Landscape: Creduz Iteration and Trojan-Dropper Packaging Shift - Securelist](https://securelist.com/malware-report-q2-2026-mobile-statistics/120948/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202612_XYRO012_CorruptedAXML_AntiAndroguard_InMemoryDEX_43b12498|Android 2026-12 畸形 AXML 致盲静态解析器实样 XYRO-012.apk（Manifest 损坏致权限/包名解析归零却含内存 DEX 与改密原语）]]（`43b124981f4d` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android_202612_WeddingInvitation_FakePlayUpdate_InMemoryDEX_NBCUCert_50482811|Android 2026-12 社交婚礼请柬木马 Wedding Invitation（零无障碍 15 权限 + 假 Google Play 更新页 + 内存 DEX + 伪 NBC Universal 证书实样）]]（`50482811406a` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android16_SDK36_UzbekWedding8_EvangelionDropper_PolyARSC_AOSP_6929dc1f|Android 16（SDK 36）2026-12 乌兹别克婚礼照 To'ydan arxivi (8).jpeg 一阶段投放器（#l88Y7*5r6# 超长密文 ARSC + AOSP 测试钥实样）]]（`6929dc1f530b` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android16_SDK36_UzbekWedding10_Dropper_EncryptedARSC_ShenzhenCert_a96be0f7|Android 16（SDK 36）2026-12 乌兹别克婚礼照 Tօ ’ ʏdan arxivi(10).jpeg 一阶段投放器（=d2bm+jw= 加密 ARSC + 深圳青戈科技签名实样）]]（`a96be0f707bc` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android_202612_WWVPN_Stage2_30Perm_A11y_Notif_VPN_AmneziaDecoy_99800101|Android 2026-12 WWVPN 二阶段隐身主体（30 权限无障碍+通知+VPN + 零图标 + 仿开源 AmneziaVPN 实样）]]（`99800101105d` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android15_SDK35_WWVPN_Stage1_11Perm_SessionDropper_202612_4bd98941|Android 15（SDK 35）2026-12 WWVPN 一阶段零无障碍投放器（11 权限 PackageInstaller Session + 多语安装进度伪装实样）]]（`4bd98941a6fd` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android_202612_GolosRu_QuadrupleCrown_43Perm_14DEX_DecoyAPI_e33e0e62|Android 2026-12 俄语投票 GolosRu（四冠权限 a11y+admin+notif+vpn + 43 权限 14 项全栈 DEX + 假白域 API 混淆实样）]]（`e33e0e623528` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android15_SDK35_GolosRu_11Perm_ZeroA11y_VPN_SessionDropper_202612_799636d7|Android 15（SDK 35）2026-12 俄语 GolosRu 零无障碍 11 权限投放器（VpnService + Session 实样）]]（`799636d72b0b`，`Android`，永久落盘验证）
- [[samples/[sample] Android_202612_BestVPN_Stage2_30Perm_A11y_Notif_VPN_ZeroLauncher_4fc57cbb|Android 2026-12 BestVPN 二阶段隐身主体（30 权限无障碍+通知+VPN+来电筛选 + 零桌面图标实样）]]（`4fc57cbb6911`，`Android`，永久落盘验证）
- [[samples/[sample] Android15_SDK35_BestVPN_Stage1_ZeroA11y_SessionDropper_202612_a2ca87cf|Android 15（SDK 35）2026-12 BestVPN 一阶段零无障碍投放器（11 权限 PackageInstaller Session + 俄英双语更新催促实样）]]（`a2ca87cf4506`，`Android`，永久落盘验证）

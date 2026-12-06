---
title: "[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马"
category: "高危权限诱导"
hop: "Hop 28A"
active_period: "2021–2024"
region: "英、意、美及欧洲多国"
target_os: "Android"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 28A"
---

# [事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2021–2024 ｜ **主要波及地区**：英、意、美及欧洲多国 ｜ **目标端侧**：Android ｜ **关联组织/家族**：SharkBot 运营团伙

## 一、事件核心摘要

Cleafy 与 NCC Group 披露的 SharkBot 借假杀软清理 Dropper 上架 Google Play 并滥用通知快捷回复（Direct Reply）裂变扩散，内置 `localATS` 自动转账系统，无需人工实时值守即可在受害者本机银行 App 内自动填单并绕过 MFA 完成划账。

## 二、4 阶段端侧诱骗与交互行为链

- 1. Play 假杀软上架与通知裂变：精简版 Dropper 伪装杀毒软件上架商店，并用 Direct Reply 自动回复消息群发短链。
- 2. ATS 静默安装完整主体：获无障碍权限后经 RC4+RSA 通信接收指令，自动点击下载安装完整版 SharkBot。
- 3. 覆盖钓鱼与验证码截取：综合 WebView 覆盖、键盘记录与 `getNotify` 捕获凭据、卡号及 MFA 动态码。
- 4. `localATS` 自动填单盗转：按 C2 下发的 JSON 动作序列自动填充转账金额与收款账号完成本机划账。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- Dropper SHA-256：`a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c`；主体 SHA-256：`9701bef2231ecd20d52f8fd2defa4374bffc35a721e4be4519bda8f5f353e27a`。

## 四、一手权威报告逐字原话

> It enables adversaries to auto-fill fields in legitimate mobile banking apps and initate money transfers, where other Android banking malware, like Anatsa/Teabot or Oscorp, require a live operator to insert and authorize money transfers.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 阻断非系统应用利用无障碍在金融 App 中执行自动文本填充与确认按钮点击序列。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_SharkBot_Norton360_DualBrand_PlayProtect_A11y_8f45831b|Android SharkBot 仿冒 Norton 360 杀毒软件（桌面 Norton + 无障碍弹窗切标 Google Play Protect 双品牌欺骗实样）]]（`8f45831b1df8`，`Android`，永久落盘验证）
- [[samples/[sample] Android_SharkBot_FakeGooglePlayProtect_Base64DGA_9DEX_4f182281|Android SharkBot 仿冒 Google Play Protect（15 权限 9 项 DEX 原语 + Base64 伪随机 C2 域实样）]]（`4f1822817690`，`Android`，永久落盘验证）
- [[samples/[sample] Android_SharkBot_PowerfulCleaner_BlankLinePush_FakeToggle_d05fb8c6|[sample] Android_SharkBot_PowerfulCleaner_BlankLinePush_FakeToggle_d05fb8c6（SharkBot假杀毒Powerful Cleaner：多空行挤出无障碍警告+故意拼错Accessiblility+假已开启开关半透明遮罩教学+伪Google证书）]]（`sha256:d05fb8c6899c` · 本地实样已落盘）
- [[samples/[sample] Android_SharkBot_AtomCheckedSwitchLoop_b4a031c1|[sample] Android_SharkBot_AtomCheckedSwitchLoop_b4a031c1（SharkBot清理木马Atom Clean-Booster：空行挤警告+假已开启Switch遮罩+获权自动BACK退场与云脚本点击）]]（`sha256:b4a031c10801` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_AntivirusSuperCleaner_NotifA11y_a56dacc0|[sample] Android_AntivirusSuperCleaner_NotifA11y_a56dacc0（Antivirus Super Cleaner 32权限通知清理伪装：借清理垃圾通知诱导通知监听与无障碍全局控制）]]（`sha256:a56dacc09382` · 本地实样已落盘）
- [[samples/[sample] Android_SharkBot_AtomCleanerTypos_20e86887|[sample] Android_SharkBot_AtomCleanerTypos_20e86887（SharkBot假杀毒清理Atom Clean-Booster：单按钮Grant Now+多处错拼反警告描述+伪Google签名）]]（`sha256:20e8688726e8` · 本地APK与审计目录已落盘）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `SharkBot` / `com.ltdevelopergroups.litecleaner.m` | `72512e7de8099e66...` | A4 通知监听（`Sort out spam notifications`）+ A1 无障碍系统警告消解原话（`accept Android system warinings`）+ `PackageInstaller$Session` | [查看完整逆向](./samples/%5Bsample%5D%20SharkBot_com.ltdevelopergroups.litecleaner.m_72512e7d.md) |

## 六、一手权威信源

- [SharkBot: a new generation Android banking Trojan distributed on Google Play - NCC Group](https://www.nccgroup.com/research/sharkbot-a-new-generation-android-banking-trojan-being-distributed-on-google-play-store/)
- [SharkBot: a new generation of Android Trojans targeting banks in Europe - Cleafy](https://www.cleafy.com/cleafy-labs/sharkbot-a-new-generation-of-android-trojan-is-targeting-banks-in-europe)
- [SharkBot (`com.ltdevelopergroups.litecleaner.m` / `218c6e23`) — Play商店假清理杀软LiteCleaner M+25套Lottie动效与A4+Session投放器实测逆向](samples/[sample]%20SharkBot_com.ltdevelopergroups.litecleaner_218c6e23.md)
- [[[sample] SharkBot_PhoneAIDSpamCleanup_844efcee]] — 16.5 MB SharkBot 伪清理工具 `Phone AID, Cleaner, Booster`（`com.sidalistudio.developer.app`），清单零无障碍，通过极具迷惑性的“一键清理垃圾通知（`Sort out spam notifications and clear them in one tap`）”诱导开启 `NotificationListener`，同时内嵌 `package_installer_session`、`dynamic_dex_loader` 与 `accessibility_permission` 引导串。
- [[[sample] SharkBot_TypoAccessiblilityOverlay_dd0641f2]] — Pool-02 实测 **SharkBot** 杀软壳样本（`Antivirus, Super Cleaner`），由远端会话 `atsFull` 标记云控触发 `Grant Now` 不可取消弹窗并压栈**带伪开关与手指指引的半透明浮层**，更在文案中刻意拼错 `Accessiblility`/`warinings`/`orther` 叠加连续空行以逃避关键字规则。

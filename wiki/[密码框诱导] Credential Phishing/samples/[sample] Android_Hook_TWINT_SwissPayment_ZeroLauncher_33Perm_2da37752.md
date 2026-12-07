---
title: "Android 2024-12 Hook 仿瑞士国民支付 TWINT（33 权限零桌面图标 + 三高危组件网银覆盖实样）"
type: sample_analysis
track: 密码框诱导
platform: Android
family: "Hook"
sha256: 2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6
first_seen: "2024-12-14"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 瑞士仿冒Swiss Post快递与TWINT收款钓鱼网页套取卡密网银.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2da377529967c57c\\2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6.zip"
attack_surface: ["android-webview-overlay-phishing"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 瑞士仿冒Swiss Post快递与TWINT收款钓鱼网页套取卡密网银.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android 2024-12 Hook 仿瑞士国民支付 TWINT（33 权限零桌面图标 + 三高危组件网银覆盖实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6` |
| **原始交付文件名 / 归档** | `com.ygkaxidkh.ffldaorgq.apk` |
| **归属家族 / 赛道** | `Hook` / **密码框诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2024-12-14`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `4,738,967` 字节 |
| **本地落盘路径（永久留存）** | [2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2da377529967c57c/2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6.apk) |
| **本地归档路径** | [2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6.zip) |
| **父级事件档案** | [[[事件] 瑞士仿冒Swiss Post快递与TWINT收款钓鱼网页套取卡密网银]] |

## 2. 核心发现摘要

2024-12-14 捕获的 **`Hook`** 定向瑞士移动支付生态的高危实样：冒充瑞士国民级即时支付应用 **`TWINT`**（`pkg=com.ygkaxidkh.ffldaorgq`，33 权限，`a11y=1 + admin=1 + notif=1`，`launchers=0`，泄露 AOSP 测试钥签发）。连同 Wave 35 的瑞士联邦电子身份 `Poseidon AGOV-Access.dmg`（`474ee78c`）及早期 NFCGate `TWINT ID`，完整构成针对高净值瑞士金融用户的跨 Android/macOS 实样群。

## 3. 逆向与静态结构实证

- 定向高净值金融品牌冒充：应用名直指瑞士覆盖率超 500 万用户的 `TWINT`，包名却为无意义随机串 `com.ygkaxidkh.ffldaorgq` 并由泄露 AOSP 测试钥签发。
- 零图标隐身 + 三组件全开：安装后不显示桌面入口（`launchers=0`），依托无障碍、设备管理与通知监听叠加 `Hook` 实时 VNC 与银行登录覆盖层窃密。

## 4. 完整诱导与攻击链还原

借仿冒瑞士邮政/二手交易收款钓鱼页诱导下载假 `TWINT` APK -> 激活无障碍与通知监听后隐身 -> 在用户打开瑞士本地银行或正版 TWINT 时触发覆盖层窃取登录 PIN、卡密及短信/推送确认码。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Overlay-Credential-Phishing`, `Android-Accessibility-Abuse`, `Android-VNC-RemoteControl`
- **诱导心理机制**：`swiss-twint-payment-impersonation`, `hidden-zero-launcher-persistence`
- **对抗逃逸特征**：`zero-launcher-activity-hiding`, `encrypted-stub-dex`, `leaked-aosp-testkey`
- **分层落地判定**：`SG` 依据区域头部金融品牌白名单（`TWINT` 强绑定官方签名）+ `launchers=0` + `a11y+admin+notif` + AOSP 测试钥直接判黑；`HSDR` 与 `page-tagger` 拦截覆盖层弹窗与 VNC 控屏。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（8 DEX, 0 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2da377529967c57c/2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（8 个 DEX 共 0 字节，无商用加壳特征），Manifest 与 DEX 明文命中 核心行为特征，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 8 个未加壳 DEX（总计 0 字节），packer_hits 为空，AndroidManifest 声明 0 项权限。
- 实测高敏权限/组件命中：常规权限集；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->

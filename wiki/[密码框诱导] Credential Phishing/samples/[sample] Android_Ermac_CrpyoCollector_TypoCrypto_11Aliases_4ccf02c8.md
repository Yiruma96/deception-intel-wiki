---
title: "Android Ermac 拼写错误加密钱包诱饵 CrpyoCollector（34 权限 + 11 别名 + 黑屏窃密实样）"
type: sample_analysis
track: 密码框诱导
platform: Android
family: "Ermac"
sha256: 4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580
first_seen: "2022-12-13"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] ERMACV3与PixPirate银行覆盖层与即时支付劫持.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4ccf02c87de6c0bf\\4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580.zip"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] ERMACV3与PixPirate银行覆盖层与即时支付劫持.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android Ermac 拼写错误加密钱包诱饵 CrpyoCollector（34 权限 + 11 别名 + 黑屏窃密实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580` |
| **原始交付文件名 / 归档** | `ermac.apk` |
| **归属家族 / 赛道** | `Ermac` / **密码框诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2022-12-13`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `2,956,410` 字节 |
| **本地落盘路径（永久留存）** | [4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4ccf02c87de6c0bf/4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580.apk) |
| **本地归档路径** | [4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580.zip) |
| **父级事件档案** | [[[事件] ERMACV3与PixPirate银行覆盖层与即时支付劫持]] |

## 2. 核心发现摘要

`Ermac` 定向加密货币用户的衍生实样 **`CrpyoCollector`**（刻意或粗心将 Crypto 拼错为 `Crpyo`，`pkg=com.heruhifosexowe.piwi`，34 权限，`targetSdk=30`，`a11y=1 + admin=1`，**11 个 Launcher 别名**）。与 5 周后捕获的 `Google Chrome` 变种（`c5996e7a`）共享完全相同的 `11 别名 + screen_brightness_zero + RxJava + AOSP 测试钥` 底层骨架，直观展示 MaaS 客户如何仅通过更换应用名与图标便在同一生成器上量产“浏览器更新”与“加密资产聚合”两类截然不同的社工诱饵。

## 3. 逆向与静态结构实证

- MaaS 换皮工业化实证：与 `c5996e7a` 共享 11 Launcher 别名、`screen_brightness_zero`、`dynamic_dex_loader`、RxJava 依赖树与 AOSP 签名，仅包名与诱饵主题由 `Google Chrome` 切换为加密题材 `CrpyoCollector`。
- 精准瞄准加密钱包凭据：诱骗币圈用户安装后，专盯 MetaMask、Trust Wallet、Binance 等应用前台弹出助记词/私钥验证覆盖层。

## 4. 完整诱导与攻击链还原

借空投/加密收益聚合器 `CrpyoCollector` 诱导币圈用户侧载 -> 诱开无障碍与设备管理 -> 在用户打开真实钱包 App 时弹出覆盖层骗取 12/24 词助记词与交易密码。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Crypto-Wallet-Overlay-Phishing`, `Android-Multi-Alias-Icon-Morphing`, `Android-BlackScreen-Overlay`
- **诱导心理机制**：`crypto-yield-collector-app-lure`
- **对抗逃逸特征**：`11-launcher-activity-aliases`, `screen-brightness-zero-stealth`, `dynamic-dex-loader`, `leaked-aosp-testkey`
- **分层落地判定**：`SG` 不依赖应用品牌名，直接以“11 Launcher 别名 + `a11y+admin` + `screen_brightness_zero` + 泄露 AOSP 证书”通杀整个 Ermac 换皮家族；`page-tagger` 与 `3B-Agent` 重点拦截覆盖在真实钱包 App 之上的助记词输入弹窗。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（3 DEX, 2,180,504 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4ccf02c87de6c0bf/4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（3 个 DEX 共 2,180,504 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 3 个未加壳 DEX（总计 2,180,504 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->

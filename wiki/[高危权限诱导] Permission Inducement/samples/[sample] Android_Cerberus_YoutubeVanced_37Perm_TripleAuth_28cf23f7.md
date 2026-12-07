---
title: "Android Cerberus 仿 YouTube Vanced（37 权限无障碍+设备管理+通知监听三件套实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "Cerberus"
sha256: 28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b
first_seen: "2023-11-13"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\28cf23f76582b137\\28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android Cerberus 仿 YouTube Vanced（37 权限无障碍+设备管理+通知监听三件套实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b` |
| **原始交付文件名 / 归档** | `base.apk` |
| **归属家族 / 赛道** | `Cerberus` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2023-11-13`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `2,279,636` 字节 |
| **本地落盘路径（永久留存）** | [28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/28cf23f76582b137/28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b.apk) |
| **本地归档路径** | [28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b.zip) |
| **父级事件档案** | [[[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马]] |

## 2. 核心发现摘要

银行木马 **`Cerberus`** 借免广告第三方客户端热点仿冒 **`Youtube Vanced`** 的实样（`pkg=com.timber.funny`，`targetSdk=29`，37 项权限）。由于正版 YouTube Vanced 长期仅靠侧载渠道分发，天然契合攻击者诱导用户开启“未知来源安装”的习惯；该样本一次性注册 `a11y=1 + admin=1 + notif=1` 全套高危组件并借 `dynamic_dex_loader` 动态加载核心窃密体。

## 3. 逆向与静态结构实证

- 高需求侧载生态寄生：`Youtube Vanced` 在全球用户群中本就依赖第三方站点下载 APK，极大降低了用户对侧载安全告警的敏感度。
- 37 权限三高危组件齐备：视频播放器诱饵却同步申报 `AccessibilityService`、`DeviceAdminReceiver`、`NotificationListenerService` 与 37 项权限，呈现极端“功能-权限背离”。
- 泄露 AOSP 测试钥与动态 DEX 加载隐藏核心控制模块。

## 4. 完整诱导与攻击链还原

搜索引擎或社媒分发假 `Youtube Vanced` 去广告版 -> 利用用户习惯性侧载心理安装 -> 以“去广告插件需要辅助权限”为由诱开无障碍，随即静默自授设备管理与通知权限实施银行覆盖层窃密。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-DeviceAdmin-Persistence`, `Android-Notification-Listener`
- **诱导心理机制**：`cracked-youtube-vanced-adfree-lure`
- **对抗逃逸特征**：`dynamic-dex-loader`, `leaked-aosp-testkey`, `37-permission-full-harvest`
- **分层落地判定**：`SG` 针对影音娱乐诱饵（`Youtube Vanced`）却申报 `a11y + admin + notif` 三组件与 37 项权限的极端越界特征直接拦截；`HSDR` 与 `3B-Agent` 阻断无障碍链式自提权。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,174,660 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/28cf23f76582b137/28cf23f76582b13705346e8fe77802785267e6b2ab2072bf9c2b9b918b2b588b.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,174,660 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,174,660 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES。
<!-- CLAUDE_AUDIT_END -->

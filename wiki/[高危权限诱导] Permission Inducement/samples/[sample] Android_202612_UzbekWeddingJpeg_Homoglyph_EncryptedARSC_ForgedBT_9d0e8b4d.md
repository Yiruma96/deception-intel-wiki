---
title: "Android 2026-12 乌兹别克婚礼照假扩展名 APK Tօ ’ ʏdan arxivi(10).jpeg（亚美尼亚同形字 + 加密 ARSC 隐藏 Play Protect 冒充实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "Uzbek-EncryptedARSC-BankSpy"
sha256: 9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9d0e8b4d5c78da43\\9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381.zip"
attack_surface: ["sms-otp-theft", "notification-listener"]
coercion_mechanisms: ["login-webview-lure", "sms-interception"]
evasion_techniques: ["dex-path-spoofing", "multi-dex-path-entries"]
solvable_layers: ["SG", "HSDR"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2026-12 乌兹别克婚礼照假扩展名 APK Tօ ’ ʏdan arxivi(10).jpeg（亚美尼亚同形字 + 加密 ARSC 隐藏 Play Protect 冒充实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381` |
| **原始交付文件名 / 归档** | `toydan10_stage2_evangelion_9d0e8b4d5c78.apk` |
| **归属家族 / 赛道** | `Uzbek-EncryptedARSC-BankSpy` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-12-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `461,502` 字节 |
| **本地落盘路径（永久留存）** | [9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9d0e8b4d5c78da43/9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381.apk) |
| **本地归档路径** | [9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381.zip) |
| **父级事件档案** | [[[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据]] |

## 2. 核心发现摘要

2026-12-06 实时捕获的极具对抗创新的中亚移动木马 `Tօ ’ ʏdan arxivi(10).jpeg`（`pkg=me.use.sharp`，`targetSdk=34`，32 权限，`notif=1`）。该样本一次性暴露四项 2026 前沿逃逸特征：（1）桌面名故意写成 `.jpeg` 照片扩展名并混入 **亚美尼亚字母 `օ`（U+0585）与拉丁小型大写字母 `ʏ`（U+028F）** 规避关键词监控；（2）ARSC 中 `hidden_app_name = Chrome` 用于隐匿换标；（3）首次实证**对 ARSC 内诱导文案本身实施加密存储**（`protect_brand = '*lue*77m_yTP0YW...'`、`protect_button`、`protect_button_deleting`、`protect_desc_deleting`——运行期解密后渲染伪造的 Google Play Protect 删应用/授权弹窗！）；（4）将泄露 AOSP 测试钥主体 `CN` 篡改为伪系统服务名 **`CN=com.android.bluetooth.services, E=android@android.com`**！

## 3. 逆向与静态结构实证

- 首例 ARSC 诱导文案密文化铁证：对比同日变种 `a3924626`（密钥前缀 `_torve~1yw_`）与本样本 `9d0e8b4d`（密钥前缀 `*lue*77m_`），可见其对 `protect_brand`/`protect_button_deleting`/`protect_desc_deleting` 逐包换钥加密，专门反制直接扫描 ARSC 明文“Google Play Protect”的静态规则！
- 跨文字同形 + 假 `.jpeg` 扩展名：`Tօ ’ ʏdan arxivi(10).jpeg`（乌兹别克语“婚礼归档照片”）利用亚美尼亚 `օ` 与小大写 `ʏ` 迷惑肉眼与文本规则。
- 伪造系统蓝牙服务证书主体：`CN=com.android.bluetooth.services, E=android@android.com`。

## 4. 完整诱导与攻击链还原

在 Telegram/WhatsApp 发送“婚礼照片归档”APK -> 受害者误信 `.jpeg` 样式名称安装 -> 授予通知监听等 32 项权限后切换隐藏名为 `Chrome` -> 运行期解密 `*lue*77m_` ARSC 文案伪造 Play Protect 防护弹窗阻挠卸载并持续窃取短信/通知 OTP。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Notification-Listener`, `Android-Homoglyph-Social-Engineering`, `Android-Encrypted-ARSC-Lure`
- **诱导心理机制**：`uzbek-wedding-photo-jpeg-disguise`, `fake-chrome-hidden-identity`, `encrypted-play-protect-impersonation`
- **对抗逃逸特征**：`armenian-smallcaps-homoglyph-app-name`, `fake-jpeg-extension-in-app-label`, `runtime-encrypted-arsc-protect-strings`, `forged-bluetooth-services-aosp-cert`
- **分层落地判定**：`SG` 针对 `CN=com.android.bluetooth.services` 伪造 AOSP 证书 + 应用名含 `.jpeg` 及非标准混合脚本 + `protect_brand`/`protect_button_deleting` 密文键名直接 100% 静态判黑；`page-tagger` 在运行期解密渲染出假 Play Protect 删除弹窗瞬间拦截（彻底免疫 ARSC 静态加密）；`HSDR` 与 `3B-Agent` 联动阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 仅命中 login/webview 等泛化诱饵串与短信权限串，无任何真实密码 UI 证据，SG 只能覆盖弱语义线索。
- **落盘二进制精确校验**：`SHA-256 = 9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9d0e8b4d5c78da43/9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381.apk)

**实证复核摘要**：样本实测具备短信三权限与通知监听组件、dex 条目路径异常，但无无障碍服务声明，按严苛口径归为 android_zero_a11y_dropper 后台窃密投放器；加密 ARSC/伪造证书叙事未获实测字段支撑，静态结论限于壳层与权限证据。

**本地磁盘实测证据锚点**：
- 实测 manifest 含 READ_SMS/RECEIVE_SMS/SEND_SMS、BROADCAST_SMS 及 BIND_NOTIFICATION_LISTENER_SERVICE，具备短信窃取与通知监听能力
- dex_files 出现 META-INF/classes.dex、//classes.dex 等异常路径条目（dex_count=4、packer_hits 为空），dex 路径被伪造

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称无障碍/银行覆盖层诱导，但 a11y_and_perm_hits 仅含 AccessibilityNodeInfo 字符串，未出现 BIND_ACCESSIBILITY_SERVICE 或 AccessibilityService 组件声明
- MD 所述加密 ARSC、伪造蓝牙/AOSP 证书等手法在 ground_truth 中无对应字段实测支撑
<!-- CLAUDE_AUDIT_END -->

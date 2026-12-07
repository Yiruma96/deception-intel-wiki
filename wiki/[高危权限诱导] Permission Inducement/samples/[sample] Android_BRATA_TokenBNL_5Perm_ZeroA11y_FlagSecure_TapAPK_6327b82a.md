---
title: "Android BRATA 仿意大利银行 token bnl（仅 5 权限零无障碍却含 6 项 DEX 原语 + 二阶段 tap.apk 实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "BRATA"
sha256: 6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830
first_seen: "2022-06-22"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6327b82aaab714dc\\6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830.zip"
attack_surface: ["banking-token-phishing", "staged-apk-delivery"]
coercion_mechanisms: ["bank-impersonation", "sms-interception"]
evasion_techniques: ["request-install-packages-stage2", "media-projection-capture"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android BRATA 仿意大利银行 token bnl（仅 5 权限零无障碍却含 6 项 DEX 原语 + 二阶段 tap.apk 实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830` |
| **原始交付文件名 / 归档** | `TokenNew.apk` |
| **归属家族 / 赛道** | `BRATA` / **密码框诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2022-06-22`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,353,849` 字节 |
| **本地落盘路径（永久留存）** | [6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6327b82aaab714dc/6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830.apk) |
| **本地归档路径** | [6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830.zip) |
| **父级事件档案** | [[[事件] BingoMod伪装安全盾牌内嵌多款意大利银行钓鱼APK与假无障碍工具凭据劫持]] |

## 2. 核心发现摘要

意大利定向银行木马 **`BRATA`** 仿冒法国巴黎银行意大利子公司 **BNL 银行令牌（`token bnl`）** 的极简高危实样（`pkg=com.token.bnl.token`，`targetSdk=29`）。该样本是打破“低权限即安全”误区的绝佳反例：**Manifest 仅申请 5 项权限且零无障碍/零设备管理/零通知监听声明**，DEX 却实测命中高达 **6 项高危原语**（`flag_secure_check`、`screen_brightness_zero`、`type_accessibility_overlay`、`keyguard_pin_check`、`a11y_find_by_id`/`by_text`），并硬编码向 **`hxxp://146[.]70[.]78[.]47/tap[.]apk`** 与 `AppUpdateExample[.]txt` 动态拉取二阶段重型窃密载荷！

## 3. 逆向与静态结构实证

- 5 权限零无障碍高危反差：Manifest 仅 5 项权限、三大敏感组件全为 0，却内置 `flag_secure_check`（探测银行页面防截屏标志）、`screen_brightness_zero`、`type_accessibility_overlay` 与 `keyguard_pin_check` 完整银行对抗原语。
- 明文二阶段投放端点：静态直接提取 `hxxp://146[.]70[.]78[.]47/AppUpdateExample[.]txt` 与 `hxxp://146[.]70[.]78[.]47/tap[.]apk`（典型二阶段 APK 更新投递链），证书为泄露 AOSP 测试钥。

## 4. 完整诱导与攻击链还原

冒充意大利 BNL 银行客服短信诱导安装 5 权限极简版 `token bnl` -> 规避常规权限阈值告警 -> 伪造银行令牌登录界面窃取客户号与 PIN，同时从 `146[.]70[.]78[.]47` 拉取二阶段 `tap.apk` 展开无障碍自动盗转与黑屏掩护。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Banking-Token-Phishing`, `Android-BlackScreen-Overlay`, `Android-Staged-APK-Dropper`
- **诱导心理机制**：`italian-bnl-bank-token-impersonation`
- **对抗逃逸特征**：`ultra-minimal-5-permission-footprint`, `zero-manifest-a11y-declaration`, `flag-secure-bypass-check`, `screen-brightness-zero-stealth`, `staged-tap-apk-fetch`
- **分层落地判定**：`SG` 针对金融品牌词（`token bnl`）+ 泄露 AOSP 证书 + 裸 IP 拉取 `.apk` + `flag_secure_check`/`screen_brightness_zero` 直接判黑（绝不因仅 5 权限而放行）；`HSDR` 阻断从裸 IP 动态下载安装二阶段 `.apk`；`page-tagger` 识别仿 BNL 令牌输入页。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 静态仅见 password/login/bank/webview 字符串命中，html_assets 为空、无覆盖层或密码框布局资产，SG 缺乏可直接判定的 UI 文本证据，仅在运行时真实登录/覆盖界面出现时才有信号。
- **落盘二进制精确校验**：`SHA-256 = 6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6327b82aaab714dc/6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830.apk)

**实证复核摘要**：该样本为 Android 银行木马类 APK，静态可见无障碍服务原语、短信/通讯录读取与安装包下发权限，存在经无障碍读取界面并静默窃取短信与凭据的行为边界。ui_pwd_hits 仅为字符串命中、html_assets 为空，无覆盖层或密码框布局实证，故不按真实银行覆盖层定性，而归入无障碍滥用子赛道；深度限于元数据与行为边界，未验证到 smali 调用链层级。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个 classes.dex（so_files 与 html_assets 均为空、packer_hits 为空），DEX/manifest 层命中 AccessibilityService、AccessibilityNodeInfo、MediaProjection 原语。
- manifest 声明 READ_SMS/RECEIVE_SMS/SEND_SMS/READ_CONTACTS/READ_CALL_LOG/RECORD_AUDIO/REQUEST_INSTALL_PACKAGES 等 ≥28 项权限（ground_truth 字段末尾截断），具备短信与通讯录采集及二阶段安装能力。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称『仅 5 权限』，但 ground_truth 实测 manifest 权限 ≥28 项（含 READ_SMS/SEND_SMS/READ_CONTACTS/READ_CALL_LOG/REQUEST_INSTALL_PACKAGES），权限足迹表述严重失实。
- MD 称『zero-manifest-a11y-declaration』，但 a11y_and_perm_hits 明确含 AccessibilityService 与 AccessibilityNodeInfo 原语；manifest 是否声明 BIND_ACCESSIBILITY_SERVICE 未在 ground_truth 中明示。
- flags 中 CRED_NO_OVERLAY 成立：ui_pwd_hits 仅为字符串级命中，html_assets 为空，无覆盖层/密码框布局实证，不能按真实银行覆盖层定性。
- MD 称含『二阶段 tap.apk 实样』，但 ground_truth 未提供二阶段产物的落盘与哈希字段，投递链仅可由 REQUEST_INSTALL_PACKAGES 等权限间接推断。
<!-- CLAUDE_AUDIT_END -->

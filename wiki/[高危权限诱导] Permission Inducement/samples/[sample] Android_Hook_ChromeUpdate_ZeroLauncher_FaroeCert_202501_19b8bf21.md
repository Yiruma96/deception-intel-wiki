---
title: "Android 2025-01 Hook 仿 Chrome Update（零桌面图标 + 33 权限三高危组件 + 法罗群岛自签证书实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "Hook"
sha256: 19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735
first_seen: "2025-01-09"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Hook v3 百余指令VNC与NFC劫持Android银行木马.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\19b8bf21956aed58\\19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735.zip"
attack_surface: ["fake_chrome_update_lure", "html_overlay_assets"]
coercion_mechanisms: ["fake_browser_update_lure"]
evasion_techniques: ["encrypted_android_manifest", "zero_launcher_hiding_claim"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Hook v3 百余指令VNC与NFC劫持Android银行木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2025-01 Hook 仿 Chrome Update（零桌面图标 + 33 权限三高危组件 + 法罗群岛自签证书实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735` |
| **原始交付文件名 / 归档** | `04.apk` |
| **归属家族 / 赛道** | `Hook` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2025-01-09`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `5,582,002` 字节 |
| **本地落盘路径（永久留存）** | [19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/19b8bf21956aed58/19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735.apk) |
| **本地归档路径** | [19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735.zip) |
| **父级事件档案** | [[[事件] Hook v3 百余指令VNC与NFC劫持Android银行木马]] |

## 2. 核心发现摘要

2025-01-09 捕获的顶级租用制 VNC 银行木马 **`Hook`** 实样（`pkg=com.sobleuiac.ptskggnze`，仿 `Chrome Update`，33 权限，`targetSdk=28`）。样本同时具备零桌面图标（`launchers=0`）、三高危组件全开（`a11y=1 + admin=1 + notif=1`）、主 DEX 全加壳（静态 `dex_hits=0`）以及极具戏谑意味的自生成证书（`CN=foolishsleeping, O=foolishsleeping, C=FO` 法罗群岛），用于绕过静态检测后全面开启实时 VNC 远控与银行覆盖层劫持。

## 3. 逆向与静态结构实证

- 隐身 + 三高危全开 + 重度加壳：33 项权限叠加无障碍、设备管理与通知监听，移除 `CATEGORY_LAUNCHER` 令安装后在桌面不可见，主载荷经强加密加壳保护。
- 特征化自签证书：`CN=foolishsleeping, C=FO` 与随机双段包名 `com.sobleuiac.ptskggnze` 同官方 `Google Chrome` 形成绝对背离。

## 4. 完整诱导与攻击链还原

以 `Chrome Update` 诱导侧载安装 -> 借前置投放器或首次启动诱开无障碍与设备管理 -> 隐藏桌面入口并激活 `Hook` 实时 VNC 远程控屏、手势操作与锁屏 PIN/网银窃密。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-DeviceAdmin-Persistence`, `Android-Notification-Listener`, `Android-VNC-RemoteControl`
- **诱导心理机制**：`fake-chrome-update-lure`, `hidden-zero-launcher-persistence`
- **对抗逃逸特征**：`zero-launcher-activity-hiding`, `encrypted-stub-dex-zero-static-hits`, `randomized-faroe-self-signed-cert`
- **分层落地判定**：`SG` 依据“仿 `Chrome Update` + 非谷歌证书 + `launchers=0` + `a11y+admin+notif`”直接穿透加壳静态拦截；`HSDR` 与 `page-tagger` 在运行期阻断解壳后的无障碍自授与 VNC 控屏。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — AndroidManifest.xml 加密且 a11y_and_perm_hits 缺失（flags 标 PERM_NO_A11Y），静态元数据不足以确证高危权限诱导组件，不列 SG。
- **落盘二进制精确校验**：`SHA-256 = 19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/19b8bf21956aed58/19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735.apk)

**实证复核摘要**：该样本与同批 Hook 变体同构：manifest 加密、5 dex、随机名 HTML 资产与随机前缀自签证书；静态无法证实无障碍与设备管理器组件，因实测无障碍命中缺失按规定重分类为零无障碍投递器。

**本地磁盘实测证据锚点**：
- apk_parse_error 实测为 AndroidManifest.xml 加密，5 个 dex 与 475 个包内条目、5.58 MB 体量，自签证书 META-INF/FOOLISHS.RSA
- html_assets 实测含 assets/chigluntoujbobiwpeowurskopaeqpathmiphqin/sheizvonovblikivplufhushiwphiprogrumepke.html 等 5 个长随机名页面，实测无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService 命中

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 33 权限三高危组件与零桌面图标，但 ground_truth 因 AndroidManifest.xml 加密无法解析、a11y_and_perm_hits 缺失，权限与组件主张未获静态证实，零图标属运行期行为亦不可静态核验
- ground_truth 实测 5 个随机命名 HTML 资产，MD 节选未提及此类资产
<!-- CLAUDE_AUDIT_END -->

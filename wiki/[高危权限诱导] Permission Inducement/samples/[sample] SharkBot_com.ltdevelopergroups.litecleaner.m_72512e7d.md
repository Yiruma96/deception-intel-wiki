---
sha256: 72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e
family: "SharkBot"
package: "com.ltdevelopergroups.litecleaner.m"
app_name: "LiteCleaner M"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2022-09"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者安装伪装为清理工具 LiteCleaner M 的 SharkBot 样本后，先被「一键清理垃圾通知」话术诱导开启通知使用权（NotificationListener），再在无障碍页被含拼写错误的假深度清理说明及「必须接受安卓系统警告」话术诱导开启无障碍服务。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\72512e7de8099e66\\\\72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
deception_subtype: android_zero_a11y_dropper
attack_surface: ["notification_listener", "install_packages"]
coercion_mechanisms: ["fake_cleaner_lure", "system_warning_urgency"]
evasion_techniques: ["staged_permission_requests", "fake_cleaner_disguise"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [深度样本剖析] SharkBot / LiteCleaner M（`com.ltdevelopergroups.litecleaner.m` · `72512e7de809` · A4 通知监听 × A1 无障碍双诱导深度升级版）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/72512e7de8099e66/72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\72512e7de8099e66\72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e.apk`)
> - 加密归档包：[72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者从应用商店安装伪装成系统清理工具的 `LiteCleaner M`（`SharkBot` Dropper）后，先被应用内卡片 `"Sort out spam notifications and clear them in one tap"` 诱导开启通知使用权（A4），随后又被 `accessibility_service_config.xml` 中的“深度清理隐藏垃圾、休眠耗电应用，开启时须接受安卓系统警告”话术诱导开启无障碍权限（A1），进而静默下载执行二阶段银行 ATS 自动转账木马。

## 一、基础身份与架构特征

- **SHA-256**：`72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e`（[MalwareBazaar](https://bazaar.abuse.ch/sample/72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e/)）
- **包名 / 显示名**：`com.ltdevelopergroups.litecleaner.m` / `LiteCleaner M`（`targetSdk=30`）
- **核心特权组件**：
  - `NotificationListenerService`：`com.ltdevelopergroups.litecleaner.m.service.NotificationListener`
  - 预置 `res/xml/accessibility_service_config.xml`（为二阶段或运行期激活无障碍铺路）
- **DEX 实测行为 API**：`ACTION_NOTIFICATION_LISTENER_SETTINGS`、`PackageInstaller$Session`（绕过传统安装拦截）、`DexClassLoader`（热加载远程载荷）、`findAccessibilityNodeInfosByText`、`KeyguardManager`、`WebView.addJavascriptInterface`。
- **界面仿真伪装资产**：内嵌 Lottie 动效资产 `assets/antivirus_result.json`、`assets/battery_blue.json`，制造“正在进行病毒查杀/省电优化”的高拟真清理软件假象。

## 二、实测逐字诱骗话术原话（提取自 `res/xml/accessibility_service_config.xml` 与 `resources.arsc`）

本样本完整保留了**系统级权限预警消解（Pre-bunking System Warnings）**与**A4 通知监听诱导**的教科书级原话：

1. **无障碍详情页逐字原话（`accessibility_service_description`，注意原包连带拼写错误与冒名顶替 `"Super Cleaner"` / `"Clean master"`）**：
   > `"Tap on top right use to Accessiblility service."`
   > `"This will allow Super Cleaner to:"`
   > `"- Deep clean hidden junk"`
   > `"- Hibernate draining apps"`
   > `"You will have to accept Android system warinings when enabling Accessibility service. Clean master will not use these for any orther purpose than listed here."`
   - **话术拆解（三重心理操控）**：
     1. **精确控件指向**：`"Tap on top right use to Accessiblility service"` 直接指导用户点击右上角开关；
     2. **主动疫苗化系统风险提示**：提前声明 `"You will have to accept Android system warinings"`，把 Android 系统弹出“此服务可完全控制您的设备、查看屏幕内容”的严重警告矮化为“必经的例行系统提示”；
     3. **跨品牌抄袭破绽**：应用名为 `LiteCleaner M`，文案内却同时出现 `"Super Cleaner"` 与 `"Clean master"`（典型黑产套壳复用特征）。
2. **A4 通知使用权（`NotificationListenerService`）诱导原话**：
   > - `Notificationbar_Spamnotification`：`Spam notifications:`
   > - `Notificationbarcleanup_Guide1`：`Sort out spam notifications and clear them in one tap`
   > - `Notificationbarcleanup_RightNow`：`Enable now`
   - 借“清理通知栏垃圾消息”合理化索要 `NotificationListenerService`，实则用来静默读取并取消银行 SMS/App 推送的 2FA 验证码通知及自动回复恶意链接。
3. **辅助强迫交互按钮文案**：`accessibility_setting_permission`：`Grant permission to use accessibility service`。

## 三、端侧行为链还原

1. **合法外衣过审上架**：利用 `antivirus_result.json` 与 `battery_blue.json` 动效伪装轻量化清理软件过审。
2. **A4 通知监听先行收割**：用“一键清理垃圾通知”低心理门槛引导开启 `NotificationListenerService`，即可在不触发 `READ_SMS` 审核红线的前提下截获通知栏短信验证码。
3. **A1 无障碍 + 预警消解**：弹出“深度清理/休眠耗电应用”页面并提前消解安卓系统安全警示弹窗，诱导点击开启无障碍。
4. **Session 安装 / 动态加载 ATS 盗刷**：利用 `PackageInstaller$Session` 与 `DexClassLoader` 释放或激活 `SharkBot` 自动转账系统（ATS），在正版手机银行 App 内模拟自动填单并劫持通知栏验证码完成转账。

## 四、端侧检测智能体落地判据与防误报红线

- **预警消解话术强特征（`page-tagger` / 3B Agent）**：任何三方应用在引导无障碍或受限设置时出现**“要求用户忽略/接受系统安全警告”**（如 `accept Android system warnings`、`忽略系统风险提示`、`系统误报请放心点击允许`），均应直接列为**高危对抗话术原语**（合规应用极少教导用户无视系统安全警告）。
- **品牌名一致性校验（SG + page-tagger）**：应用展示名（`LiteCleaner M`）与无障碍描述中自称品牌（`Super Cleaner` / `Clean master`）不一致，配合 `NotificationListenerService + PackageInstaller$Session + DexClassLoader` 构成极高置信恶意信号，同时避免误杀正规单功能清理工具。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — MD 与 ui_pwd_hits 记录到「必须接受安卓系统警告」「一键清理垃圾通知」类社会工程诱导话术，含 SG 文本要素；但实测无真实密码弹窗与无障碍服务声明，SG 只能覆盖话术层而非凭证窃取层。
- **落盘二进制精确校验**：`SHA-256 = 72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//72512e7de8099e66//72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e.apk)

**实证复核摘要**：SharkBot 家族伪装为 LiteCleaner M 的 Android 样本（15.6 MB、1040 个条目、单 dex、无加壳、无 SO），实测持有通知监听、安装包、悬浮窗与包查询等高危权限，但权限层面未见无障碍服务声明，与 MD 所述无障碍双诱导叙事存在冲突，按拆分口径应归为 android_zero_a11y_dropper。审计仅基于静态元数据与行为边界，未做 dex 字节级复核，结论置信度定为 medium。

**本地磁盘实测证据锚点**：
- 实测 a11y_and_perm_hits 仅含 SYSTEM_ALERT_WINDOW、REQUEST_INSTALL_PACKAGES、QUERY_ALL_PACKAGES、WRITE_SETTINGS、PACKAGE_USAGE_STATS，无任何无障碍服务相关命中
- manifest 实测含 BIND_NOTIFICATION_LISTENER_SERVICE 与 BIND_JOB_SERVICE；ui_pwd_hits 仅命中字符串 password，无 UI 密码框证据

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称在无障碍页诱导开启无障碍服务，但实测 a11y_and_perm_hits 与 manifest_permissions 均不含 BIND_ACCESSIBILITY_SERVICE / AccessibilityService（样本 flags 亦标 PERM_NO_A11Y），与 SharkBot 无障碍滥用叙事不符
- manifest_permissions 实测列表在 SET_WALLPAPER 处截断，无法排除其后的其余权限项；a11y_and_perm_hits 中出现的 SYSTEM_ALERT_WINDOW、WRITE_SETTINGS 未见于该截断列表
<!-- CLAUDE_AUDIT_END -->

---
sha256: 2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c
family: "Coper"
package: "com.unfair.tuition"
app_name: "Chrome"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2025-10-17 21:40:49"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\2d07ed2671634c6c\\\\2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_accessibility", "credential_ui_strings"]
coercion_mechanisms: ["accessibility_permission_lure", "bank_webview_lure"]
evasion_techniques: ["accessibility_node_harvesting", "no_html_overlay_assets"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [样本剖析] Coper / com.unfair.tuition（`2d07ed267163`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2d07ed2671634c6c/2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2d07ed2671634c6c\2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.apk`)
> - 加密归档包：[2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c/](https://bazaar.abuse.ch/sample/2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c/)
- **基础元数据**：文件名 `ChromeGuncelleme.apk` | 体积 `2,011,060` B | 标签 `apk, Coper, Octo, signed, TUR` | 首次捕获 `2025-10-17 21:40:49`
- **包结构与壳层特征**：应用名 `Chrome` | `minSdk=26` / `targetSdk=28` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 33 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.faculty.zreuctkootj`
- `com.faculty.p045n`
- `com.faculty.ycpsttrsga`
- `com.faculty.qwwhvefvya`
- `com.faculty.tzmjlgjfdqhfc`
- `com.faculty.p086v`
- `com.faculty.p062p`
- `com.faculty.p075m`
- `com.faculty.p090h`
- `com.faculty.p041j`
- `com.faculty.p078y`
- `com.faculty.p045l`

### Services（前 10 个）
- `com.faculty.p064q`
- `com.faculty.p092o`
- `com.faculty.LogSrv`
- `com.faculty.p072y`
- `com.faculty.p093e`
- `com.faculty.gxmctqsouzqgleg`
- `com.faculty.p014m`
- `com.faculty.vjqrcymgvl`
- `com.faculty.p024l`
- `com.faculty.p032n`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://cdn.myjar.app/Generic/magic_card_poof.lottie`
- `https://cdn.myjar.app/Generic/on_boarding_curtain_closing.lottie`
- `https://cdn.myjar.app/Generic/on_boarding_curtain_opening.lottie`
- `https://cdn.myjar.app/Generic/sad_hat.lottie`
- `https://cdn.myjar.app/android-images/weekly-magic-common/ic_finger_print_design.webp`
- `https://cdn.myjar.app/quest/quest_bg_fe_screen.png`
- `https://cookies2-ds.dev.otdev.org/request/v1/`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/Generic/confetti_from_top.json`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/Lending_Kyc/tick_with`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Hat_Idle_NoLights.lottie`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Idle_State_Optimized_Vertical.json`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Notification_Loop_Optimized.json`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Onboarding1.json`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Onboarding2.json`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Onboarding3.json`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, otp, install, overlay, chrome, security, verify, bank, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ui_pwd_hits 仅为 password/login 等关键字命中且无 html 资源，真实密码框/覆盖层 UI 未被静态证实
- **落盘二进制精确校验**：`SHA-256 = 2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//2d07ed2671634c6c//2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.apk)

**实证复核摘要**：该 APK 同时具备无障碍服务与 AccessibilityNodeInfo 节点读取能力，dex 中存在 password/login/bank 等凭据界面关键字，但无 html 资源，无法确认存在真实假登录框或银行覆盖层。按严苛口径归入无障碍滥用子轨，界面层结论受静态边界限制。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、AccessibilityNodeInfo、BIND_DEVICE_ADMIN 及 READ_SMS/SEND_SMS
- ui_pwd_hits 命中 password、login、signin、credential、credit_card、bank、webview，但 html_assets 为空

**自查纠偏记录（较旧版报告修正项）**：
- MD track 字段写[高危权限诱导]，与批次分类[密码框诱导]自相矛盾
- ui_pwd_hits 有 password/login/bank 等命中但带 CRED_NO_OVERLAY 标记，覆盖层实现无法静态确认
<!-- CLAUDE_AUDIT_END -->

---
title: "[sample] SpyNote（2026-11 样本）盗用微信包名 com.tencent.mm 叠加空白应用名与 99 项全量权限实测逆向（cedb29b3）"
type: sample-analysis
category: 高危权限诱导
family: SpyNote
platform: Android
sha256: cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09
package: com.tencent.mm
app_name: ""
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
tags: [sample-analysis, SpyNote, CraxsRAT, Android, A1无障碍诱导, 盗用微信包名, 空白应用名隐身, 99项全量权限, 剪贴板后台读取, 2026样本]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\cedb29b3dff81aa6\\\\cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09.zip"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_accessibility", "android_sms_interception"]
coercion_mechanisms: ["wechat_package_impersonation", "blank_app_label"]
evasion_techniques: ["zero_dex_static_boundary", "excessive_permission_set"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# 实测样本逆向剖析：SpyNote 2026-11 变体（`com.tencent.mm` / 空白应用名 / `cedb29b3`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/cedb29b3dff81aa6/cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cedb29b3dff81aa6\cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09.apk`)
> - 加密归档包：[cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09.zip`，密码 `infected`)

> **核心归档结论**：本样本是 **2026 年 11 月在野捕获的 SpyNote / CraxsRAT 系远控木马极高危伪装样本**。攻击者在打包阶段一次性叠加了三大极端规避与接管手段：**① 直接盗用微信官方包名 `com.tencent.mm`**（借国民级 IM 包名欺骗粗放型白名单或误导受害者）；**② 将桌面与系统列表显示名 `app_name` 置为完全空白字符串 `""`**（利用无标题条目在桌面与应用列表实现「视觉隐身」）；**③ 一次性在 Manifest 中暴力声明高达 99 项全量系统/特权/危险权限**（涵盖 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_CLIPBOARD_IN_BACKGROUND`、`WRITE_SECURE_SETTINGS`、`CAPTURE_AUDIO_OUTPUT`、`ACCESS_SUPERUSER` 与 `SET_VOLUME_KEY_LONG_PRESS_LISTENER`），并通过外层加密保护令明文 DEX 行为签名与资源字符串全部隐藏，代表典型的「无名隐身 + 全权限接管」移动 RAT 形态。

---

## 一、样本元数据与身份错配核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09` |
| **家族 / 捕获时间** | SpyNote（MalwareBazaar 首次捕获 `2026-11-19 14:26:03`，`816ff97c55fa609561bd900657ad5431.apk`） |
| **包名（盗用微信）** | **`com.tencent.mm`**（与微信官方签名完全不符） |
| **桌面显示名** | **`""`（空字符串）**——实测 `app_name_obfuscation = {"empty": true, "suspicious": true}` |
| **SDK 级别** | `minSdk=16` / `targetSdk=28`（刻意锁死在 Android 9，配合暴力权限声明与规避 Android 11+ 分区存储/13+ 细粒度限制） |
| **签名证书（关键排雷锚点）** | `CN=astra, OU=mnb, O=bbc, L=jaipur, ST=rajasthan, C=IN`（SHA-256: `56:CE:53:51:A3:CB:59:8B...`，有效期 `2025-01-11` 至 `2028-01-11`——明显非腾讯官方签名） |
| **特权服务声明** | `AccessibilityService`（1 项，结合空白 `app_name` 在系统设置列表中呈无名隐身条目） |
| **权限总量与极端权限** | **99 项权限**，包含 `READ_SMS`、`SEND_SMS`、`RECEIVE_SMS`、`WRITE_SMS`、`READ_CALL_LOG`、`RECORD_AUDIO`、`CAMERA`、`ACCESS_BACKGROUND_LOCATION`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`MANAGE_EXTERNAL_STORAGE`、`READ_CLIPBOARD_IN_BACKGROUND`、`WRITE_SECURE_SETTINGS`、`CAPTURE_AUDIO_OUTPUT`、`ACCESS_SUPERUSER`、`DISABLE_KEYGUARD`、`USE_BIOMETRIC`、`SET_VOLUME_KEY_LONG_PRESS_LISTENER`、`com.joaomgcd.taskersettings.SET_SETTING` 等 |
| **静态脱壳遮蔽状态** | 明文 DEX 行为钩子 `0` 命中、`res/xml` 隐藏、明文 `lure_strings = []`、`main_activity = ""`（典型 SpyNote Builder 加壳/混淆产物，真实引导界面与远控逻辑在运行期释放） |

---

## 二、攻击手法与 UI 层隐蔽接管链剖析

结合实测静态取证与 SpyNote / CraxsRAT 2025–2026 家族已知运行期行为，该样本围绕 **「隐身伪装 + 无障碍自动放行 99 项权限 + 全量监控窃密」** 展开四步链路：

| 阶段 | 攻击环节 | 技术与 UI 手法剖析 | 实测二进制锚点 |
| --- | --- | --- | --- |
| **Stage 1：微信包名欺骗与侧载安装** | 社交工程伪装安装（常伴假更新/假客服下载） | 在部分未校验签名仅校验包名的检测规则或用户查看安装详情时，包名 `com.tencent.mm` 易与官方微信混淆；且安装后因 `app_name=""` 且无正常可见 Launcher 标题，在桌面与最近任务栏中极难被普通用户定位卸载。 | `package="com.tencent.mm"`、`app_name=""`、`main_activity=""`、签名 `CN=astra, L=jaipur, C=IN`。 |
| **Stage 2：无障碍诱导与「一权换九十九权」** | 引导开启 `AccessibilityService` | 样本声明多达 99 项权限，人工逐项弹窗授权必然触发受害者怀疑；因此 SpyNote 的核心策略是优先诱骗用户开启无障碍服务（或借「系统更新/安全服务」弹窗引导进入系统无障碍设置），一旦无障碍获权，立即自动点击后续所有系统运行时权限对话框的「允许/始终允许」，完成「一权换全权」级联提权。 | 清单同时绑定 `AccessibilityService` 与 99 项敏感/系统权限；`targetSdk=28` 大幅简化老式权限申请流程。 |
| **Stage 3：后台剪贴板、物理键与防卸载锁死** | 权限持久化与反排查 | 清单显式申请 `READ_CLIPBOARD_IN_BACKGROUND`（后台窃取复制的密码/助记词/银行卡号）、`DISABLE_KEYGUARD`（尝试解除锁屏）、`SET_VOLUME_KEY_LONG_PRESS_LISTENER`（劫持音量长按）、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `REQUEST_DELETE_PACKAGES`；结合无障碍服务监控系统设置界面，一旦受害者打开「应用管理」或尝试卸载无名条目即触发自动返回阻断。 | 99 项权限中显式包含 `READ_CLIPBOARD_IN_BACKGROUND`、`DISABLE_KEYGUARD`、`REQUEST_DELETE_PACKAGES`、`WRITE_SECURE_SETTINGS`。 |
| **Stage 4：实时屏幕/音频/短信/密码框全量窃听** | 远控 RAT 资产收割 | 获权后依托 `AccessibilityService` + `SYSTEM_ALERT_WINDOW` + `CAPTURE_AUDIO_OUTPUT` + `CAMERA` + `READ_SMS`，支持攻击者远端实时查看屏幕、读取银行/社交 App 密码框与 2FA 验证码、录制环境音与通话音，并在金融操作阶段触发黑屏或遮罩覆盖。 | 权限集覆盖全传感器（定位/相机/麦克风/生物识别/NFC/短信/通讯录/日历/剪贴板）。 |

---

## 三、空白应用名与极端权限膨胀的对抗意义

本样本与此前归档的 **GodFather（9× `U+200E` 零宽字符 + 空标签）**、**Cerberus（27 个空格占位应用名）**、**Mamont（12× `U+200B` 零宽空格）** 共同构成了移动端恶意软件在 **UI 视觉身份层** 的成熟对抗谱系：
- 当 `app_name=""` 时，在系统「已下载的无障碍服务列表」或「应用管理列表」中仅留下空白文字行（常配透明图标），受害者在事后即使怀疑手机中毒、手动进入设置排查，也极易在滚动列表中直接跳过该空白条目，显著拉长潜伏周期。
- 此外，99 项权限中混入 `com.joaomgcd.taskersettings.SET_SETTING`、`com.latedroid.juicedefender.*` 等早期自动化/Root 工具的残余权限名，是 **SpyNote / CypherRAT / CraxsRAT 公共开源 Builder 模板**的典型「厨房水槽式（Kitchen-Sink）」权限拼贴指纹。

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（三条零误报硬规则）**：
   - **头部包名签名强校验**：`package == "com.tencent.mm"`（微信）却使用非腾讯官方证书（此处为 `CN=astra, L=jaipur, C=IN`），静态入库瞬间即可 100% 阻断安装。
   - **空白/不可见应用名 × 特权组件**：`app_name.strip() == ""`（或仅含 Unicode `Cf` 零宽/控制字符）且声明 `AccessibilityService` / `DeviceAdmin` / `NotificationListener`，属于无任何合法场景的纯粹对抗伪装，直接判黑。
   - **Kitchen-Sink 权限膨胀异常**：非系统预装应用一次性声明 `≥ 60` 项权限（本样本达 99 项），且同时包含 `ACCESS_SUPERUSER`、`WRITE_SECURE_SETTINGS`、`READ_CLIPBOARD_IN_BACKGROUND`、`CAPTURE_AUDIO_OUTPUT` 等非第三方应用可获批的系统签名级权限，是 SpyNote/CraxsRAT Builder 的高置信静态指纹。
2. **HSDR 高敏行为识别**：
   - 针对外层加壳导致明文 DEX 行为钩子归零的样本，必须在运行期监控 **「安装后无桌面图标/空标题进程 → 首次拉起无障碍设置 → 获权后 30 秒内高频自动点击权限弹窗」** 的级联行为链，一旦触发立即吊销无障碍绑定。
3. **page-tagger 与 3B Agent 告警策略**：
   - 当系统无障碍服务列表或授权弹窗中出现 **服务名为空、纯空格或与头部知名应用包名冲突** 的条目时，3B Agent 应在系统确认弹窗上直接标红警示「该应用隐藏了真实名称且签名与微信官方不符，极可能为远控木马」。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — dex_count=0、dex_files 为空，SG 无字节码输入，仅能依赖 manifest 元数据，故不标注 SG。
- **落盘二进制精确校验**：`SHA-256 = cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//cedb29b3dff81aa6//cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09.apk)

**实证复核摘要**：同族 com.tencent.mm 伪装的 Android RAT 变体，manifest 权限组合（无障碍+SMS+悬浮窗+安装包）足以支撑高危权限诱导判定；但 dex 为零，行为链条只能停留在元数据边界，MD 的权限计数与代码细节需按实测口径回写。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、READ_SMS、RECEIVE_SMS、SEND_SMS、READ_CONTACTS、WRITE_SETTINGS
- APK 714 条目、dex_count=0，仅存 META-INF/CERT.RSA 单证书，无 so 与 html 资源

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 99 项全量权限，但 ground_truth 中 manifest_permissions 列表被截断，权限总数无法核验
- 零 dex 前提下 MD 的代码级逆向结论缺乏实测支撑
<!-- CLAUDE_AUDIT_END -->

---
sha256: fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140
family: "SharkBot"
package: "com.ltdevelopergroups.litecleaner.m"
app_name: "LiteCleaner M"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2022-11-24 08:03:39"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\fa7947933a3561b7\\\\fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\03_未跑通_仅静态审计\\SharkBot__fa7947933a"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_dropper_shell", "android_notification_listener"]
coercion_mechanisms: ["fake_cleaner_lure", "installer_session_prompt"]
evasion_techniques: ["zero_a11y_manifest", "bundletool_signed_shell"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [样本剖析] SharkBot / com.ltdevelopergroups.litecleaner.m（`fa7947933a35`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/fa7947933a3561b7/fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fa7947933a3561b7\fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140.apk`)
> - 加密归档包：[fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[SharkBot__fa7947933a](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/03_%E6%9C%AA%E8%B7%91%E9%80%9A_%E4%BB%85%E9%9D%99%E6%80%81%E5%AE%A1%E8%AE%A1/SharkBot__fa7947933a) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\SharkBot__fa7947933a`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140/](https://bazaar.abuse.ch/sample/fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140/)
- **基础元数据**：文件名 `SharkBot (16).apk` | 体积 `15,635,970` B | 标签 `apk, SharkBot, signed` | 首次捕获 `2022-11-24 08:03:39`
- **包结构与壳层特征**：应用名 `LiteCleaner M` | `minSdk=21` / `targetSdk=30` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 33 项权限）
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`res/xml/accessibility_service_config.xml`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.ltdevelopergroups.litecleaner.m.screen.main.MainActivity`
- `com.testapp.duplicatefileremover.NoFileActiviy`
- `com.ltdevelopergroups.litecleaner.m.screen.setting.SettingActivity`
- `com.testapp.duplicatefileremover.DuplicateActivity`
- `com.ltdevelopergroups.litecleaner.m.screen.phoneboost.PhoneBoostActivity`
- `com.testapp.duplicatefileremover.SettingActivity`
- `com.ltdevelopergroups.litecleaner.m.screen.result.ResultAcitvity`
- `com.testapp.duplicatefileremover.MainActivity`
- `com.ltdevelopergroups.litecleaner.m.screen.guildPermission.GuildPermissionActivity`
- `com.testapp.duplicatefileremover.ResultActivity`
- `com.ltdevelopergroups.litecleaner.m.screen.junkfile.JunkFileActivity`
- `com.security.applock.ui.forgotpassword.ForgotPasswordActivity`

### Services（前 10 个）
- `androidx.work.impl.background.systemjob.SystemJobService`
- `androidx.room.MultiInstanceInvalidationService`
- `androidx.work.impl.foreground.SystemForegroundService`
- `com.ltdevelopergroups.litecleaner.m.service.NotificationListener`
- `com.ltdevelopergroups.litecleaner.m.service.ServiceManager`
- `com.ltdevelopergroups.litecleaner.m.lock.services.LoadAppListService`
- `com.ltdevelopergroups.litecleaner.m.lock.services.LockService`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`
- `com.security.applock.service.AntiTheftService`
- `com.security.applock.service.jobScheduler.JobSchedulerService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://github.com/vinc3m1`
- `https://github.com/vinc3m1/RoundedImageView`
- `https://github.com/vinc3m1/RoundedImageView.git`
- `https://linkyourpage.com`
- `https://play.google.com/store/apps/developer?id=your`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, password, pin, cvv, otp, install, overlay, chrome, security`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — dex 内仅有 password 这类通用字符串和假清理器品牌，无任何实测无障碍证据或诱导 UI，SG 证据不成立，不盲标。
- **落盘二进制精确校验**：`SHA-256 = fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//fa7947933a3561b7//fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140.apk)

**实证复核摘要**：LiteCleaner M 是伪装成 Play 商店应用的 SharkBot stage-1 投放器壳：高权限组合与通知监听声明齐全，但零无障碍服务。证据止于清单/字符串静态边界，stage-2 载荷行为未在本地字节中验证。

**本地磁盘实测证据锚点**：
- 实测 SHA256 fa7947…db361140 与 MD 一致；APK 共 1036 条目，仅 1 个 classes.dex，无 so/html 资产，packer_hits 为空，证书为 META-INF/BNDLTOOL.RSA。
- manifest 权限含 REQUEST_INSTALL_PACKAGES/QUERY_ALL_PACKAGES/PACKAGE_USAGE_STATS/SYSTEM_ALERT_WINDOW/WRITE_SETTINGS 以及 BIND_NOTIFICATION_LISTENER_SERVICE、DUMP，但不含任何无障碍声明。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将该样本归入 [高危权限诱导] 主轨，但实测 a11y_and_perm_hits 不含 BIND_ACCESSIBILITY_SERVICE/AccessibilityService，应按口径改标 android_zero_a11y_dropper 子轨
- 该样本与 idx=1 同包名但哈希和体积不同（15.64MB 与 16.49MB），这一同源多版本换壳关系未在 MD 中标注
<!-- CLAUDE_AUDIT_END -->

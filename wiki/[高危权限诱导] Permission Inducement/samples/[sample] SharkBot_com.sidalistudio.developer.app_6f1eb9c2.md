---
sha256: 6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1
family: "SharkBot"
package: "com.sidalistudio.developer.app"
app_name: "Phone AID, Cleaner, Booster"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2022-11-24 08:03:31"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\6f1eb9c21b026eec\\\\6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\02_跑通有UTG但未触发无障碍\\SharkBot__6f1eb9c21b"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_dropper_shell", "android_notification_listener"]
coercion_mechanisms: ["fake_cleaner_booster_lure", "installer_session_prompt"]
evasion_techniques: ["zero_a11y_manifest", "bundletool_signed_shell"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [样本剖析] SharkBot / com.sidalistudio.developer.app（`6f1eb9c21b02`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6f1eb9c21b026eec/6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6f1eb9c21b026eec\6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.apk`)
> - 加密归档包：[6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[SharkBot__6f1eb9c21b](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/02_%E8%B7%91%E9%80%9A%E6%9C%89UTG%E4%BD%86%E6%9C%AA%E8%A7%A6%E5%8F%91%E6%97%A0%E9%9A%9C%E7%A2%8D/SharkBot__6f1eb9c21b) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SharkBot__6f1eb9c21b`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1/](https://bazaar.abuse.ch/sample/6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1/)
- **基础元数据**：文件名 `SharkBot (15).apk` | 体积 `15,656,692` B | 标签 `apk, SharkBot, signed` | 首次捕获 `2022-11-24 08:03:31`
- **包结构与壳层特征**：应用名 `Phone AID, Cleaner, Booster` | `minSdk=21` / `targetSdk=30` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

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
- `com.sidalistudio.developer.app.lock.activities.setting.SecuritySettingActivity`
- `com.security.applock.ui.main.MainActivity`
- `com.sidalistudio.developer.app.screen.smartCharger.SmartChargerBoostActivity`
- `com.security.applock.ui.splash.SplashActivity`
- `com.security.applock.ui.password.PasswordActivity`
- `com.security.applock.ui.guildPermission.GuildPermissionActivity`
- `com.sidalistudio.developer.app.screen.splash.SplashActivity`
- `com.security.applock.ui.forgotpassword.ForgotPasswordActivity`
- `com.sidalistudio.developer.app.screen.main.MainActivity`
- `com.testapp.duplicatefileremover.NoFileActiviy`
- `com.sidalistudio.developer.app.screen.setting.SettingActivity`
- `com.testapp.duplicatefileremover.DuplicateActivity`

### Services（前 10 个）
- `com.security.applock.service.jobScheduler.JobSchedulerService`
- `com.google.android.gms.ads.AdService`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`
- `androidx.work.impl.background.systemjob.SystemJobService`
- `androidx.room.MultiInstanceInvalidationService`
- `com.sidalistudio.developer.app.lock.services.LockService`
- `androidx.work.impl.foreground.SystemForegroundService`
- `com.sidalistudio.developer.app.service.NotificationListener`
- `com.sidalistudio.developer.app.service.ServiceManager`
- `com.sidalistudio.developer.app.lock.services.LoadAppListService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://github.com/vinc3m1`
- `https://github.com/vinc3m1/RoundedImageView`
- `https://github.com/vinc3m1/RoundedImageView.git`
- `https://linkyourpage.com`
- `https://play.google.com/store/apps/developer?id=your`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, cvv, otp, install, overlay, chrome, security`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — cvv 与 password 仅为字符串级残留，无实测覆盖层或密码 UI，且零无障碍，SG 不能成立。
- **落盘二进制精确校验**：`SHA-256 = 6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//6f1eb9c21b026eec//6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.apk)

**实证复核摘要**：Phone AID, Cleaner, Booster 为同源假清理加速投放器壳：manifest 权限组合含安装会话/使用统计/通知监听并残留 cvv 凭据串，但零无障碍与零实测覆盖层。定性应归 android_zero_a11y_dropper，证据止于静态边界。

**本地磁盘实测证据锚点**：
- 实测 SHA256 6f1eb9c2…7bacf3d1 匹配；APK 共 1039 条目、仅 1 个 classes.dex、15.66MB、无 so/html 资产、packer_hits 为空。
- a11y_and_perm_hits 无无障碍项；manifest 含 REQUEST_INSTALL_PACKAGES、PACKAGE_USAGE_STATS、BIND_NOTIFICATION_LISTENER_SERVICE、DUMP；ui_pwd_hits 含 password 与 cvv，仅字符串级命中。

**自查纠偏记录（较旧版报告修正项）**：
- MD 归入 [高危权限诱导] 主轨，但实测零无障碍声明，应改标 android_zero_a11y_dropper 子轨口径
- ui_pwd_hits 含 cvv 提示残留金融凭据串，但无实测覆盖层/密码 UI，不能升级为 mobile_banking_overlay
<!-- CLAUDE_AUDIT_END -->

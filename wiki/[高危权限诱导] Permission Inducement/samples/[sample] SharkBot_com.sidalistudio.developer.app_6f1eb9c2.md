---
sha256: 6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1
family: "SharkBot"
package: "com.sidalistudio.developer.app"
app_name: "Phone AID, Cleaner, Booster"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2022-11-24 08:03:31"
analyzed_at: 2026-12-03
---

# [样本剖析] SharkBot / com.sidalistudio.developer.app（`6f1eb9c21b02`）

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

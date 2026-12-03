---
sha256: 72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e
family: "SharkBot"
package: "com.ltdevelopergroups.litecleaner.m"
app_name: "LiteCleaner M"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2022-11-24 08:03:23"
analyzed_at: 2026-12-03
---

# [样本剖析] SharkBot / com.ltdevelopergroups.litecleaner.m（`72512e7de809`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e/](https://bazaar.abuse.ch/sample/72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e/)
- **基础元数据**：文件名 `SharkBot (14).apk` | 体积 `15,652,680` B | 标签 `apk, SharkBot, signed` | 首次捕获 `2022-11-24 08:03:23`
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
- `com.ltdevelopergroups.litecleaner.m.screen.splash.SplashActivity`
- `com.ltdevelopergroups.litecleaner.m.screen.appManager.AppManagerActivity`
- `com.ltdevelopergroups.litecleaner.m.screen.antivirus.ScanAppInstallActivityOk`
- `com.security.applock.ui.guildPermission.GuildPermissionActivity`
- `com.google.android.gms.ads.AdActivity`
- `com.ltdevelopergroups.litecleaner.m.screen.main.MainActivity`
- `com.ltdevelopergroups.litecleaner.m.screen.notDissturb.NotDissturbActivity`
- `com.ltdevelopergroups.litecleaner.m.screen.cleanNotification.NotificationCleanSettingActivity`
- `com.security.applock.ui.forgotpassword.ForgotPasswordActivity`
- `com.ltdevelopergroups.litecleaner.m.lock.activities.lock.GestureCreateLockActivity`
- `com.testapp.duplicatefileremover.ResultActivity`
- `com.ltdevelopergroups.litecleaner.m.screen.setting.SettingActivity`

### Services（前 10 个）
- `com.security.applock.service.KeepLiveService`
- `com.security.applock.service.jobScheduler.JobSchedulerService`
- `com.google.android.gms.ads.AdService`
- `androidx.work.impl.foreground.SystemForegroundService`
- `com.ltdevelopergroups.litecleaner.m.lock.services.LockService`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`
- `com.ltdevelopergroups.litecleaner.m.service.NotificationListener`
- `androidx.work.impl.background.systemjob.SystemJobService`
- `androidx.room.MultiInstanceInvalidationService`
- `com.ltdevelopergroups.litecleaner.m.service.ServiceManager`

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
- 后续深度分析建议：可将该解压样本 `72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

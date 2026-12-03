---
sha256: 71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497
family: "SharkBot"
package: "com.pagnotto28.sellsourcecode.alpha"
app_name: "Alfa Antivirus, Cleaner"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2022-11-24 09:52:46"
analyzed_at: 2026-12-03
---

# [样本剖析] SharkBot / com.pagnotto28.sellsourcecode.alpha（`71c78101f779`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497/](https://bazaar.abuse.ch/sample/71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497/)
- **基础元数据**：文件名 `com.pagnotto28.sellsourcecode.alpha-5-apktada.com.apk` | 体积 `14,243,578` B | 标签 `apk, sharkbot` | 首次捕获 `2022-11-24 09:52:46`
- **包结构与壳层特征**：应用名 `Alfa Antivirus, Cleaner` | `minSdk=26` / `targetSdk=30` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 32 项权限）
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`True`
- **无障碍 XML 配置文件**：`res/xml/accessibility_service_config.xml`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.pagnotto28.sellsourcecode.alpha.screen.smartCharger.SmartChargerBoostActivity`
- `com.security.applock.ui.password.PasswordActivity`
- `com.security.applock.ui.guildPermission.GuildPermissionActivity`
- `com.security.applock.ui.forgotpassword.ForgotPasswordActivity`
- `com.pagnotto28.sellsourcecode.alpha.screen.splash.SplashActivity`
- `com.testapp.duplicatefileremover.NoFileActiviy`
- `com.pagnotto28.sellsourcecode.alpha.screen.main.MainActivity`
- `com.testapp.duplicatefileremover.DuplicateActivity`
- `com.pagnotto28.sellsourcecode.alpha.screen.setting.SettingActivity`
- `com.testapp.duplicatefileremover.SettingActivity`
- `com.pagnotto28.sellsourcecode.alpha.screen.phoneboost.PhoneBoostActivity`
- `com.testapp.duplicatefileremover.MainActivity`

### Services（前 10 个）
- `androidx.work.impl.background.systemalarm.SystemAlarmService`
- `androidx.work.impl.background.systemjob.SystemJobService`
- `androidx.room.MultiInstanceInvalidationService`
- `com.security.applock.service.jobScheduler.JobSchedulerService`
- `androidx.work.impl.foreground.SystemForegroundService`
- `com.pagnotto28.sellsourcecode.alpha.service.ForceStopAccessibility`
- `com.pagnotto28.sellsourcecode.alpha.api.NotificationListener`
- `com.pagnotto28.sellsourcecode.alpha.lock.services.LoadAppListService`
- `com.pagnotto28.sellsourcecode.alpha.service.ServiceManager`
- `com.security.applock.service.AntiTheftService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://statscodicefiscale.xyz/stats/`
- `https://github.com/ReactiveX/RxJava/wiki/Error-Handling`
- `https://github.com/ReactiveX/RxJava/wiki/What`
- `https://github.com/vinc3m1`
- `https://github.com/vinc3m1/RoundedImageView`
- `https://github.com/vinc3m1/RoundedImageView.git`
- `https://linkyourpage.com`
- `https://play.google.com/store/apps/developer?id=your`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, cvv, otp, seed, install, overlay, chrome, security, verify, bank`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

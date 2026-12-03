---
sha256: fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c
family: "UnknownFamily"
package: "com.veloxapp.speedcore"
app_name: "Safe Russia"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-12-02 02:27:50"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / com.veloxapp.speedcore（`fc9960917291`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c/](https://bazaar.abuse.ch/sample/fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c/)
- **基础元数据**：文件名 `Safe_Russia_stage2_fc996091.apk` | 体积 `7,762,122` B | 标签 `apk, CraxsRAT, SafeRussia, signed, stage2, unpacked` | 首次捕获 `2026-12-02 02:27:50`
- **包结构与壳层特征**：应用名 `Safe Russia` | `minSdk=29` / `targetSdk=35` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 36 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.RECORD_AUDIO`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.veloxapp.speedcore.Ur9VExkJIy`
- `com.veloxapp.speedcore.BhGntuUBEV`
- `com.veloxapp.speedcore.IkfOhvGVM5`
- `com.veloxapp.speedcore.web.UmscbmLWWQ`
- `com.veloxapp.speedcore.MdG5idv1bQ`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.veloxapp.speedcore.L6l2mhfOfi`
- `com.veloxapp.speedcore.TzH3K4FOTV`
- `com.veloxapp.speedcore.EgNZGjkU9O`
- `com.veloxapp.speedcore.Slqx6L6aud`

### Services（前 10 个）
- `androidx.work.impl.foreground.SystemForegroundService`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`
- `com.veloxapp.speedcore.qpZtIrydsou_a_d_bZjZZQ7BVtPA.M0wGNDBOFp`
- `androidx.work.impl.background.systemjob.SystemJobService`
- `com.veloxapp.speedcore.persistent.NAGBpBnYr1`
- `com.veloxapp.speedcore.YIXjYeUTtu`
- `com.veloxapp.speedcore.ZBUncPVNia`
- `com.veloxapp.speedcore.Z3AtKn05wO`
- `androidx.room.MultiInstanceInvalidationService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://api.ipify.org?format=text`
- `https://api.telegram.org/botBot`
- `https://developer.android.com/training/articles/direct-boot`
- `https://ipinfo.io/`
- `https://play.google.com/store/apps/details?id=`
- `https://www.conflictly.app/`
- `https://www.google.com`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, 密码, pin, otp, usdt, seed, install, overlay, chrome, security, verify, bank`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

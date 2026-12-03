---
sha256: 14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505
family: "Vultur"
package: "com.wsandroid.suite"
app_name: "McAfee Security"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024-07-09 07:44:55"
analyzed_at: 2026-12-03
---

# [样本剖析] Vultur / com.wsandroid.suite（`14f8c7b4b5cc`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505/](https://bazaar.abuse.ch/sample/14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505/)
- **基础元数据**：文件名 `MyVIP_Protect_052024.apk` | 体积 `60,125,339` B | 标签 `apk, signed, vultur` | 首次捕获 `2024-07-09 07:44:55`
- **包结构与壳层特征**：应用名 `McAfee Security` | `minSdk=24` / `targetSdk=30` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 23 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.android.mcafee.ui.framework.BaseActivity`
- `com.android.billingclient.api.ProxyBillingActivity`
- `com.mcafee.vpn_sdk.PermissionActivity`
- `evo.shortener.specific.CrashActivity`
- `com.tunnelbear.sdk.view.VpnPermissionActivity`
- `com.mcafee.sb.view.SafeBrowsingSetup`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.moengage.pushbase.activities.PushTracker`
- `com.moengage.pushbase.activities.PushClickDialogTracker`
- `com.moengage.integrationverifier.internal.IntegrationVerificationActivity`

### Services（前 10 个）
- `com.google.firebase.messaging.FirebaseMessagingService`
- `com.google.android.datatransport.runtime.scheduling.jobscheduling.JobInfoSchedulerService`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`
- `androidx.work.impl.background.systemjob.SystemJobService`
- `androidx.work.impl.foreground.SystemForegroundService`
- `com.tunnelbear.vpn.PolarVpnService`
- `com.tunnelbear.vpn.VpnRemoteService`
- `com.mcafee.pps.messaging.GoogleFCMMessageReceiver`
- `androidx.room.MultiInstanceInvalidationService`
- `com.moengage.rtt.internal.RttIntentService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://localhost/`
- `http://play.google.com/store/apps/details?id=`
- `http://shgw.router:8080/`
- `http://supportcontact.mcafee.com/guide-me/index.html?t=K`
- `http://wifiprotectcheck.mcafee.com/auth.html`
- `http://www.google.com`
- `http://xmlpull.org/v1/doc/features.html`
- `https://%s/%s/%s`
- `https://%sadrevenue.%s/api/v`
- `https://%sapp.%s`
- `https://%sars.%s/api/v1/android/validate_subscription`
- `https://%sattr.%s/api/v`
- `https://%sconversions.%s/api/v`
- `https://%sdlsdk.%s/v1.0/android/`
- `https://%sgcdsdk.%s/install_data/v4.0/`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, 更新, password, pin, cvv, otp, wallet, seed, install, overlay, chrome, security, verify, bank, loan, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

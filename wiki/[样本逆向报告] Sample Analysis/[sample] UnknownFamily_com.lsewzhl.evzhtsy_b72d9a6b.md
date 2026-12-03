---
sha256: b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875
family: "UnknownFamily"
package: "com.lsewzhl.evzhtsy"
app_name: "Digital Pension"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024-05-29 08:48:18"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / com.lsewzhl.evzhtsy（`b72d9a6bd2c3`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875/](https://bazaar.abuse.ch/sample/b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875/)
- **基础元数据**：文件名 `b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.apk` | 体积 `45,319,043` B | 标签 `apk, GoldPickaxe, signed` | 首次捕获 `2024-05-29 08:48:18`
- **包结构与壳层特征**：应用名 `Digital Pension` | `minSdk=26` / `targetSdk=32` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 16 项权限）
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.ojbk.mookno.activity.ApplyAuthActivity`
- `com.ojbk.mookno.activity.WebViewActivity`
- `com.ojbk.mookno.activity.ActivationActivity`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.ojbk.mookno.activity.PwdActivity`
- `com.ojbk.mookno.activity.LoginActivity`
- `com.ojbk.mookno.activity.FaceActivity`
- `com.ojbk.mookno.activity.MainActivity`
- `com.ojbk.mookno.activity.IDCardActivity`

### Services（前 10 个）
- `com.ojbk.mookno.service.HelpService`
- `com.ojbk.mookno.service.TaskService`
- `androidx.camera.core.impl.MetadataHolderService`
- `com.ojbk.mookno.service.OssService`
- `com.google.android.datatransport.runtime.backends.TransportBackendDiscovery`
- `com.google.android.datatransport.runtime.scheduling.jobscheduling.JobInfoSchedulerService`
- `com.google.mlkit.common.internal.MlKitComponentDiscoveryService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`服务, update, 更新, password, 密码, pin, cvv, otp, install, loan`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---
sha256: bd8d876a63c55a252a600f565c9ccc0f9d2375a0a341b84f5821b07d85f111de
family: "UnknownFamily"
package: "com.weweerfssarky"
app_name: "TelegramFix"
track: 金融欺诈
source: MalwareBazaar
first_seen: "2026-04-23 17:12:26"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / com.weweerfssarky（`bd8d876a63c5`）

- **主归属赛道**：金融欺诈
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/bd8d876a63c55a252a600f565c9ccc0f9d2375a0a341b84f5821b07d85f111de/](https://bazaar.abuse.ch/sample/bd8d876a63c55a252a600f565c9ccc0f9d2375a0a341b84f5821b07d85f111de/)
- **基础元数据**：文件名 `TelegramFix.apk` | 体积 `3,119,597` B | 标签 `android, apk, banker, mamont, signed` | 首次捕获 `2026-04-23 17:12:26`
- **包结构与壳层特征**：应用名 `TelegramFix` | `minSdk=24` / `targetSdk=36` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 16 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.weweerfssarky.eyqjvdb29.Vkpsib1Activity`
- `com.weweerfssarky.eyqjvdb29.Tzwpmc2Activity`
- `com.weweerfssarky.xscfqc2.Muknnc2Activity`
- `com.weweerfssarky.SmsActivity`
- `com.weweerfssarky.MainActivity`
- `com.weweerfssarky.udwwza0.Tngvxa0Activity`
- `com.weweerfssarky.udwwza0.Rcohfb1Activity`
- `com.weweerfssarky.udwwza0.Tftecc2Activity`
- `com.weweerfssarky.wujulb1.Opfrca0Activity`
- `com.weweerfssarky.wujulb1.Fmikib1Activity`
- `com.weweerfssarky.wujulb1.Aunvac2Activity`
- `com.weweerfssarky.xscfqc2.Sdiwka0Activity`

### Services（前 10 个）
- `com.weweerfssarky.HeadlessSmsSendService`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`
- `androidx.work.impl.background.systemjob.SystemJobService`
- `androidx.work.impl.foreground.SystemForegroundService`
- `androidx.room.MultiInstanceInvalidationService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`无`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `bd8d876a63c55a252a600f565c9ccc0f9d2375a0a341b84f5821b07d85f111de.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

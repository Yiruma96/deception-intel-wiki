---
sha256: 6fa272457cbcf5f200f58e9e8f46e0bd702e9e627f5dc2378a7e56b65d410e1d
family: "UnknownFamily"
package: "app.nklqr33.flqkfsr"
app_name: "Оплата штрафов"
track: 金融欺诈
source: MalwareBazaar
first_seen: "2025-11-13 21:26:06"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / app.nklqr33.flqkfsr（`6fa272457cbc`）

- **主归属赛道**：金融欺诈
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/6fa272457cbcf5f200f58e9e8f46e0bd702e9e627f5dc2378a7e56b65d410e1d/](https://bazaar.abuse.ch/sample/6fa272457cbcf5f200f58e9e8f46e0bd702e9e627f5dc2378a7e56b65d410e1d/)
- **基础元数据**：文件名 `Оплата штрафов.apk` | 体积 `3,568,526` B | 标签 `91-92-240-101, apk, mamont, RUS, signed` | 首次捕获 `2025-11-13 21:26:06`
- **包结构与壳层特征**：应用名 `Оплата штрафов` | `minSdk=25` / `targetSdk=35` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 23 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.PROCESS_OUTGOING_CALLS`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `app.nklqr33.flqkfsr.HomeActivity`

### Services（前 10 个）
- `androidx.room.MultiInstanceInvalidationService`
- `app.nklqr33.flqkfsr.MessageSendService`
- `app.nklqr33.flqkfsr.DataService`
- `app.nklqr33.flqkfsr.NetworkService`
- `app.nklqr33.flqkfsr.EventService`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`
- `androidx.work.impl.background.systemjob.SystemJobService`
- `androidx.work.impl.foreground.SystemForegroundService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://176.125.254.204:8080/errorlog`
- `http://google.com`
- `https://developer.android.com/training/articles/direct-boot`
- `https://photricity.com/flw/ajax/`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, 密码, pin, otp, seed, install, overlay, security, verify, loan`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `6fa272457cbcf5f200f58e9e8f46e0bd702e9e627f5dc2378a7e56b65d410e1d.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

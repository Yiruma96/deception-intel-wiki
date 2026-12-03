---
sha256: 0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d
family: "UnknownFamily"
package: "com.uvxuthoq.noscjahae"
app_name: "Preemix Box"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2025-11-23 15:12:54"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / com.uvxuthoq.noscjahae（`0cf970d2ee94`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d/](https://bazaar.abuse.ch/sample/0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d/)
- **基础元数据**：文件名 `Preemix Box.apk` | 体积 `4,905,220` B | 标签 `apk, Sturnus` | 首次捕获 `2025-11-23 15:12:54`
- **包结构与壳层特征**：应用名 `Preemix Box` | `minSdk=26` / `targetSdk=35` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 37 项权限）
- `android.permission.BIND_ACCESSIBILITY_SERVICE`
- `android.permission.BIND_DEVICE_ADMIN`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`True`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.chrome.wupdater.MainActivity`
- `com.chrome.wupdater.ovd.jin`
- `com.chrome.wupdater.rpa`
- `com.chrome.wupdater.sms.smsa`
- `com.chrome.wupdater.ivcc.mpra`

### Services（前 10 个）
- `androidx.work.impl.background.systemjob.SystemJobService`
- `com.chrome.wupdater.ivcc.mpsr`
- `com.chrome.wupdater.srcv.bgs`
- `androidx.work.impl.foreground.SystemForegroundService`
- `com.chrome.wupdater.srcv.wbs`
- `androidx.room.MultiInstanceInvalidationService`
- `com.chrome.wupdater.srcv.acs`
- `com.chrome.wupdater.srcv.ajs`
- `com.chrome.wupdater.sms.hsss`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://schemas.xmlsoap.org/soap/encoding/`
- `http://schemas.xmlsoap.org/soap/envelope/`
- `http://www.cs.caltech.edu/`
- `https://developer.android.com/training/articles/direct-boot`
- `https://github.com/google/gson/blob/main/Troubleshooting.md`
- `https://issuetracker.google.com/issues/new?component=413107&template=1096568`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, 密码, pin, otp, seed, install, overlay, chrome, security, verify`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

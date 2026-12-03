---
sha256: 00d35cf5af2431179b24002b3a4c7fb115380ebda496d78849bf3d10055d8a88
family: "UnknownFamily"
package: "zRFxj.ieubP.lWZzwlluca"
app_name: "ID Austria"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024-05-03 07:46:12"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / zRFxj.ieubP.lWZzwlluca（`00d35cf5af24`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/00d35cf5af2431179b24002b3a4c7fb115380ebda496d78849bf3d10055d8a88/](https://bazaar.abuse.ch/sample/00d35cf5af2431179b24002b3a4c7fb115380ebda496d78849bf3d10055d8a88/)
- **基础元数据**：文件名 `00d35cf5af2431179b24002b3a4c7fb115380ebda496d78849bf3d10055d8a88.apk` | 体积 `3,271,915` B | 标签 `apk, Brokewell, signed` | 首次捕获 `2024-05-03 07:46:12`
- **包结构与壳层特征**：应用名 `ID Austria` | `minSdk=26` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 41 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.RECORD_AUDIO`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`res/xml/accessibility_service_config.xml`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.brkwl.upstracking.askLOCKPIN`
- `com.brkwl.upstracking.ScRec`
- `com.brkwl.upstracking.WebvInject`
- `com.brkwl.upstracking.AskerPermit`
- `com.brkwl.upstracking.MainActivity`

### Services（前 10 个）
- `com.brkwl.upstracking.ESTABtrig`
- `com.brkwl.upstracking.ScRecSrvc`
- `com.brkwl.upstracking.FrgSrvc`
- `com.brkwl.upstracking.AccSrvc`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, 密码, pin, otp, usdt, install, overlay, chrome, security, verify, bank, loan`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `00d35cf5af2431179b24002b3a4c7fb115380ebda496d78849bf3d10055d8a88.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

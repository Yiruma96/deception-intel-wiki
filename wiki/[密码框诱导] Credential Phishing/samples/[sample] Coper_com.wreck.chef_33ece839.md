---
sha256: 33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff
family: "Coper"
package: "com.wreck.chef"
app_name: "Chrome"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-02-16 07:07:39"
analyzed_at: 2026-12-03
---

# [样本剖析] Coper / com.wreck.chef（`33ece8395604`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff/](https://bazaar.abuse.ch/sample/33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff/)
- **基础元数据**：文件名 `ChromeGuncelleme.apk` | 体积 `1,589,920` B | 标签 `apk, bankbot, banker, Coper` | 首次捕获 `2026-02-16 07:07:39`
- **包结构与壳层特征**：应用名 `Chrome` | `minSdk=26` / `targetSdk=28` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 33 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.elevator.p045n`
- `com.elevator.p075f`
- `com.elevator.zreuctkootj`
- `com.elevator.p090h`
- `com.elevator.p030x`
- `com.elevator.qwwhvefvya`
- `com.elevator.p041j`
- `com.elevator.ycpsttrsga`
- `com.elevator.tdwjlrqtqhhauqf`
- `com.elevator.p062m`
- `com.elevator.p062p`
- `com.elevator.p078y`

### Services（前 10 个）
- `com.elevator.p064g`
- `com.elevator.p020g`
- `com.elevator.LogSrv`
- `com.elevator.p092o`
- `com.elevator.p054j`
- `com.elevator.p072y`
- `com.elevator.gvnakeccqmfsdqn`
- `com.elevator.danxjuclvds`
- `com.elevator.smbwxmumbvl`
- `com.elevator.p024l`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://gateway.unityads.unity3d.com/v1`
- `https://github.com/REAndroid/APKEditor`
- `https://scar.unityads.unity3d.com/v1/capture-scar-signals`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, install, overlay, chrome, security`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

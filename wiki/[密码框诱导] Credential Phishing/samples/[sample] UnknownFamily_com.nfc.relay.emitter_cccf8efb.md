---
sha256: cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4
family: "UnknownFamily"
package: "com.nfc.relay.emitter"
app_name: "Relay Emitter"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-12-02 06:28:47"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / com.nfc.relay.emitter（`cccf8efb1cdd`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4/](https://bazaar.abuse.ch/sample/cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4/)
- **基础元数据**：文件名 `emitter-alt.apk` | 体积 `29,406` B | 标签 `apk, HCE, HostApduService, NFC-relay, NGate, NL, signed` | 首次捕获 `2026-12-02 06:28:47`
- **包结构与壳层特征**：应用名 `Relay Emitter` | `minSdk=26` / `targetSdk=34` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 8 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.NFC`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.relay.emitter.MainActivity`

### Services（前 10 个）
- `com.relay.emitter.ApduRelayService`
- `com.relay.emitter.RelayForegroundService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`pin, security`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

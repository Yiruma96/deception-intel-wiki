---
sha256: d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792
family: "Ermac"
package: "com.jakedegivuwuwe.yewo"
app_name: "InatBOX"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2025-06-25 09:14:16"
analyzed_at: 2026-12-03
---

# [样本剖析] Ermac / com.jakedegivuwuwe.yewo（`d0279f6afa15`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792/](https://bazaar.abuse.ch/sample/d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792/)
- **基础元数据**：文件名 `inatboxtv15.apk` | 体积 `1,067,277` B | 标签 `apk, Ermac, signed` | 首次捕获 `2025-06-25 09:14:16`
- **包结构与壳层特征**：应用名 `InatBOX` | `minSdk=26` / `targetSdk=30` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 27 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.cisojemopatude.yazi.catozotu.serezupifurizu`
- `com.cisojemopatude.yazi.catozotu.safotehehefu`
- `com.cisojemopatude.yazi.xubetakuzolesa.taze`
- `com.cisojemopatude.yazi.catozotu.zafewo`
- `com.cisojemopatude.yazi.hisuli`
- `com.cisojemopatude.yazi.catozotu.salahezimuyi`
- `com.jakedegivuwuwe.yewo.nepesi`
- `com.cisojemopatude.yazi.cuzeteyore.zarebisexakulo`

### Services（前 10 个）
- `com.cisojemopatude.yazi.nopofoyuwure.pozetinawo`
- `com.cisojemopatude.yazi.nopofoyuwure.hefawijekirumoga`
- `com.cisojemopatude.yazi.xubetakuzolesa.jexibapupi`
- `com.cisojemopatude.yazi.nopofoyuwure.kozoxirohizuge`
- `com.cisojemopatude.yazi.nopofoyuwure.nagodehevazuyi`
- `com.cisojemopatude.yazi.nopofoyuwure.kibo`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, pin, overlay, chrome`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

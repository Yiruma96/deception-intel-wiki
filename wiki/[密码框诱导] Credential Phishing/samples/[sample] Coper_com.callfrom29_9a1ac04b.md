---
sha256: 9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d
family: "Coper"
package: "com.callfrom29"
app_name: "Google Chrome"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-02-03 06:56:36"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9a1ac04b85cc6f35\\9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.zip"
sample_on_disk: true
---

# [样本剖析] Coper / com.callfrom29（`9a1ac04b85cc`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9a1ac04b85cc6f35/9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a1ac04b85cc6f35\9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.apk`)
> - 加密归档包：[9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.zip`，密码 `infected`)

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d/](https://bazaar.abuse.ch/sample/9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d/)
- **基础元数据**：文件名 `faaa4dd_foto_9W` | 体积 `1,176,811` B | 标签 `Coper, signed` | 首次捕获 `2026-02-03 06:56:36`
- **包结构与壳层特征**：应用名 `Google Chrome` | `minSdk=23` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 39 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.callfrom29.p067n`
- `com.callfrom29.p086h`
- `com.callfrom29.p092w`
- `com.callfrom29.NotificationPermAct`
- `com.callfrom29.p032v`
- `com.callfrom29.p059c`
- `com.callfrom29.p098p`
- `com.callfrom29.WebViewActivity`
- `com.callfrom29.p072n`
- `com.callfrom29.p051j`
- `com.callfrom29.p092e`
- `com.callfrom29.p023y`

### Services（前 10 个）
- `com.callfrom29.p072s`
- `com.callfrom29.p094d`
- `com.callfrom29.p020x`
- `com.callfrom29.p043m`
- `com.callfrom29.p082v`
- `com.callfrom29.p016o`
- `com.callfrom29.p096r`
- `com.callfrom29.p010z`
- `com.callfrom29.p015l`
- `com.callfrom29.p014k`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`overlay, chrome`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

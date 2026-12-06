---
sha256: ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2
family: "BTMobRat"
package: "org.phoenix.dashboard"
app_name: "Cine TV"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-12-02 06:34:36"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ebd34996a2cc2c8d\\ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.zip"
sample_on_disk: true
---

# [样本剖析] BTMobRat / org.phoenix.dashboard（`ebd34996a2cc`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ebd34996a2cc2c8d/ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ebd34996a2cc2c8d\ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.apk`)
> - 加密归档包：[ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.zip`，密码 `infected`)

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2/](https://bazaar.abuse.ch/sample/ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2/)
- **基础元数据**：文件名 `CineTv18_BTMOB_stage2_ebd34996a2cc.apk` | 体积 `9,180,578` B | 标签 `apk, Banker, BR, BTMOB, BTMobRat, RAT, signed` | 首次捕获 `2026-12-02 06:34:36`
- **包结构与壳层特征**：应用名 `Cine TV` | `minSdk=14` / `targetSdk=34` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 19 项权限）
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `org.phoenix.dashboard.kernelklrrzzqdnw`
- `org.phoenix.dashboard.xenialoyinutwi`
- `org.phoenix.dashboard.InfoActivityyrat`
- `org.phoenix.dashboard.boulderkfifntq`
- `org.phoenix.dashboard.seasidexjsrwhj`
- `org.phoenix.dashboard.TemplateActivitygyis`
- `org.phoenix.dashboard.Inputeverestsrumccoc`
- `org.phoenix.dashboard.MainActivity`
- `org.phoenix.dashboard.fossilqviytzl`
- `org.phoenix.dashboard.aquariumpvqlzm`
- `org.phoenix.dashboard.tangentjtztwxkm`
- `org.phoenix.dashboard.solaceswmnxlqchz`

### Services（前 10 个）
- `org.phoenix.dashboard.glimmerdkdogdbpfle`
- `org.phoenix.dashboard.festivalfsgfvqx`
- `org.phoenix.dashboard.ArchiveActivityywmo`
- `org.phoenix.dashboard.fountainnaiyhrzwnu`
- `org.phoenix.dashboard.Msss`
- `org.phoenix.dashboard.biscuitdyfhdasboxrx`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`
- `androidx.work.impl.background.systemjob.SystemJobService`
- `androidx.work.impl.foreground.SystemForegroundService`
- `androidx.room.MultiInstanceInvalidationService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, 密码, pin, overlay, security`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

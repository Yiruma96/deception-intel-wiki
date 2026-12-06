---
sha256: 2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743
family: "BTMobRat"
package: "org.dynamic.proxy"
app_name: "Cine TV"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-12-02 06:35:02"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2f45598480bc465f\\2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.zip"
sample_on_disk: true
---

# [样本剖析] BTMobRat / org.dynamic.proxy（`2f45598480bc`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2f45598480bc465f/2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2f45598480bc465f\2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.apk`)
> - 加密归档包：[2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.zip`，密码 `infected`)

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743/](https://bazaar.abuse.ch/sample/2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743/)
- **基础元数据**：文件名 `CineTv23_BTMOB_stage2_2f45598480bc.apk` | 体积 `7,678,349` B | 标签 `apk, banker, BR, BTMob, BtmobRAT, RAT, signed` | 首次捕获 `2026-12-02 06:35:02`
- **包结构与壳层特征**：应用名 `Cine TV` | `minSdk=26` / `targetSdk=35` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 27 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `org.dynamic.proxy.MonitorActivitypyhx`
- `org.dynamic.proxy.Inputquhzteedemivjq`
- `org.dynamic.proxy.twsirjxb`
- `org.dynamic.proxy.ListActivityfyes`
- `org.dynamic.proxy.ToolbarActivitybltr`
- `org.dynamic.proxy.TestActivityqucn`
- `org.dynamic.proxy.quhzteedemivjq`
- `org.dynamic.proxy.peqvoddtl`
- `org.dynamic.proxy.jxaqbqiexjtyqd`
- `org.dynamic.proxy.gtuqdetmzqhhfwpc`
- `org.dynamic.proxy.unlalbluoessel`
- `org.dynamic.proxy.BuilderActivityghpk`

### Services（前 10 个）
- `org.dynamic.proxy.Msss`
- `androidx.room.MultiInstanceInvalidationService`
- `org.dynamic.proxy.oiatqauuhyhzyotx`
- `org.dynamic.proxy.UrlActivityamqu`
- `org.dynamic.proxy.dbdqqmizvxcl`
- `org.dynamic.proxy.xdywbncggkolkr`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`
- `org.dynamic.proxy.DomainBlockerVpnService`
- `org.dynamic.proxy.gkawutexxogydraoha`
- `org.dynamic.proxy.hdzaqysyvwnngdqvt`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, password, 密码, pin, overlay, security`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

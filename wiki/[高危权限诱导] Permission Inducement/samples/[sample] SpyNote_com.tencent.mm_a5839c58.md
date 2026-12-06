---
sha256: a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4
family: "SpyNote"
package: "com.tencent.mm"
app_name: ""
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-11-19 14:26:14"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a5839c587d77a4be\\a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4.zip"
sample_on_disk: true
---

# [样本剖析] SpyNote / com.tencent.mm（`a5839c587d77`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a5839c587d77a4be/a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a5839c587d77a4be\a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4.apk`)
> - 加密归档包：[a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4/](https://bazaar.abuse.ch/sample/a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4/)
- **基础元数据**：文件名 `962d4011e0666996c837efa7d750f217.apk` | 体积 `3,100,035` B | 标签 `apk, signed, Spynote` | 首次捕获 `2026-11-19 14:26:14`
- **包结构与壳层特征**：应用名 `` | `minSdk=16` / `targetSdk=25` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 99 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.NFC`
- `android.permission.PROCESS_OUTGOING_CALLS`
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
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `genoms.filter.mega.Wakeup`
- `com.appser.refermwatershedqhelicopterrargumentslhellfownerksurveysespeechzfreighttfireplaceyiraqiqoccurreda18`
- `genoms.filter.mega.SCRActivity`
- `com.appser.logicmdragisymposiumbkeyboardsxnetworksqbroughtbtrainthereinzmessageychecklistbcharacterizedz19`
- `android.support.dexpro.CopyClip`
- `genoms.filter.mega.NRWOhDmSyyuhe3281`
- `genoms.filter.mega.IEgdaMqI3283`
- `genoms.filter.mega.MnIhJcslC3289`
- `com.system.myapplication.MainActivty`
- `com.system.myapplication.Jvm.LocalFragment`
- `com.appser.fpkintensivefnearestxvirginiaoliableehostedtfathersyspeaklprisoneroinvestigatefcontainereelephante24`
- `com.appser.straightbgettingcpurpleigoogleklonemlowestbordinarygamateurjalbaniafcapertrainedxbreedwrgh17`

### Services（前 10 个）
- `genoms.filter.mega.cSuevkiVJ3290`
- `com.example.reverseshell2.jobScheduler`
- `com.example.reverseshell2.Payloads.videoRecorder`
- `com.appser.vegetablenemissionswobjemonroeamarkedvtitlegcrawfordbexportsosubmissionsarefinancekpcsxasciix33`
- `com.appser.weddingcmetalliccpositionjsimpsonsnpointeddparentalqlionsgairskypesaluminumaevaluatedntrendq22`
- `com.example.reverseshell2.mainService`
- `com.example.reverseshell2.Payloads.audioManager`
- `com.appser.membershipveuropevnoseifeaturedwchiefltahoevtitansasacrificeaendlcombinevkeptbelementaryapreferencew32`
- `com.appser.myworker`
- `genoms.filter.mega.BSRXELBBSihL3285`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, pin, install, overlay`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

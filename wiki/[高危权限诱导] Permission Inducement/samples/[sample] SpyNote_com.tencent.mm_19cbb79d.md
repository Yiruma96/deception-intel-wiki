---
sha256: 19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4
family: "SpyNote"
package: "com.tencent.mm"
app_name: ""
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-11-19 14:26:24"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\19cbb79dabd98b89\\\\19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_accessibility_service", "sms_interception"]
coercion_mechanisms: ["accessibility_permission_abuse", "package_masquerade"]
evasion_techniques: ["package_name_spoofing", "zero_dex_uninspectable"]
solvable_layers: ["SG", "HSDR"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [样本剖析] SpyNote / com.tencent.mm（`19cbb79dabd9`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/19cbb79dabd98b89/19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\19cbb79dabd98b89\19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4.apk`)
> - 加密归档包：[19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4/](https://bazaar.abuse.ch/sample/19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4/)
- **基础元数据**：文件名 `c878f4fd98ccf64775a0b0a6e9f558b0.apk` | 体积 `3,100,520` B | 标签 `apk, signed, Spynote` | 首次捕获 `2026-11-19 14:26:24`
- **包结构与壳层特征**：应用名 `` | `minSdk=16` / `targetSdk=28` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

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
- `genoms.filter.mega.DJRUDJtRR1951`
- `genoms.filter.mega.SCRActivity`
- `genoms.filter.mega.Wakeup`
- `com.appser.logicmdragisymposiumbkeyboardsxnetworksqbroughtbtrainthereinzmessageychecklistbcharacterizedz19`
- `genoms.filter.mega.PiJjWUNHQNhO1943`
- `genoms.filter.mega.esvckhcVx1946`
- `com.appser.activityadm`
- `android.support.dexpro.CopyClip`
- `com.system.myapplication.MainActivty`
- `com.system.myapplication.Godzilla`
- `com.system.myapplication.Jvm.LocalFragment`
- `com.appser.refermwatershedqhelicopterrargumentslhellfownerksurveysespeechzfreighttfireplaceyiraqiqoccurreda18`

### Services（前 10 个）
- `com.appser.vegetablenemissionswobjemonroeamarkedvtitlegcrawfordbexportsosubmissionsarefinancekpcsxasciix33`
- `com.evernote.android.job.gcm.PlatformGcmService`
- `com.appser.myworker`
- `com.appser.weddingcmetalliccpositionjsimpsonsnpointeddparentalqlionsgairskypesaluminumaevaluatedntrendq22`
- `com.appser.missilehdrivesjailsedgarbaffectszfaqsebraceletsxscoringvfeatjreferredworysoftwarecsensitivityc8`
- `com.example.reverseshell2.Payloads.audioManager`
- `com.appser.membershipveuropevnoseifeaturedwchiefltahoevtitansasacrificeaendlcombinevkeptbelementaryapreferencew31`
- `com.system.myapplication.Activities.dcteat`
- `com.evernote.android.job.v21.PlatformJobService`
- `com.evernote.android.job.v14.PlatformAlarmService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, pin, install, overlay`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 仅资源侧 ui_pwd_hits 命中 login 字符串，无 dex 可验证假登录框的实际渲染，SG 证据偏弱。
- **落盘二进制精确校验**：`SHA-256 = 19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//19cbb79dabd98b89//19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4.apk)

**实证复核摘要**：清单层实测确认该 APK 申请无障碍服务绑定与短信读写等敏感权限，与“高危权限诱导”主轨一致；但 dex_count=0 使实际无障碍滥用与假登录界面无法字节验证，判定维持并注明元数据+行为边界。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService，叠加 SYSTEM_ALERT_WINDOW、REQUEST_INSTALL_PACKAGES、READ_SMS/SEND_SMS、QUERY_ALL_PACKAGES 等
- manifest_permissions 覆盖定位、短信、联系人、悬浮窗、后台运行等；实测 714 条目、dex_count=0，仅 META-INF/CERT.RSA 一份签名文件

**自查纠偏记录（较旧版报告修正项）**：
- dex_count=0 且无 so 文件，SpyNote 家族代码特征与壳/打包属性无法从字节确认
- 包名 com.tencent.mm 与 app_name 为空不一致，ui_pwd_hits 仅 login 单串，MD 中的窃密/界面行为描述超出 ground_truth 可证范围
<!-- CLAUDE_AUDIT_END -->

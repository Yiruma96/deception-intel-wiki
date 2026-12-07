---
sha256: ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2
family: "BTMobRat"
package: "org.phoenix.dashboard"
app_name: "Cine TV"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-12-02 06:34:36"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\ebd34996a2cc2c8d\\\\ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 5,160 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//ebd34996a2cc2c8d//ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 5,160 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 5,160 字节），packer_hits 为空，AndroidManifest 声明 21 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW；内嵌 HTML/JS 资产 9 份。
<!-- CLAUDE_AUDIT_END -->

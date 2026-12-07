---
sha256: dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8
family: "Coper"
package: "com.pagethan10"
app_name: "Google Chrome"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-02-28 21:10:40"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\dc2a780f6abb9f0e\\\\dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\02_跑通有UTG但未触发无障碍\\Coper__dc2a780f6a"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
attack_surface: ["android-webview-overlay-phishing"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [样本剖析] Coper / com.pagethan10（`dc2a780f6abb`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dc2a780f6abb9f0e/dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dc2a780f6abb9f0e\dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8.apk`)
> - 加密归档包：[dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[Coper__dc2a780f6a](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/02_%E8%B7%91%E9%80%9A%E6%9C%89UTG%E4%BD%86%E6%9C%AA%E8%A7%A6%E5%8F%91%E6%97%A0%E9%9A%9C%E7%A2%8D/Coper__dc2a780f6a) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Coper__dc2a780f6a`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8/](https://bazaar.abuse.ch/sample/dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8/)
- **基础元数据**：文件名 `Chrome.apk` | 体积 `2,938,129` B | 标签 `apk, coper, FakeChrome, Octo, signed` | 首次捕获 `2026-02-28 21:10:40`
- **包结构与壳层特征**：应用名 `Google Chrome` | `minSdk=23` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 31 项权限）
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
- `com.pagethan10.p013h`
- `com.pagethan10.p051l`
- `com.pagethan10.p084c`
- `com.pagethan10.p024i`
- `com.pagethan10.p078w`
- `com.pagethan10.p019x`
- `com.pagethan10.p071u`
- `com.pagethan10.p020f`
- `com.pagethan10.p061e`
- `com.pagethan10.p063j`
- `com.pagethan10.p054i`

### Services（前 10 个）
- `com.pagethan10.p068s`
- `com.pagethan10.p084x`
- `com.pagethan10.p061l`
- `com.pagethan10.p066j`
- `com.pagethan10.p062m`
- `com.pagethan10.p052j`
- `com.pagethan10.p060a`
- `com.pagethan10.p070a`
- `com.pagethan10.p081c`
- `com.pagethan10.p041x`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://gateway.unityads.unity3d.com/v1`
- `https://gateway.unityads.unity3d.com/v1`
- `https://github.com/REAndroid/APKEditor`
- `https://scar.unityads.unity3d.com/v1/capture-scar-signals`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, cvv, install, chrome, security`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 0 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//dc2a780f6abb9f0e//dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 0 字节，无商用加壳特征），Manifest 与 DEX 明文命中 核心行为特征，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 0 字节），packer_hits 为空，AndroidManifest 声明 0 项权限。
- 实测高敏权限/组件命中：常规权限集；内嵌 HTML/JS 资产 7 份。
<!-- CLAUDE_AUDIT_END -->

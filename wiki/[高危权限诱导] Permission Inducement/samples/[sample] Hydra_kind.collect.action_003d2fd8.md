---
sha256: 003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982
family: "Hydra"
package: "kind.collect.action"
app_name: "HD Video Player"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024-07-19 11:52:15"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\003d2fd8ef8fc9d4\\\\003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Hydra__003d2fd8ef"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [样本剖析] Hydra / kind.collect.action（`003d2fd8ef8f`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/003d2fd8ef8fc9d4/003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\003d2fd8ef8fc9d4\003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.apk`)
> - 加密归档包：[003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[Hydra__003d2fd8ef](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Hydra__003d2fd8ef) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hydra__003d2fd8ef`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982/](https://bazaar.abuse.ch/sample/003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982/)
- **基础元数据**：文件名 `49251_Video_Player.apk` | 体积 `4,817,489` B | 标签 `apk, bankbot, banker, dropper, hqwar, Hydra, signed` | 首次捕获 `2024-07-19 11:52:15`
- **包结构与壳层特征**：应用名 `HD Video Player` | `minSdk=19` / `targetSdk=24` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 19 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`True`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `deal.average.off.UTmEgQzJwZlKnNoIdMcUxBm`
- `deal.average.off.SCaSdTfQfQoPrJsHiEgApKeSyTsOhBrKuXdCoHzYsOy`
- `deal.average.off.EXcAwEsRyXxHgJlEh`
- `deal.average.off.GMtYaKrEzHcAnAmLdRmQz`
- `deal.average.off.DFeQpIiBzQnBhCsZiOrWpOkQpHkRxCsRoItXeCjNnRjNaNdEtXhRlYd`
- `deal.average.off.NOuKfFoGeZcGi`
- `deal.average.off.BElEeCpTmBdEwAp`
- `deal.average.off.core.injects_core.Screen`
- `deal.average.off.DCyUbKeQwSyDqSbUrLkMgMdOgNuRiIuUpPwPiDkPtYdUiOpDnHoOwKt`
- `deal.average.off.bot.sms.ComposeSmsActivity`
- `deal.average.off.UJnQnLpBlWtJzFkWyGfBeCcCfBtNtErAePdNjMmOmBcJkHlTiCr`
- `deal.average.off.FAyJlNiRmQtCqMuTiXoJzIrFqZxDiZgQbSd`

### Services（前 10 个）
- `deal.average.off.core.PeriodicJobService`
- `deal.average.off.bot.components.injects.system.InjAccessibilityService`
- `deal.average.off.bot.sms.HeadlessSmsSendService`
- `deal.average.off.core.injects_core.Worker`
- `deal.average.off.bot.components.socks5.Socks5ProxyService`
- `deal.average.off.bot.components.screencast.ScreencastService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, otp, seed, install, overlay, security, verify, loan, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 3,405,724 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//003d2fd8ef8fc9d4//003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 3,405,724 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 3,405,724 字节），packer_hits 为空，AndroidManifest 声明 24 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES, SEND_SMS, SYSTEM_ALERT_WINDOW；内嵌 HTML/JS 资产 15 份。
<!-- CLAUDE_AUDIT_END -->

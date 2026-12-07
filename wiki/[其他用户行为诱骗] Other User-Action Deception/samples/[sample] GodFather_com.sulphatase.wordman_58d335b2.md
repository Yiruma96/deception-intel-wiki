---
sha256: 58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3
family: "GodFather"
package: "com.sulphatase.wordman"
app_name: "Müzik İndir"
track: 其他用户行为诱骗
source: MalwareBazaar
first_seen: "2025-02-26 03:01:08"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\58d335b2fd86126a\\\\58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\02_跑通有UTG但未触发无障碍\\GodFather__58d335b2fd"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_package_install", "stage2_dropper"]
coercion_mechanisms: ["lure_app_disguise", "stage2_sideload_install"]
evasion_techniques: ["minimal_permission_footprint", "obfuscated_cert_alias"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [样本剖析] GodFather / com.sulphatase.wordman（`58d335b2fd86`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/58d335b2fd86126a/58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\58d335b2fd86126a\58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk`)
> - 加密归档包：[58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[GodFather__58d335b2fd](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/02_%E8%B7%91%E9%80%9A%E6%9C%89UTG%E4%BD%86%E6%9C%AA%E8%A7%A6%E5%8F%91%E6%97%A0%E9%9A%9C%E7%A2%8D/GodFather__58d335b2fd) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GodFather__58d335b2fd`)

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3/](https://bazaar.abuse.ch/sample/58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3/)
- **基础元数据**：文件名 `58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk` | 体积 `4,857,283` B | 标签 `apk, GodFather, signed` | 首次捕获 `2025-02-26 03:01:08`
- **包结构与壳层特征**：应用名 `Müzik İndir` | `minSdk=26` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 2 项权限）
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.sulphatase.wordman.nocuously`
- `com.sulphatase.wordman.facecentered`
- `com.sulphatase.wordman.goldcrest`

### Services（前 10 个）
- 无

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, otp, install, overlay, security, verify`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本无 UI 密码框、无覆盖层，也不含 BIND_ACCESSIBILITY_SERVICE/AccessibilityService，仅为低权限投递器，因此不包含 SG 诱骗面。
- **落盘二进制精确校验**：`SHA-256 = 58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//58d335b2fd86126a//58d335b2fd86126ab18cfbecd117c7700d154a2473cc1bdd507c0f57fa7052e3.apk)

**实证复核摘要**：该样本是一个没有无障碍服务、也没有联网权限的低权限投递器：缺少 UI 密码框与覆盖层证据，不满足密码框诱导子轨的诱骗面，应按静默窃密/投递器子轨重新归类（静态边界：清单和体积结构）。

**本地磁盘实测证据锚点**：
- 仅声明 ACCESS_COARSE/FINE_LOCATION、QUERY_ALL_PACKAGES、REQUEST_INSTALL_PACKAGES 四项权限；无 INTERNET，也无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService（无障碍面仅剩 AccessibilityNodeInfo 类引用）
- 单 dex 约 877,700 字节、无 so 库与 HTML 资产；APK 体积 4,857,283 字节，约 3.9 MB 差异指向未列明内嵌资产；证书 META-INF/TUBERCUL.RSA 呈混淆别名

**自查纠偏记录（较旧版报告修正项）**：
- 样本被归入密码框诱导，但实测没有 UI 密码框与覆盖层：无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService、无 INTERNET/SYSTEM_ALERT_WINDOW，仅 password/login 字符串命中（CRED_NO_OVERLAY）
- APK 为 4,857,283 字节，而单 dex 仅 877,700 字节且无 so 库，约 3.9 MB 未列明资产与内嵌 stage2 投递推断一致
- MD 缺 attack_surface/coercion/evasion/solvable_layers 等分类字段
<!-- CLAUDE_AUDIT_END -->

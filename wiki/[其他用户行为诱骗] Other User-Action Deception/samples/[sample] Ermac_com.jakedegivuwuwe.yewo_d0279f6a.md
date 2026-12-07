---
sha256: d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792
family: "Ermac"
package: "com.jakedegivuwuwe.yewo"
app_name: "InatBOX"
track: 其他用户行为诱骗
source: MalwareBazaar
first_seen: "2025-06-25 09:14:16"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\d0279f6afa15e292\\\\d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["accessibility_service", "sms_interception"]
coercion_mechanisms: ["overlay_window", "device_admin"]
evasion_techniques: ["npmanager_packing", "third_party_repack_signing"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [样本剖析] Ermac / com.jakedegivuwuwe.yewo（`d0279f6afa15`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d0279f6afa15e292/d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d0279f6afa15e292\d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.apk`)
> - 加密归档包：[d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.zip`，密码 `infected`)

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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该 APK 经 npmanager 加固，且 ui_pwd_hits 为空、html_assets 为空；因此没有可验证的 SG 语义特征，不得盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//d0279f6afa15e292//d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.apk)

**实证复核摘要**：该 APK 同时申请无障碍服务、设备管理员、悬浮窗与短信读写权限，签名与加壳指纹指向 NPManager 第三方重打包；但在静态边界内未检出任何 UI 密码框或银行覆盖层资产，因此按实测证据从“密码框诱导”重分为静默窃密/投递子轨，行为结论受加固边界限制。

**本地磁盘实测证据锚点**：
- 清单含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN 及 READ_SMS/RECEIVE_SMS/SEND_SMS 权限群，具备三类高危能力：无障碍、悬浮窗覆盖、短信窃取。
- APK 仅一个 classes.dex，签名文件为 META-INF/APKEASYT.RSA，packer_hits 为 npmanager，符合第三方重打包与加壳特征。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将样本归入 Ermac 的密码框诱导轨道，但实测 html_assets 与 ui_pwd_hits 均为空，因此没有任何假密码框或银行覆盖层的静态证据
- 该 APK 被 npmanager 加固并标记 PACKED_OR_ZERO_DEX，因此 dex 行为无法完整验证，只能基于清单权限与签名特征作边界判断
<!-- CLAUDE_AUDIT_END -->

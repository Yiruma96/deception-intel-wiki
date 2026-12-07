---
sha256: feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2
family: "UnknownFamily"
package: "tzrat_stageB_b.apk"
app_name: ""
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-12-03 06:15:57"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\feaa6fc6fffee78c\\\\feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] TZRat天泽远控与RatHat无障碍自配对无线调试ADB.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] TZRat天泽远控与RatHat无障碍自配对无线调试ADB.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [样本剖析] UnknownFamily / tzrat_stageB_b.apk（`feaa6fc6fffe`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/feaa6fc6fffee78c/feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\feaa6fc6fffee78c\feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.apk`)
> - 加密归档包：[feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2/](https://bazaar.abuse.ch/sample/feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2/)
- **基础元数据**：文件名 `tzrat_stageB_b.apk` | 体积 `4,545,331` B | 标签 `signed` | 首次捕获 `2026-12-03 06:15:57`
- **包结构与壳层特征**：应用名 `` | `minSdk=` / `targetSdk=` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 0 项权限）
- 未检出清单级高危权限（可能为壳层动态加载或非标准包）

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- 无

### Services（前 10 个）
- 无

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`无`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（16 DEX, 19,772,447 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//feaa6fc6fffee78c//feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（16 个 DEX 共 19,772,447 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 16 个未加壳 DEX（总计 19,772,447 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->

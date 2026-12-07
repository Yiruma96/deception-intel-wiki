---
sha256: 5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738
family: "CraxsRAT"
package: "com.uisy.cache.installertest"
app_name: "Safe Rusѕіа"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-07-03 17:35:06"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\5f94e59c132a7ed0\\\\5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android-apk", "rat-payload"]
coercion_mechanisms: ["brand-impersonation"]
evasion_techniques: ["zip-strong-encryption"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [样本剖析] CraxsRAT / com.uisy.cache.installertest（`5f94e59c132a`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5f94e59c132a7ed0/5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5f94e59c132a7ed0\5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738.apk`)
> - 加密归档包：[5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738/](https://bazaar.abuse.ch/sample/5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738/)
- **基础元数据**：文件名 `Safe_Russia.apk` | 体积 `6,750,966` B | 标签 `android, apk, banker, CraxsRAT, dropper, RAT, SafeRussia, signed` | 首次捕获 `2026-07-03 17:35:06`
- **包结构与壳层特征**：应用名 `Safe Rusѕіа` | `minSdk=24` / `targetSdk=36` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 2 项权限）
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.uisy.cache.installertest.MainActivity`

### Services（前 10 个）
- `com.uisy.cache.installertest.update.MyVpnService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`无`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该 APK 压缩包带有强加密标记（flag bit 6），因此静态分析无法展开 Manifest 与 dex 文件，也没有任何密码框 UI 的证据，所以 SG（语义守卫）层不适用。
- **落盘二进制精确校验**：`SHA-256 = 5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//5f94e59c132a7ed0//5f94e59c132a7ed0e35b60146d973a728ab9f390c8291f9547cee26c56427738.apk)

**实证复核摘要**：该样本为强加密 APK，静态仅能确认单 dex 与库文件结构，无法核实无障碍权限、C2 或 UI 诱导面；在缺少 a11y 实测命中时，应按 android_zero_a11y_dropper 子轨重标，分析深度止于静态元数据边界。

**本地磁盘实测证据锚点**：
- APK 共 107 个条目，仅含 1 个 classes.dex 与 4 个 androidx graphics-path 原生库，解析时报 strong encryption (flag bit 6)，Manifest 与 dex 内容静态不可读
- 签名文件为 META-INF/BPONI_AP.RSA；除加密标记外，无任何权限、URL 或 UI 字符串被固化为实测事实

**自查纠偏记录（较旧版报告修正项）**：
- 批次将样本归入[高危权限诱导]，但 ground_truth 未给出 a11y_and_perm_hits，且批次 flag 为 PERM_NO_A11Y，因此应按零无障碍权限的子轨重标
- ground_truth 缺失 total_dex_bytes、packer_hits、a11y_and_perm_hits 字段，MD 中的权限与家族结论无法逐字节复核
<!-- CLAUDE_AUDIT_END -->

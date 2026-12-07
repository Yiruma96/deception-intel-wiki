---
sha256: 9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d
family: "Coper"
package: "com.callfrom29"
app_name: "Google Chrome"
track: 其他用户行为诱骗
source: MalwareBazaar
first_seen: "2026-02-03 06:56:36"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\9a1ac04b85cc6f35\\\\9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_banking_trojan", "native_packed_payload"]
coercion_mechanisms: ["unverified_lure_ui", "packer_gated_behavior"]
evasion_techniques: ["native_lib_shell", "unsupported_dex_compression"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [样本剖析] Coper / com.callfrom29（`9a1ac04b85cc`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9a1ac04b85cc6f35/9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a1ac04b85cc6f35\9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.apk`)
> - 加密归档包：[9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.zip`，密码 `infected`)

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d/](https://bazaar.abuse.ch/sample/9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d/)
- **基础元数据**：文件名 `faaa4dd_foto_9W` | 体积 `1,176,811` B | 标签 `Coper, signed` | 首次捕获 `2026-02-03 06:56:36`
- **包结构与壳层特征**：应用名 `Google Chrome` | `minSdk=23` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 39 项权限）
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
- `com.callfrom29.p067n`
- `com.callfrom29.p086h`
- `com.callfrom29.p092w`
- `com.callfrom29.NotificationPermAct`
- `com.callfrom29.p032v`
- `com.callfrom29.p059c`
- `com.callfrom29.p098p`
- `com.callfrom29.WebViewActivity`
- `com.callfrom29.p072n`
- `com.callfrom29.p051j`
- `com.callfrom29.p092e`
- `com.callfrom29.p023y`

### Services（前 10 个）
- `com.callfrom29.p072s`
- `com.callfrom29.p094d`
- `com.callfrom29.p020x`
- `com.callfrom29.p043m`
- `com.callfrom29.p082v`
- `com.callfrom29.p016o`
- `com.callfrom29.p096r`
- `com.callfrom29.p010z`
- `com.callfrom29.p015l`
- `com.callfrom29.p014k`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`overlay, chrome`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 无 html 资源，也没有 UI 密码字符串；APK 解压失败，静态侧不存在可供 SG 判定的界面文本
- **落盘二进制精确校验**：`SHA-256 = 9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//9a1ac04b85cc6f35//9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.apk)

**实证复核摘要**：该 APK 呈单 dex 加四 ABI 同名原生库的典型壳载荷结构，静态解析在解压层失败，无任何 UI 密码框或无障碍实测命中。按严苛口径应剥离[密码框诱导]归类，降格为无 UI 密码框的静默投递/窃密子轨，静态结论止于元数据与行为边界。

**本地磁盘实测证据锚点**：
- APK 共 19 个条目，仅含单个 classes.dex 与四 ABI 同名 native 库 libVWtcPbPQU.so，证书为 META-INF/ANDROIDD.RSA，无 html 资源
- apk_parse_error 为 'That compression method is not supported'，解压阶段就失败，无法取得权限/无障碍清单

**自查纠偏记录（较旧版报告修正项）**：
- MD 将样本归入[密码框诱导]，但实测 ui_pwd_hits 与无障碍命中均缺失（带 CRED_NO_OVERLAY 标记）
- APK 在解压层报错，导致权限清单与 dex 行为都无法核验
<!-- CLAUDE_AUDIT_END -->

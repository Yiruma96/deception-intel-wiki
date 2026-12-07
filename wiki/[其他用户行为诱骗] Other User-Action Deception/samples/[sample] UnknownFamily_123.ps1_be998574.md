---
sha256: be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c
family: "UnknownFamily"
package: "123.ps1"
app_name: ""
track: 其他用户行为诱骗
source: MalwareBazaar
first_seen: "2026-08-01 05:56:27"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\be99857449d2856d\\\\be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c.ps1"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c.zip"
sample_on_disk: true
platform: Windows
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
attack_surface: ["uac_bypass_elevation", "staged_payload_download", "local_devtools_automation"]
coercion_mechanisms: ["uac_bypass", "silent_stage2_execution"]
evasion_techniques: ["winhttp_com_beacon", "temp_file_self_cleanup", "defender_aware_retry"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [样本剖析] UnknownFamily / 123.ps1（`be99857449d2`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/be99857449d2856d/be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c.ps1) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\be99857449d2856d\be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c.ps1`)
> - 加密归档包：[be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c/](https://bazaar.abuse.ch/sample/be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c/)
- **基础元数据**：文件名 `123.ps1` | 体积 `55,877` B | 标签 `ps1` | 首次捕获 `2026-08-01 05:56:27`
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
- 后续深度分析建议：可将该解压样本 `be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c.ps1` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该样本为未加密明文 PowerShell，C2 原始 IP、WinHttp COM beacon 与 UAC 绕过选择逻辑均以可读字符串直接存在，静态层可落地高置信规则。
- **落盘二进制精确校验**：`SHA-256 = be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//be99857449d2856d//be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c.ps1)

**实证复核摘要**：本地实测为 55,877 字节明文 PowerShell 载入器（SHA-256 复核一致），头部将 hxxps://213[.]145[.]86[.]112 固化为绝对优先 beacon，经 WinHttp.WinHttpRequest.5.1 COM 请求 /t/pixel[.]gif 记录 stage2_entry 上线，刻意规避 Invoke-WebRequest。脚本注释明文讨论 uac_m1_sc / uac_m2_wsr / uac_m3_fod 三条 UAC 绕过路径，以及提权后 $env[.]TEMP\upd[.]ps1 的下载执行，并在尾部做 GC 与临时脚本清除，属典型权限提升型分阶段投递器。ground_truth 另收录 127[.]0[.]0[.]1 动态端口的 /json/new 请求，提示对本地浏览器 DevTools 端点的自动化调用能力。原 MD 全套 Android 模板与实测平台错配，其“未提取到明文外联 URL”的判断已被字节证据否定，须整体重写而非沿用。

**本地磁盘实测证据锚点**：
- 本地落盘为 55,877 字节明文 PowerShell（magic `$_burl='`），实际 SHA-256 与文件名哈希一致，非加壳/加密态。
- 脚本头部将 hxxps://213[.]145[.]86[.]112 写死为绝对优先 beacon，并以 New-Object -ComObject WinHttp[.]WinHttpRequest[.]5[.]1 向 /t/pixel[.]gif?r=&m=stage2_entry 发起 GET 上线请求。
- 代码注释显式讨论 uac_m1_sc / uac_m2_wsr / uac_m3_fod 三条 UAC 绕过路径及提权后 $env[.]TEMP + '\upd[.]ps1' 的落地执行，尾部执行 GC 回收并删除该临时提权脚本。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 通篇套用 Android 权限/组件模板（minSdk、Activities、无障碍服务），与本地实测明文 PowerShell 平台完全错配。
- 原 MD 称“未直接提取到明文外联 URL”，但 ground_truth 头部即硬编码 hxxps://213[.]145[.]86[.]112，结论被字节证据直接否定。
- 原 MD 的“0 项高危权限”“诱骗语义关键词命中：无”等字段均为非适用模板残留，未反映脚本内 uac_m1_sc/uac_m2_wsr/uac_m3_fod 提权路径。
- family 标为 UnknownFamily、package 标为 123.ps1 属占位值，未做任何 PS1 结构解析，与自动化初筛的 E8-PLATFORM-NONSTANDARD 告警一致。
<!-- CLAUDE_AUDIT_END -->

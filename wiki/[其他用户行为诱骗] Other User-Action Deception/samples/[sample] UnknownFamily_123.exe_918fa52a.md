---
sha256: 918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593
family: "UnknownFamily"
package: "123.exe"
app_name: ""
track: 其他用户行为诱骗
source: MalwareBazaar
first_seen: "2026-08-01 05:53:40"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\918fa52ae45ed60b\\\\918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593.exe"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593.zip"
sample_on_disk: true
platform: Windows
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["windows_pe_execution_surface", "opaque_large_binary"]
coercion_mechanisms: ["unverified_permission_inducement_context"]
evasion_techniques: ["content_opacity_blocks_static_review"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [样本剖析] UnknownFamily / 123.exe（`918fa52ae45e`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593.exe](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/918fa52ae45ed60b/918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593.exe) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\918fa52ae45ed60b\918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593.exe`)
> - 加密归档包：[918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593/](https://bazaar.abuse.ch/sample/918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593/)
- **基础元数据**：文件名 `123.exe` | 体积 `8,113,978` B | 标签 `exe` | 首次捕获 `2026-08-01 05:53:40`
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
- 后续深度分析建议：可将该解压样本 `918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593.exe` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`low`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 仅含 MZ 幻数、体积与 SHA256，未解析节表、导入表或明文字符串，无任何可验证的行为语义，故不纳入 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = 918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//918fa52ae45ed60b//918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593.exe)

**实证复核摘要**：经本地字节核对，仅可确认该样本是大小为 8,113,978 字节的 Windows PE 可执行文件（MZ 头），SHA256 与文件命名一致，未见篡改迹象。现有取证 JSON 未提供节表、导入表、字符串或任何解包产物，因此无法验证其是否具备权限诱导、假提权弹窗或外联行为。原报告以 Android 模板填充的权限、组件与无障碍字段对 PE 样本从结构上就不适用，应予整段删除并重写证据节。在补齐 PE 结构解析与字符串提取前，其欺骗子类只能记为 other，静态层不具备可判性，不应发布任何行为归因结论。

**本地磁盘实测证据锚点**：
- 本地文件真实存在且完整性一致：SHA256=918fa52a…be11c593，体积 8,113,978 字节。
- 文件头魔数为 4d5a9000（MZ），可确证为 Windows PE 可执行体，其余内容在取证层不可见。
- ground_truth 字段仅限 disk_exists/file_name/ext/size/hash/magic，无外联域名、无 IOC、无权限或组件清单可核。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 套用 Android 分析模板（minSdk/targetSdk、Activities/Services、无障碍 XML、Flutter libapp.so、TRC-20 地址）描述一个带 MZ 头的 Windows 可执行文件，这些字段对 PE 样本从结构上就不适用，属于按模板臆造。
- ground_truth 未提供任何解包产物、节表或字符串，MD 中『未直接提取到明文外联 URL』『诱骗语义关键词命中：无』缺乏字节级依据支撑，不能作为阴性结论。
- MD 声称样本位于 unpacked/ 解包目录，但取证 JSON 仅证明磁盘上存在原始 .exe，无任何解包层证据，路径语义与事实不符。
<!-- CLAUDE_AUDIT_END -->

---
title: "Windows 2026-11 RemcosRAT 假更新 greatupdate.hta（IE=EmulateIE8 兼容降级 + VBScript 调隐藏 PowerShell -ec 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "RemcosRAT-IE8-HTA"
sha256: a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d
first_seen: "2026-11-30"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a53cc0ad4306012d\\a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d.hta"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-HTA-VBScript-Execution", "Windows-Script-Obfuscation"]
coercion_mechanisms: ["silent-execution-without-visible-lure"]
evasion_techniques: ["ie-emulateie8-vbscript-engine-downgrade", "random-case-identifier-obfuscation", "self-close-decoy-string"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-11 RemcosRAT 假更新 greatupdate.hta（IE=EmulateIE8 兼容降级 + VBScript 调隐藏 PowerShell -ec 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d` |
| **归档 SHA-256（MalwareBazaar）** | `a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d` |
| **原始文件名 / 类型** | `greatupdate.hta` / `hta`（`16,833` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `RemcosRAT-IE8-HTA` |
| **首次捕获日期 / 情报标签** | `2026-11-30` / `hta, RemcosRAT` |
| **本地解包实样路径** | [a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d.hta](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a53cc0ad4306012d/a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d.hta) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a53cc0ad4306012d\a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d.hta`) |
| **本地原始加密归档路径** | [a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-11-30 捕获的 16.8 KB 假更新 HTA `greatupdate.hta`（`RemcosRAT`）。样本显式插入 **`<meta http-equiv="X-UA-Compatible" content="IE=EmulateIE8">`** 强制在现代 Windows 10/11 的 `mshta.exe` 引擎中重新激活已被默认废弃的旧版 **VBScript** 解析器，随后在混淆大小写 `<sCRiPT lANguAge="vbsCrIpT">` 中调用 **`PoWERshelL.exE -Ex BYPaSS -NOp -w 1 -ec ...`** 隐蔽投放 `RemcosRAT`。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`hta` / `16,833` 字节
- **静态检测标记**：`hta_exec`
- 经典兼容模式回退复活 VBScript：`IE=EmulateIE8` 头部确保在现代 Windows 系统上仍能顺利执行 HTA 内嵌 VBScript。
- 直击命令层特征：脚本内嵌混合大小写 `PoWERshelL.exE -Ex BYPaSS -NOp -w 1 -ec` 静默执行参数。

## 4. 真实诱导与攻击链还原

以“重要更新”名义诱骗运行 `greatupdate.hta` -> 强制 IE8 文档模式启用 VBScript -> 派生隐藏窗口 `-w 1 -ec` PowerShell 解码下载 `RemcosRAT`。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 静态命中 `IE=EmulateIE8` + `vbscript` + `powershell -ec`；`HSDR` 在 `mshta.exe` 启动隐藏 `powershell.exe` 时秒级拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文 HTA 壳层（IE=EmulateIE8、VBScript、随机大小写混淆）可被静态识别，但 16,833 字节主体的载荷语义不可见，SG 仅覆盖壳层混淆特征并须注明边界。
- **落盘二进制精确校验**：`SHA-256 = a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a53cc0ad4306012d/a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d.hta)

**实证复核摘要**：该样本为 16,833 字节明文 HTA，以 IE=EmulateIE8 强制旧版 VBScript 引擎，头部为大小写混排随机标识符注入的大段混淆脚本，尾部以「= NoTHinG sELf[.]CLOSe」诱饵收束；urls 提取为空且 has_pwd_input=false。原 MD 所称隐藏 PowerShell -ec、RemcosRAT 归因与 greatupdate.hta 原始文件名，在 ground_truth 提供的头部/尾部字节中均无可验证痕迹，行为主体位于混淆体内，属静态可读但语义不可解明的边界。SG 仅能覆盖 HTA/VBScript 混淆壳层特征，真实执行链需 HSDR 动态或 3B-Agent 去混淆确认。

**本地磁盘实测证据锚点**：
- 磁盘实样 16,833 字节，magic 为 3c21444f43545950（<!DOCTYP），<meta http-equiv="X-UA-Compatible" content="IE=EmulateIE8">。
- 头部 <sCRiPT lANguAge="vbsCrIpT"> 后接大小写混排的随机长标识符（如 ISPCanBQiouSvCKMwIcVNFOkBwcrEnTpIuBpXVlRPlWYPhFYcZAdEiUDoJTmKpCPBGxOXEeDCfYShgGdoLcnBJrlucENojZoNYpGdjvjWppiztckInwjEetrwWXAtP）。
- 尾部以 = NoTHinG sELf[.]CLOSe 收束；urls 为空数组，has_pwd_input=false，未见明文 C2、PowerShell 或密码框。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 VBScript 调用隐藏 PowerShell -ec，但 ground_truth 头部/尾部未见 powershell、-ec、-EncodedCommand 等明文字节，且 urls 为空数组。
- MD 的 RemcosRAT 家族归因在 ground_truth 中无任何字节支撑（无 Remcos 字符串或配置特征）。
- MD 所称原始文件名 greatupdate.hta 无法从磁盘哈希命名与可见字节中验证。
- 16,833 字节样本仅头部/尾部明文可读，主体为大小写混淆 VBScript，深层行为叙述缺乏可核验字节。
<!-- CLAUDE_AUDIT_END -->

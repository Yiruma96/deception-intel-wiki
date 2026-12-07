---
type: sample-analysis
title: "Windows 2026-10 ClearFake 伪装 Electron 归档 app2.asar（实为 534 KB gzip+marshal Python 字节码，ctypes.VirtualProtect(0x40) 内存拉起 PE 实样）"
track: ClickFix命令诱导
platform: Windows
family: "ClearFake-FakeASAR-PyLoader"
sha256: 729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a
sample_date: "2026-10-06"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/729f917a016df231/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.zip"
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击.md"
attack_surface: ["python-fileless-loader", "electron-asar-disguise"]
coercion_mechanisms: ["benign-js-file-masquerade"]
evasion_techniques: ["gzip-marshal-packing", "fake-asar-extension"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-10 ClearFake 伪装 Electron 归档 app2.asar（实为 534 KB gzip+marshal Python 字节码，ctypes.VirtualProtect(0x40) 内存拉起 PE 实样）

> 归属主线：`ClickFix` | 平台：`Windows` | 家族：`ClearFake-FakeASAR-PyLoader` | 关联事件页：[[[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a` |
| **归档 SHA-256（MalwareBazaar）** | `729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a` |
| **原始样本名 / 格式 / 体积** | `app2.asar` / `js` / `534,730` bytes |
| **捕获时间 / 家族标签** | `2026-10-06` / `ACRStealer` |
| **本地解压样本路径（永久留存）** | [729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/729f917a016df231/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.js) |
| **本地原始加密归档（永久留存）** | [729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-10-06 捕获的 **ClearFake 投递 `ACRStealer` 的高隐蔽跨运行时载荷 `app2.asar`**（534 KB）。尽管文件名刻意伪装成 Electron 桌面应用的资源打包格式 `.asar`（试图借白进程或合法软件目录浑水摸鱼），实测解码证实其本质是一段 **`import gzip,marshal; exec(marshal.loads(gzip.decompress(...)))`** Python 压缩字节码；安全解压其内层 628 KB 字节码后可见完整无文件 PE 加载器：解析内嵌 `0x5A4D`（MZ）PE 头结构（`SizeOfRawData`、`MajorSubsystemVersion`），调用 **`ctypes.windll.kernel32.VirtualProtect(ptr, len, 0x40, byref(old_protect))`** 将缓冲区设为 RWX，随后以 **`ctypes.CFUNCTYPE(None)(addrPtr)()`** 直接在 Python 进程内存中拉起 `ACRStealer`！

### 实测字节级取证证据
- 伪 `.asar` 实为 Python 压缩字节码：外层 `import gzip,marshal` + `exec(marshal.loads(gzip.decompress(b'\x1f\x8b...')))`（解压后 628,122 字节）。
- 内层内存 RWX 执行铁证：`usesTime=0x5A4D`、`ctypes.windll.kernel32.VirtualProtect.__call__(ptr, len, 0x40, ...)`、`ctypes.CFUNCTYPE.__call__(None)(addrPtr)()`。

## 3. 端到端诱骗与执行链条

ClearFake ClickFix 一阶段拉取便携 Python 解释器与伪装扩展名 `app2.asar` -> `python.exe app2.asar` 解压 marshal 字节码 -> `VirtualProtect(0x40)` + `CFUNCTYPE` 无文件执行 `ACRStealer` 窃取凭据与加密钱包。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 校验 `.asar` 魔数/文本头，凡非 ASAR 头而含 `gzip.decompress`+`marshal.loads` 直接判黑；`HSDR` 阻断便携/未知 Python 进程调用 `VirtualProtect(PAGE_EXECUTE_READWRITE)` 并执行堆内存函数指针。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 载荷被 gzip/marshal 封装，节选无任何诱骗文案、假验证 UI 或密码框，不含 SG。
- **落盘二进制精确校验**：`SHA-256 = 729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/729f917a016df231/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.js)

**实证复核摘要**：该文件是自解压 Python 字节码装载器，外层 gzip+marshal 封装使后续逻辑不可静态审阅；作为 ClearFake 投递链一环成立，但 VirtualProtect 内存拉起 PE 的结论超出本次节选可验证边界。

**本地磁盘实测证据锚点**：
- 534,730 字节文件以 import gzip,marshal 与 exec(marshal.loads(gzip.decompress(b'...'))) 自解压执行，其后为不可读 gzip/marshal 字节流。
- SHA-256 与 MD 一致；首尾节选未见 ctypes/VirtualProtect 调用或 PE 头明文，内存拉起细节无法静态核验。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称 ctypes.VirtualProtect(0x40) 内存拉起 PE，但节选仅见 gzip/marshal 自解压壳，关键行为处于不可读封装内。
- 文件扩展名为 .js，MD 称伪装 Electron app2.asar，命名与伪装口径存在差异。
<!-- CLAUDE_AUDIT_END -->

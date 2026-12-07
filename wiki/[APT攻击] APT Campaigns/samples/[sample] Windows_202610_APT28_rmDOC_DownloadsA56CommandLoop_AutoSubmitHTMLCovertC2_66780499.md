---
type: sample-analysis
title: "Windows 2026-10 俄罗斯 GRU APT28 双向隐蔽浏览器 C2 宏文档 rm.doc（监控 Downloads\*.a56 取指令 + 拼接 .htm/.xhtml 经浏览器自动表单回传 + 清理下载痕迹实样）"
track: "APT攻击"
platform: "Windows"
family: "APT28-BrowserFormC2-DOC"
sha256: "6678049918dda2d5859de0a95e0573fec9496c62bbe72967ae0d3deeb5bda68f"
sample_date: "2026-10-20"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6678049918dda2d5/6678049918dda2d5859de0a95e0573fec9496c62bbe72967ae0d3deeb5bda68f.doc"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6678049918dda2d5859de0a95e0573fec9496c62bbe72967ae0d3deeb5bda68f.zip"
parent_page: "[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密.md"
attack_surface: ["Windows-Word-VBA-Macro", "APT-Browser-Form-Bidirectional-C2"]
coercion_mechanisms: ["targeted-word-macro-enable-content-lure"]
evasion_techniques: ["downloads-folder-a56-file-command-channel", "envvar-sliced-cmd-del-type-copy-commands", "htm-output-xhtml-concat-browser-form-exfil"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-10 俄罗斯 GRU APT28 双向隐蔽浏览器 C2 宏文档 rm.doc（监控 Downloads\*.a56 取指令 + 拼接 .htm/.xhtml 经浏览器自动表单回传 + 清理下载痕迹实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`APT28-BrowserFormC2-DOC` | 关联事件页：[[[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `6678049918dda2d5859de0a95e0573fec9496c62bbe72967ae0d3deeb5bda68f` |
| **归档 SHA-256（MalwareBazaar）** | `6678049918dda2d5859de0a95e0573fec9496c62bbe72967ae0d3deeb5bda68f` |
| **原始样本名 / 格式 / 体积** | `rm.doc` / `doc` / `36,873` bytes |
| **捕获时间 / 家族标签** | `2026-10-20` / `APT28-BrowserFormC2-DOC` |
| **本地解压样本路径（永久留存）** | [6678049918dda2d5859de0a95e0573fec9496c62bbe72967ae0d3deeb5bda68f.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6678049918dda2d5/6678049918dda2d5859de0a95e0573fec9496c62bbe72967ae0d3deeb5bda68f.doc) |
| **本地原始加密归档（永久留存）** | [6678049918dda2d5859de0a95e0573fec9496c62bbe72967ae0d3deeb5bda68f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6678049918dda2d5859de0a95e0573fec9496c62bbe72967ae0d3deeb5bda68f.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-10-20 实时捕获的 **俄罗斯 GRU `APT28` 2026 年最新双向“浏览器即 C2”宏文档完整闭环实样 `rm.doc`**（36.8 KB，完整揭示第 44/50 波 `APT28` HTML 表单回传链的指令下发与回收全流程！）。拆解 `vbaProject.bin` 可见一套极其巧妙的零直连 Socket 隐蔽通信机制：（1）将批处理命令拆分进环境变量 `%d1%%d2%`（del）、`%t1%%t2%`（type）、`%c1%%c2%`（cmd）、`%cp1%%cp2%`（copy）；（2）监控并读取浏览器自动下载至 **`%userprofile%\Downloads\*.a56`** 的指令文件，转储执行为 `%fileout%.cmd` 并捕获全部标准输出 `2>&1`；（3）通过 **`copy 91072f31-...htm + %fileout% + 91072f31-...xhtml %fileout%.html`** 将命令回显夹心拼入自动提交 HTML 表单，借受害者正常浏览器回传至 Webhook C2，并立刻强删 `.a56`、`.tmp`、`.crdownload` 与 `.cmd` 抹除痕迹！

### 实测字节级取证证据
- 完整双向浏览器 C2 闭环铁证：`%t1%%t2% '%userprofile%\Downloads\*[.]a56' >> ...cmd` -> `%c1%%c2% ...cmd >> %fileout% 2>&1` -> `%cp1%%cp2% '...91072f31...htm' + '%fileout%' + '...xhtml' '%fileout%.html'` -> 清理 `.a56`/`.tmp`/`.crdownload`。

## 3. 端到端诱骗与执行链条

以鱼叉文档 `rm.doc` 诱点启用宏 -> 建立周期任务从 `Downloads\*.a56` 读取经浏览器下发的远控指令 -> 执行命令并将结果拼装成自动提交 `.html` 借正常浏览器绕过防火墙回传 -> 清零中间文件。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `vbaProject.bin` 命中 `Downloads\*.a56` + `.crdownload` 清理 + `.htm + ... + .xhtml` 拼接模板 100% 静态判黑；`HSDR` 阻断计划任务脚本遍历 `Downloads` 执行并将输出拼入本地自动提交 HTML。

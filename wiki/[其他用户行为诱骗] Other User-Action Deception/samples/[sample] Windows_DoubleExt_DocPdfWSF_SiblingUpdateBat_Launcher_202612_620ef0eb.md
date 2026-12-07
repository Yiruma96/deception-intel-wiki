---
title: "Windows 2026-12 极简双扩展名 doc.pdf.wsf（300 字节同目录静默拉起隐藏 update.bat 实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "DoubleExt-WSF-Sibling-Loader"
sha256: 620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\620ef0eb301be180\\620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71.wsf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71.zip"
attack_surface: ["WSF script launcher", "sibling file execution"]
coercion_mechanisms: ["double-extension document disguise"]
evasion_techniques: ["hidden-window execution", "zero network IOC stage1"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-12 极简双扩展名 doc.pdf.wsf（300 字节同目录静默拉起隐藏 update.bat 实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71` |
| **原始交付文件名 / 归档** | `doc.pdf.wsf` |
| **归属家族 / 赛道** | `DoubleExt-WSF-Sibling-Loader` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-12-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `303` 字节 |
| **本地落盘路径（永久留存）** | [620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71.wsf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/620ef0eb301be180/620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71.wsf) |
| **本地归档路径** | [620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71.zip) |
| **父级事件档案** | [[[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控]] |

## 2. 核心发现摘要

2026-12-06 最新捕获的极简双扩展名 Windows 脚本文件 `doc.pdf.wsf`（仅 300 字节）。该样本把“载荷拆分规避”压到极致：`.wsf` 自身完全不含任何 URL、Base64 或混淆代码，仅用 7 行最干净的 VBScript 读取自身所在父目录 `GetParentFolderName(WScript.ScriptFullName)`，将工作目录切换至该压缩包解压路径并以隐藏窗口（`0, False`）执行同级隐藏文件 **`update.bat`**。

## 3. 逆向与静态结构实证

- 零网络 IOC 极简一阶段壳：完整源码仅 `<job id="d"><script language="VBScript">... sh.Run "cmd /c """ & p & "\update.bat""", 0, False`，静态查杀若仅盯 URL/Base64/混淆度极易放过。
- 双扩展名视觉欺骗：在 Windows 默认隐藏已知文件扩展名设置下，`doc.pdf.wsf` 呈现为 `doc.pdf`，配合同压缩包内赋予隐藏属性的 `update.bat` 形成“可见诱饵 + 不可见真载荷”经典分离结构。

## 4. 完整诱导与攻击链还原

压缩包内同时放置可见的 `doc.pdf.wsf` 与隐藏属性 `update.bat` -> 受害者解压后误将 `doc.pdf.wsf` 当作 PDF 双击 -> 静默定位当前目录并无黑框拉起 `update.bat` 展开二阶段远控/窃密。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-WSF-DoubleExtension-Lure`, `Windows-Archive-Sibling-Execution`
- **诱导心理机制**：`double-extension-pdf-disguise`
- **对抗逃逸特征**：`ultra-minimal-300b-clean-wsf`, `relative-sibling-update-bat-launch`, `zero-network-ioc-in-stage1`
- **分层落地判定**：`SG` 针对 `.pdf.wsf`/`.docx.wsf` 双扩展名且调用 `WScript.Shell.Run` 静默执行同级 `.bat`/`.cmd` 设立零误报高危规则；`HSDR` 在 `wscript.exe` 无窗派生 `cmd /c ...\update.bat`（尤其是同目录存在隐藏属性脚本）时直接拦截；`3B-Agent` 结合双扩展名欺骗定性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：300 字节全明文 WSF 暴露 WScript.Shell 隐藏拉起同目录 update.bat，静态层可完整还原执行链。
- **落盘二进制精确校验**：`SHA-256 = 620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/620ef0eb301be180/620ef0eb301be1807f330a1772a2543aa814ed6f0320c8cdd70af13ba1205c71.wsf)

**实证复核摘要**：极简全明文 WSF 将执行权交给同目录 update.bat，隐藏窗口且 stage1 零网络，字节级与 MD 描述一致；双扩展名诱饵属文件名元数据，未在 ground_truth 中体现。

**本地磁盘实测证据锚点**：
- 300 字节全明文 WSF（printable_ratio 1.0）：WScript.Shell 与 FileSystemObject 取父目录后，以窗口样式 0、异步方式运行同目录 update.bat
- URL 列表为空，stage1 无任何网络 IOC，执行完全依赖同目录兄弟文件

**自查纠偏记录（较旧版报告修正项）**：
- 双扩展名 doc.pdf.wsf 仅为 MD/归档文件名元数据，ground_truth 未提供文件名字段，无法做字节核验
<!-- CLAUDE_AUDIT_END -->

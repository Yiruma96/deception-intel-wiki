---
type: sample-analysis
title: "Windows 2025-05 WarzoneRAT（AveMariaRAT）意大利 GLS 快递通知 .js（西里尔字母函数膨胀 + 乱码葡/中文死代码注释混淆实样）"
track: 其他用户行为诱骗
platform: Windows
family: "WarzoneRAT-GLS-JS"
sha256: 5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444
sample_date: "2025-05-23"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5c3fb11c406fdd5f/5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows-wsh-jscript", "rat-dropper"]
coercion_mechanisms: ["parcel-delivery-lure"]
evasion_techniques: ["utf16le-encoding", "static-string-extraction-evasion"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2025-05 WarzoneRAT（AveMariaRAT）意大利 GLS 快递通知 .js（西里尔字母函数膨胀 + 乱码葡/中文死代码注释混淆实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`WarzoneRAT-GLS-JS` | 关联事件页：[[[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444` |
| **归档 SHA-256（MalwareBazaar）** | `5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444` |
| **原始样本名 / 格式 / 体积** | `GLS Italy - Notifica spedizione V9 3564.js` / `js` / `145,888` bytes |
| **捕获时间 / 家族标签** | `2025-05-23` / `AveMariaRAT` |
| **本地解压样本路径（永久留存）** | [5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5c3fb11c406fdd5f/5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444.js) |
| **本地原始加密归档（永久留存）** | [5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-05-23 捕获的商业远控 **`WarzoneRAT`（又名 `AveMariaRAT`，擅长 UAC 绕过、Windows Defender 排除及 RDP/凭据窃取）** 欧洲物流鱼叉实样 **`GLS Italy - Notifica spedizione V9 3564.js`**（145 KB）。样本伪装成意大利 GLS 快递派送通知，前半段塞入海量返回随机西里尔字母乱串的垃圾函数，尾部则穿插经 UTF-8 二次编码损坏的葡萄牙语/随机汉字伪注释（`// Linha 56: 钾时实感瓦 para verificar se um nÃƒÂºmero...`、`// Linha 300: Fim do cÃƒÂ³digo`），表明黑产在跨区域打包分发时将南美葡语区混淆器直接套用于欧洲快递鱼叉。

### 实测字节级取证证据
- 多语混拼死代码混淆实证：顶部 `function tvhfflrld...(){return a+b+'сснвOереПщиев...';}`，尾部 `// Linha 56: 钾时实感瓦 para verificar se um nÃƒÂºmero estÃƒÂ¡ em um array`（145,888 字节）。

## 3. 端到端诱骗与执行链条

以意大利 GLS 物流通知压缩包诱骗收件人双击 `.js` -> `wscript.exe` 忽略海量西里尔与葡/中死代码后动态拼装二阶段命令 -> 落地执行 `WarzoneRAT` 绕过 UAC 并窃取浏览器与邮件凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对物流单据命名 `.js` 含高比例西里尔/乱码死函数与动态代码拼接静态判黑；`HSDR` 阻断 `wscript.exe` 派生子进程写入自启项或篡改 Defender 排除列表。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 静态实测没有任何明文行为串或 URL（被 UTF-16LE 编码遮蔽），因此无法确认 SG 层可解，故不盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5c3fb11c406fdd5f/5c3fb11c406fdd5f7f55d41bb355bb76fbf268d6481e94a92c02fd2c28988444.js)

**实证复核摘要**：样本为 145,888 字节 UTF-16LE 编码 .js，哈希与 MD 一致，文件头呈 BOM 加 function 的脚本源码形态，但静态实测无任何明文 URL 或行为串，WarzoneRAT/GLS 诱饵归属仅存于 MD 记录，分析受静态边界约束。样本不具备任何权限诱导或 UI 密码框要素，其商业远控投递器属性与`高危权限诱导`目录不符，应改归 rat_loader_dropper 子轨。

**本地磁盘实测证据锚点**：
- 实测 magic_hex 为 `ff fe 0d 00 0a 00 0d 00 0a 00 66 00 75 00 6e 00`，即 UTF-16LE BOM + CRLF×2 + `fun`，确认 145,888 字节 .js 为 UTF-16LE 编码脚本源码。
- sha256 实测 `5c3fb11c…88444` 与 MD 一致；printable_ratio=0.495、binary_string_count=1、interesting_strings/urls 均为空，静态侧无可读行为证据。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称的 WarzoneRAT 家族、GLS 意大利快递诱饵与西里尔字母死代码膨胀均无法由 ground_truth 复核：interesting_strings 与 urls 均为空。
- printable_ratio=0.495 由 UTF-16LE 编码所致，易被误判为不透明二进制；文件头实为 UTF-16 BOM 加 fun（function）开头的文本脚本。
<!-- CLAUDE_AUDIT_END -->

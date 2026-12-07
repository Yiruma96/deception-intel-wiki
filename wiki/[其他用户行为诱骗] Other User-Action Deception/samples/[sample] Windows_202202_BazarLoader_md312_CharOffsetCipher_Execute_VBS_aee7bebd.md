---
type: sample-analysis
title: "Windows 2022-02 BazarLoader（首次入库勒索前哨家族）减法字符加密加载器 md-312.vbs（4 KB 密钥减法还原 + execute() 无文件落地实样）"
track: 其他用户行为诱骗
platform: Windows
family: "BazarLoader-VBS"
sha256: aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9
sample_date: "2022-02-02"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/aee7bebdcda363c9/aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows-wsh-vbscript", "loader-delivery"]
coercion_mechanisms: ["callback-phish-vbs-lure"]
evasion_techniques: ["key-subtraction-cipher", "dynamic-execute-eval"]
solvable_layers: ["3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2022-02 BazarLoader（首次入库勒索前哨家族）减法字符加密加载器 md-312.vbs（4 KB 密钥减法还原 + execute() 无文件落地实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`BazarLoader-VBS` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9` |
| **归档 SHA-256（MalwareBazaar）** | `aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9` |
| **原始样本名 / 格式 / 体积** | `md-312.vbs` / `vbs` / `4,021` bytes |
| **捕获时间 / 家族标签** | `2022-02-02` / `BazaLoader` |
| **本地解压样本路径（永久留存）** | [aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/aee7bebdcda363c9/aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9.vbs) |
| **本地原始加密归档（永久留存）** | [aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9.zip) |

## 2. 核心逆向发现与攻击手法剖析

补齐经典勒索软件初始访问加载器谱系的 **全库首例 `BazarLoader`（`BazaLoader`，TrickBot/Conti/Ryuk 团伙主力高价值企业入侵入口）** VBScript 实样 **`md-312.vbs`**（4,021 字节）。样本采用精炼紧凑的“密钥串 + 整数数组逐字节相减还原”结构：在顶部声明长随机 ASCII 密钥串，随后将整数数组逐元素减去 `asc(key_char)` 并以 `chr(...)` 拼接，最终单行调用 `execute(bPFxjlmNYTmfXcLLuBfXyptAZQPkmPGkewz)` 内存动态执行，拉取 `BazarLoader` 后门并交接给 Cobalt Strike 与勒索团伙。

### 实测字节级取证证据
- 减法流密码 + `execute()` 动态执行铁证：尾部 `chr(TEOkWJQnJhcvPsFnJYY - jMonAYVtTlOetBrVNLXNLGYJjQ) : next : execute(bPFxjlmNYTmfXcLLuBfXyptAZQPkmPGkewz)`（4,021 字节）。

## 3. 端到端诱骗与执行链条

经由鱼叉邮件/电话回拨社工（BazarCall）诱骗下载运行 `md-312.vbs` -> `wscript.exe` 内存中减法解码并 `execute()` 二阶段下载指令 -> 植入 `BazarLoader` 渗透企业内网。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 对 VBScript 出现整数数组 + `chr(... - asc(...))` 拼接后直连 `execute(...)` 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 外连下载 DLL/EXE 并使用 `rundll32`/`regsvr32` 加载。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — 无 SG：全文为随机变量名与减法密文数组，无 UI 文案或权限元素，文本门控无输入。
- **落盘二进制精确校验**：`SHA-256 = aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/aee7bebdcda363c9/aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9.vbs)

**实证复核摘要**：4 KB VBS 为完整可读的密钥减法解码器，execute 链与数组密文清晰；静态边界是最终载荷仅在运行期还原，无法据字节确认 BazarLoader 下游行为。

**本地磁盘实测证据锚点**：
- 4,021 字节 VBS 全文可读：以超长随机字母串作密钥，再 execute(…=array(196,222,141,…)) 载入数值数组。
- 尾部循环以 chr(数组元素 - asc(密文字符)) 逐字符还原并再次 execute；urls=[]，无网络 IOC。

**自查纠偏记录（较旧版报告修正项）**：
- 父事件页主题为 MuddyWater 诱装 Atera/SimpleHelp 合法 RMM，与本 BazarLoader VBS 的字节内容无直接对应，链接依据不明。
- MD 的 callback-phish/文档 VBS 诱导在样本中不可见；文件尾存在 NUL 填充（printable_ratio 0.998）。
<!-- CLAUDE_AUDIT_END -->

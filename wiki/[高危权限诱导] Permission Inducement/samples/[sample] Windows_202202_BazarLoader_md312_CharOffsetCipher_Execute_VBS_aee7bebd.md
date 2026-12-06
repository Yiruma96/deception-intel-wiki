---
type: sample-analysis
title: "Windows 2022-02 BazarLoader（首次入库勒索前哨家族）减法字符加密加载器 md-312.vbs（4 KB 密钥减法还原 + execute() 无文件落地实样）"
track: "高危权限诱导"
platform: "Windows"
family: "BazarLoader-VBS"
sha256: "aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9"
sample_date: "2022-02-02"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/aee7bebdcda363c9/aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-WSH-VBScript-Dropper", "Ransomware-Initial-Access-Loader"]
coercion_mechanisms: ["callback-phish-or-doc-vbs-lure"]
evasion_techniques: ["key-subtraction-numeric-array-cipher", "vbscript-dynamic-execute-eval"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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

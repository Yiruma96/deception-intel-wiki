---
type: sample-analysis
title: "Windows 2023-03 AuroraStealer（首次入库 Go 窃密 MaaS 家族）117 KB 混淆加载器 mshta.hta（Scripting.Dictionary 查表 + PRNG 动态密钥还原执行实样）"
track: "密码框诱导"
platform: "Windows"
family: "AuroraStealer-VBSObf-HTA"
sha256: "a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f"
sample_date: "2023-03-28"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a774163cffc40309/a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f.hta"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-HTA-MSHTA-Execution", "Windows-Credential-Stealer"]
coercion_mechanisms: ["fake-software-or-doc-hta-execution-lure"]
evasion_techniques: ["scripting-dictionary-rc4-prng-vbscript-obfuscation", "whitespace-corrupted-html-meta-tag"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2023-03 AuroraStealer（首次入库 Go 窃密 MaaS 家族）117 KB 混淆加载器 mshta.hta（Scripting.Dictionary 查表 + PRNG 动态密钥还原执行实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`AuroraStealer-VBSObf-HTA` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f` |
| **归档 SHA-256（MalwareBazaar）** | `a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f` |
| **原始样本名 / 格式 / 体积** | `mshta.hta` / `hta` / `117,744` bytes |
| **捕获时间 / 家族标签** | `2023-03-28` / `AuroraStealer` |
| **本地解压样本路径（永久留存）** | [a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f.hta](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a774163cffc40309/a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f.hta) |
| **本地原始加密归档（永久留存）** | [a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f.zip) |

## 2. 核心逆向发现与攻击手法剖析

补齐 Go 语言跨生态 MaaS 窃密谱系的 **全库首例 `AuroraStealer`（专攻浏览器密码、加密钱包与远程桌面凭据）武器化加载器 `mshta.hta`**（117.7 KB）。样本在 HTML 头部刻意插入不规则空格破坏简单正则匹配（`content="text / html; charset = utf - 8" http-equiv="Content - Type"`），内嵌 117 KB 高混淆 VBScript，利用 `Scripting.Dictionary` 与 `Rnd` 伪随机数动态生成密钥字节解码出二阶段 `AuroraStealer` 载荷并静默执行。

### 实测字节级取证证据
- 畸形空白 Meta 标签 + VBScript 字典混淆铁证：`<meta content='text / html; charset = utf - 8' http-equiv='Content - Type' />`、`CreateObject('Scripting[.]Dictionary')`、`Int((...)*Rnd+...)`（117,744 字节）。

## 3. 端到端诱骗与执行链条

通过假破解下载站/搜索引擎广告触发 `mshta.exe` 执行 `mshta.hta` -> 117 KB VBScript 内存解码投放 `AuroraStealer` -> 批量打包浏览器凭据、加密钱包与桌面敏感文件回传。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 >50 KB 带畸形空白 Meta 头及高熵 VBScript 字典解密循环的 `.hta` 100% 静态判黑；`HSDR` 阻断 `mshta.exe` 落地执行未知 Go 二进制窃取浏览器数据库。

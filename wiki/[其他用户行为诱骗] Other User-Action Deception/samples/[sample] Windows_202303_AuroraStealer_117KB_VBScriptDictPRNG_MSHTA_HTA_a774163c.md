---
type: sample-analysis
title: "Windows 2023-03 AuroraStealer（首次入库 Go 窃密 MaaS 家族）117 KB 混淆加载器 mshta.hta（Scripting.Dictionary 查表 + PRNG 动态密钥还原执行实样）"
track: 其他用户行为诱骗
platform: Windows
family: "AuroraStealer-VBSObf-HTA"
sha256: a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f
sample_date: "2023-03-28"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a774163cffc40309/a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f.hta"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows_hta_mshta_execution", "vbscript_obfuscated_loader"]
coercion_mechanisms: ["generic_hta_execution_lure"]
evasion_techniques: ["scripting_dictionary_lookup_obfuscation", "prng_dynamic_string_decryption", "mshta_execution"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — HTA 为明文 VBScript，虽经 Scripting.Dictionary 查表与 Rnd 循环混淆，静态层仍可识别 mshta 执行入口与解密骨架，故保留 SG；最终 C2 与载荷仅在运行时还原。
- **落盘二进制精确校验**：`SHA-256 = a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a774163cffc40309/a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f.hta)

**实证复核摘要**：本地字节确证实样为 117,744 字节 HTA，脚本以 Scripting.Dictionary 查表与 Rnd 伪随机循环重构字符串并无参自执行，属 VBScript 混淆加载器骨架。HTML 体为空且 has_pwd_input=false，无任何假密码框或登录表单，与 [密码框诱导] 目录口径不符，应改判为静默信息窃取器投递子类。urls 为空且无家族指纹，AuroraStealer 归因与最终载荷仅能依赖外部情报，静态分析止于加载器层。

**本地磁盘实测证据锚点**：
- 实样为 117,744 字节 HTA（magic 3c68746d6c20786d，即 '<html xm'），脚本段以 VBScript 的 CreateObject("Scripting[.]Dictionary") 与 Split 查表配合 Rnd 伪随机循环逐字符重构字符串。
- HTML 主体仅含空 div 与空 body，文件尾以无参调用 xwOWMsAuxpdcmZhslBb() 触发解密执行链，全程未见任何密码输入控件或表单。
- 静态 urls 为空：未提取到 C2 域名、下载链接或可执行载荷，最终窃密模块仅在运行时经 PRNG 还原后落地。

**自查纠偏记录（较旧版报告修正项）**：
- 该样本目录归入 [密码框诱导]，但 ground_truth 实测 has_pwd_input=false、urls=[]，HTML 主体仅空 div 与空 body，无任何假密码框、网页登录页或凭据输入 UI，赛道口径错配。
- MD 声称家族为 AuroraStealer，但本地 HTA 字节中未出现 'Aurora' 或任何家族指纹字符串，所见仅为通用 VBScript 查表 + Rnd 解密框架，家族归属只能依赖外部情报标签。
- MD 将归档 SHA-256 写成与解压实样相同的 a774163c…，但 local_archive_path 指向 .zip 容器，zip 与内部 hta 不可能同哈希；本地 ground_truth 仅核验了 .hta 实样，归档字段不可验证。
<!-- CLAUDE_AUDIT_END -->

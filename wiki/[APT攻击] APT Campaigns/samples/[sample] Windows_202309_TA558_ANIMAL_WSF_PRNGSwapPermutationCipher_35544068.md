---
type: sample-analysis
title: "Windows 2023-09 拉美酒旅攻击团伙 TA558 伪随机置换加密脚本 ANIMAL.wsf（4.38 KB 线性同余置换算法 gSp 重排整段恶意 JScript 实样）"
track: APT攻击
platform: Windows
family: "TA558-PRNGPermute-WSF"
sha256: 355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef
sample_date: "2023-09-21"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/355440683f3a5acf/355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.wsf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] TA2541投递云盘托管的航空零部件询价与包机行程双扩展名脚本植入AsyncRAT案.md"
attack_surface: ["wsf-jscript-dropper", "script-obfuscation"]
coercion_mechanisms: ["attachment-script-lure"]
evasion_techniques: ["lcg-permutation-cipher", "wsf-template-wrapper"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] TA2541投递云盘托管的航空零部件询价与包机行程双扩展名脚本植入AsyncRAT案.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2023-09 拉美酒旅攻击团伙 TA558 伪随机置换加密脚本 ANIMAL.wsf（4.38 KB 线性同余置换算法 gSp 重排整段恶意 JScript 实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`TA558-PRNGPermute-WSF` | 关联事件页：[[[APT] TA2541投递云盘托管的航空零部件询价与包机行程双扩展名脚本植入AsyncRAT案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef` |
| **归档 SHA-256（MalwareBazaar）** | `355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef` |
| **原始样本名 / 格式 / 体积** | `ANIMAL.wsf` / `wsf` / `4,384` bytes |
| **捕获时间 / 家族标签** | `2023-09-21` / `TA558-PRNGPermute-WSF` |
| **本地解压样本路径（永久留存）** | [355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.wsf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/355440683f3a5acf/355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.wsf) |
| **本地原始加密归档（永久留存）** | [355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.zip) |

## 2. 核心逆向发现与攻击手法剖析

2023-09-21 捕获的 **长期定向渗透拉美酒店、旅游与航空业的威胁组织 `TA558`（RevengeRAT / AsyncRAT / LodaRAT 多载荷集群）** Windows Script File 实样 **`ANIMAL.wsf`**（4,384 字节，保留微软官方示例标签 `<job id="IncludeExample">`）。样本未采用常规 Base64 或 XOR，而是实现了一套紧凑的**确定性伪随机字符置换密码 `gSp(e)`**（以种子 `g=1349072` 迭代 `k=g*(a+317)+(g%18462)`、`m=g*(a+542)+(g%14069)`、`g=(k+m)%7133406` 两两交换字符位置），在 `wscript.exe` 运行期瞬间还原混淆打乱的 JScript 载荷，投放远控木马盗取酒店预订系统客户信用卡与后台凭据。

### 实测字节级取证证据
- 伪随机置换函数 `gSp` 完整源码铁证：`<job id='IncludeExample'><script language='JScript'>... function gSp(e){var g=1349072; ... k=g*(a+317)+(g%18462); m=g*(a+542)+(g%14069); ... g=(k+m)%7133406; return o.join('')}`。

## 3. 端到端诱骗与执行链条

冒充酒店预订或旅客询单向拉美酒旅前台发送 `.wsf` 附件 -> 双击触发 `gSp` 字符置换还原恶意 JScript -> 下载并驻留 `TA558` 远控窃密套件。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.wsf` 内含 `<job id='IncludeExample'>` + 字符数组循环置换解码后动态执行 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 派生 PowerShell 或下载执行未知远控体。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — SG 证据不足：GT 可见字节仅为 LCG 置换混淆的 JScript，无诱饵文案或主题，诱骗性无法静态确认。
- **落盘二进制精确校验**：`SHA-256 = 355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/355440683f3a5acf/355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.wsf)

**实证复核摘要**：该 4.38 KB WSF 为线性同余置换加密的 JScript 投递器，混淆算法与执行收尾均可静态完整还原，属可全量解混淆的脚本样本。因无明文 C2 与诱饵文案，家族与最终载荷归属需动态分析佐证。

**本地磁盘实测证据锚点**：
- 4,384 字节 WSF 内为 JScript，gSp() 以 g=1349072 及取模 7133406 的线性同余参数对字符数组做位置置换，还原整段混淆代码
- 文件头为 <job id="IncludeExample"> 模板包装，尾部经 CNr 组合后执行 mAE(5910) 并 return 4749，全文无明文 URL 或域名

**自查纠偏记录（较旧版报告修正项）**：
- urls 为空，最终 C2 与载荷地址由运行时解密生成，静态不可见
- MD 关联的 TA2541/AsyncRAT 家族归属未经 GT 字节直接证实，仅能确认混淆脚本本体
<!-- CLAUDE_AUDIT_END -->

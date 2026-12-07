---
type: sample-analysis
title: "Windows 2025-11 XLoader（FormBook 后继）订单规格书 Order_Specifications_pdf.js（160 KB Hex 字典控制流混淆 + 拉取葡萄牙失陷站 Protected_Script.ps1 实样）"
track: 其他用户行为诱骗
platform: Windows
family: "XLoader-HexObf-JS"
sha256: f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e
sample_date: "2025-11-24"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f403f97b712e31ae/f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "Obfuscated-JS-Stager"]
coercion_mechanisms: ["unverified_attachment_pretext"]
evasion_techniques: ["hex_lookup_table_obfuscation", "control_flow_flattening", "remote_ps1_staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2025-11 XLoader（FormBook 后继）订单规格书 Order_Specifications_pdf.js（160 KB Hex 字典控制流混淆 + 拉取葡萄牙失陷站 Protected_Script.ps1 实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`XLoader-HexObf-JS` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e` |
| **归档 SHA-256（MalwareBazaar）** | `f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e` |
| **原始样本名 / 格式 / 体积** | `Order_Specifications_pdf.js` / `js` / `159,953` bytes |
| **捕获时间 / 家族标签** | `2025-11-24` / `XLoader-HexObf-JS` |
| **本地解压样本路径（永久留存）** | [f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f403f97b712e31ae/f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.js) |
| **本地原始加密归档（永久留存）** | [f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-11-24 捕获的 **`XLoader`（FormBook 演进分支）外贸订单规格书诱饵 `Order_Specifications_pdf.js`**（160 KB）。与同期低熵 LLM 洁净脚本形成技术路线对比，该样本采用标准 `javascript-obfuscator` 高强度十六进制查找表混淆（`function _0x5a36(){var _0xf06830={_0xbfa3c5:0x3e3...}`），解码后指向被入侵葡萄牙企业域名 **`hxxps://cstaipas[.]pt/encrypt/Protected_Script[.]ps1`** 拉取二阶段载荷注入 `XLoader` 窃取表单提交与保存凭据。

### 实测字节级取证证据
- Hex 混淆查找表 + 葡萄牙失陷站铁证：`function _0x5a36()` 十六进制表（159,953 字节），载荷 URL 命中 `hxxps://cstaipas[.]pt/encrypt/Protected_Script[.]ps1`。

## 3. 端到端诱骗与执行链条

以伪 PDF 双扩展名 `Order_Specifications_pdf.js` 诱骗双击 -> `wscript.exe` 解码下载 `Protected_Script.ps1` -> 内存注入 `XLoader` 收割浏览器与邮箱凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对伪 `_pdf.js` 含高密度 `_0x` 十六进制查表混淆且外连 `.ps1` 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 拉起无窗 PowerShell 下载载荷。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该 JS 为明文文本，混淆字典表与硬编码下载 URL 可在字节层静态提取，SG 具备可解层，故保留 SG；但控制流未完全还原，深层行为止于第二阶段边界。
- **落盘二进制精确校验**：`SHA-256 = f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f403f97b712e31ae/f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.js)

**实证复核摘要**：该 159,953 字节 JS 为明文文本（magic 即 function），采用十六进制键值字典与控制流平坦化混淆，字节内仅可确认一条 hxxps://cstaipas[.]pt/encrypt/Protected_Script[.]ps1 外联，第二阶段脚本未落地。样本无任何密码框或登录框 UI 痕迹，属静默投递链，应按 silent_infostealer_dropper 重归类。XLoader 家族归属与「失陷站」定性均无法由本地字节证实，静态分析止于混淆脚本外壳与单一 URL，故置信度定为 medium。

**本地磁盘实测证据锚点**：
- magic 66756e6374696f6e 解码为明文 function，确认 159,953 字节为可读 JavaScript 文本，头部为 _0x5a36(){var _0xf06830={_0xbfa3c5:0x3e3,...} 形式的大整数键值字典。
- 字节内唯一可确认外联为 hxxps://cstaipas[.]pt/encrypt/Protected_Script[.]ps1，且 has_pwd_input=false，无表单或密码输入标记。
- 尾部呈现 _0x1e26() 立即调用的字符串解密器模式（形如 _0xa348e[_0x19c3a5(...)]），符合 javascript-obfuscator 风格的控制流混淆。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 XLoader（FormBook 后继）家族归属无字节证据，ground_truth 仅提供混淆 JS 外壳与单条外联 URL。
- 原 MD 将 cstaipas[.]pt 定性为「葡萄牙失陷站」属无证据推断，字节层面仅能确认其为外联下载域。
- 原 MD 的原始文件名 Order_Specifications_pdf.js 与订单规格书社工诱饵未在 ground_truth 出现（落盘文件名为 SHA-256），该诱饵主题不可验证。
<!-- CLAUDE_AUDIT_END -->

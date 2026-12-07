---
type: sample-analysis
title: "macOS 2026-12-06 Poseidon Stealer 携带有效苹果开发者签名（Developer ID Application: OSMAN ASTUR (8T6UCTT38A)）伪装笔记应用 studio.daynote.app 实样"
track: 其他用户行为诱骗
platform: macOS
family: "PoseidonStealer-AppleDevID-MachO"
sha256: f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6
sample_date: "2026-12-06"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f4cc6504711e4c7b/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.macho"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macOS-Signed-MachO", "Credential-Stealer"]
coercion_mechanisms: ["forged-daynote-notes-app-lure"]
evasion_techniques: ["apple-developer-id-signing-abuse", "encrypted-behavior-strings"]
solvable_layers: ["HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# macOS 2026-12-06 Poseidon Stealer 携带有效苹果开发者签名（Developer ID Application: OSMAN ASTUR (8T6UCTT38A)）伪装笔记应用 studio.daynote.app 实样

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`PoseidonStealer-AppleDevID-MachO` | 关联事件页：[[[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6` |
| **归档 SHA-256（MalwareBazaar）** | `f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6` |
| **原始样本名 / 格式 / 体积** | `daynote_daynote_f4cc6504711e.macho` / `macho` / `170,032` bytes |
| **捕获时间 / 家族标签** | `2026-12-06` / `PoseidonStealer-AppleDevID-MachO` |
| **本地解压样本路径（永久留存）** | [f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f4cc6504711e4c7b/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.macho) |
| **本地原始加密归档（永久留存）** | [f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-06（**采集当日最新实锤铁证**）捕获的 **携带真实 Apple 根证书链签名的 `Poseidon Stealer` macOS Mach-O 样本 `daynote_daynote`**（170 KB，伪装为笔记软件 `studio.daynote.app` / `Library/Application Support/DayNote`）。静态提取代码签名段清晰检出完整官方签发链：**`Apple Root CA` -> `Developer ID Certification Authority` -> `Developer ID Application: OSMAN ASTUR (8T6UCTT38A)`**（含 `ocsp.apple.com/ocsp03-devid06`）；而其核心行为却是将传入脚本清洗 `\r` 后写入 **`/tmp/daynote-helper-run.sh`**、`chmod +x` 并 `exec /bin/zsh` 拉起假密码框与 Keychain 窃密链——以 2026 年 12 月最新实证彻底击穿“Apple Developer ID 签名=安全白名单”的静态假设！

### 实测字节级取证证据
- 有效苹果开发者签名 + `/tmp` zsh 执行铁证：`Developer ID Application: OSMAN ASTUR (8T6UCTT38A)`、`Developer ID Certification Authority`、`studio[.]daynote[.]app`、`tmp='${TMPDIR:-/tmp}/daynote-helper-run[.]sh'; /usr/bin/tr -d '\r' < '$1' > '$tmp' && /bin/chmod +x '$tmp' && cd '$2' && exec /bin/z`。

## 3. 端到端诱骗与执行链条

冒充 `DayNote` 笔记应用诱骗 Mac 用户下载 -> 凭有效 Apple Developer ID 签名直接绕过 Gatekeeper 默认拦截 -> 启动后经 `/tmp/daynote-helper-run.sh` 拉起 `zsh` 弹假系统密码框窃取钥匙串与钱包。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 结合签名主体信誉（个人新签 `OSMAN ASTUR`）与二进制内嵌 `/tmp/*.sh`+`chmod +x`+`exec /bin/zsh` 危险模板告警；`HSDR` 不盲信 Apple Developer ID，对任意签名应用落盘 `/tmp` 脚本后弹密码框或读钥匙串直接阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`low`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 可见明文均为签名/plist 串，无任何 UI 密码框文本；ground_truth 节选在 urls 处截断，需补证后 SG 方可评估，当前不可解。
- **落盘二进制精确校验**：`SHA-256 = f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f4cc6504711e4c7b/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.macho)

**实证复核摘要**：带苹果签名痕迹的 170,032 字节胖 Mach-O，ground_truth 仅暴露 Apple 证书链与 plist 明文，无 UI 密码框、无恶意 URL，签名主体不可核验；静态边界为不透明二进制，保守改判 silent_infostealer_dropper 并下调置信度至 low。

**本地磁盘实测证据锚点**：
- urls 全部指向 Apple 证书基础设施（如 hxxp://crl[.]apple[.]com/timestamp[.]crl0、hxxp://ocsp[.]apple[.]com/ocsp03-devid060）
- size=170032、printable_ratio=0.001、binary_string_count=697，除签名与 plist 片段外无行为明文

**自查纠偏记录（较旧版报告修正项）**：
- MD 称签名主体为 OSMAN ASTUR (8T6UCTT38A)，但 ground_truth 明文仅含 Apple CRL/OCSP/CA 端点，签名身份无法由节选核验
- MD attack_surface 标 Fake-Password-Modal，而 ground_truth 可见串无任何 UI 密码框命中；且节选在 urls 列表处截断，ui_pwd_hits/has_pwd_input 字段未呈现，需补证
<!-- CLAUDE_AUDIT_END -->

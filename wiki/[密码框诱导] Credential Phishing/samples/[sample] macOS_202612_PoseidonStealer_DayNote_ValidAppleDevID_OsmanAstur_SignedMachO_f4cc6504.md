---
type: sample-analysis
title: "macOS 2026-12-06 Poseidon Stealer 携带有效苹果开发者签名（Developer ID Application: OSMAN ASTUR (8T6UCTT38A)）伪装笔记应用 studio.daynote.app 实样"
track: "密码框诱导"
platform: "macOS"
family: "PoseidonStealer-AppleDevID-MachO"
sha256: "f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6"
sample_date: "2026-12-06"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f4cc6504711e4c7b/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.macho"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.zip"
parent_page: "[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密.md"
attack_surface: ["macOS-AppleDeveloperID-Signed-Malware", "macOS-Fake-Password-Modal"]
coercion_mechanisms: ["forged-daynote-macos-notes-app-lure"]
evasion_techniques: ["valid-apple-developer-id-osman-astur-8t6uctt38a", "tmp-daynote-helper-run-sh-zsh-exec"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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

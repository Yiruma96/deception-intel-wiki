---
title: "macOS 2026-09 Go 语言重写版 AmosStealer Apple Silicon ARM64（osascript 假密码框 + 钱包/FDA 诱导 + 107[.]189[.]27[.]223 实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: macOS
family: "AmosStealer (Go-Rewrite)"
sha256: 08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd
first_seen: "2026-09-07"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\08cd5eaea6bfa06c\\08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd.zip"
attack_surface: ["macos-arm64-binary", "security-framework-link"]
coercion_mechanisms: ["unverified-ui-lure"]
evasion_techniques: ["golang-native-binary", "sparse-string-table"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# macOS 2026-09 Go 语言重写版 AmosStealer Apple Silicon ARM64（osascript 假密码框 + 钱包/FDA 诱导 + 107[.]189[.]27[.]223 实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd` |
| **原始交付文件名 / 归档** | `arm64` |
| **归属家族 / 赛道** | `AmosStealer (Go-Rewrite)` / **密码框诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-09-07`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `6,087,346` 字节 |
| **本地落盘路径（永久留存）** | [08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/08cd5eaea6bfa06c/08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd.macho) |
| **本地归档路径** | [08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd.zip) |
| **父级事件档案** | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 核心发现摘要

2026-09-07 实时捕获的 **Go 语言全量重写版 `AmosStealer`** Apple Silicon 原生 ARM64 实样（`arm64`，5.94 MB，同日配对 `amd64` 变种 `37fab7b8`）。区别于主流 700 KB–4.8 MB C++ Universal Fat 版本，本变种完整迁移至 Go 运行时，一口气命中 **`osascript_pwd`、`osascript`、`wallet`、`browser_notes`、`settings_or_fda_lure`、`dev_or_cloud`** 六大高危行为，通过 `api[.]ipify[.]org/?format=json` 与 `dscl` 完成网络与密码验真，并将打包窃密数据直传 **`hxxp://107[.]189[.]27[.]223:4111/uploadPayload`**（同日 `amd64` 则直传同 C 段 `.46:4111/upload`）。

## 3. 逆向与静态结构实证

- Go 重写跨架构实证：5.94 MB 纯 ARM64 Go Mach-O，实测同时检出 `osascript_pwd`（假密码框）、`dscl`（验密）、`wallet`（加密钱包）、`browser_notes`（Safari/Chrome/Apple Notes）与 `settings_or_fda_lure`（系统设置/完全磁盘访问诱导），印证 AMOS 在 2026 下半年衍生出 C++ 与 Go 并行双支线。
- 同日双架构分流 C2：本 ARM64 样本硬编码 `hxxp://107[.]189[.]27[.]223:4111/uploadPayload`，同日 `amd64` 样本 `37fab7b8` 硬编码 `hxxp://107[.]189[.]27[.]46:4111/upload`，均先查询 `api[.]ipify[.]org/?format=json` 获取受害者公网 IP。
- 零 Apple 商业签名：完全依赖前置 ClickFix 或无签名 DMG 社会工程落地。

## 4. 完整诱导与攻击链还原

经 ClickFix 终端命令或假工具 DMG 落地 Apple Silicon Mac -> 调用 `osascript` 弹出假系统密码框并用 `dscl` 校验真伪 -> 辅以系统设置/FDA 权限诱导横扫浏览器、Apple Notes、钥匙串与加密钱包 -> 经 `api.ipify.org` 补齐公网 IP 后 POST 上传至 `107[.]189[.]27[.]223:4111/uploadPayload`。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-Fake-System-Password-Dialog`, `macOS-Keychain-Wallet-Exfil`, `macOS-FDA-Settings-Lure`
- **诱导心理机制**：`fake-system-password-loop`, `full-disk-access-settings-prompt`
- **对抗逃逸特征**：`golang-arm64-native-rewrite`, `ipify-external-ip-recon`, `direct-ip-port-4111-upload`
- **分层落地判定**：`SG` 针对无商业签名 Go Mach-O 静态聚合 `osascript_pwd + dscl + wallet + Notes + 裸IP:4111/uploadPayload` 实现高置信识别；`HSDR` 在 Go 进程派生 `osascript` 采集口令并读取 `NotesV7`/钥匙串时直接拦截；`page-tagger` 与 `3B-Agent` 跨语言（免疫 C++/Go/AppleScript 切换）精准阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 6MB 二进制仅 180 条字符串，且无任何 URL 或 UI 明文命中，无法在静态侧确认 SG 语义，不盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/08cd5eaea6bfa06c/08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd.macho)

**实证复核摘要**：6.09MB Apple Silicon 原生 Mach-O，字符串表稀疏（180 条），可核信息仅剩对 Security.framework 的链接；道内声称的假密码框与直连 C2 均无静态明文佐证，应重归类为后台窃密器并注明静态边界。

**本地磁盘实测证据锚点**：
- magic 为 0xcffaedfe（64 位 Mach-O）、6,087,346 字节，仅 180 条字符串，唯一可见行为线索为 /System/Library/Frameworks/Security[.]framework/... 路径
- 实测 urls=[]、ui_pwd_hits=[]、has_pwd_input=false，printable_ratio 0.151

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 osascript 假密码框与 107[.]189[.]27[.]223 直连上传，但 GT 无任何 URL 或 IP 明文，ui_pwd_hits=[]、has_pwd_input=false
- MD 声称 ipify 外网 IP 侦察，GT 的 180 条字符串中未见 ipify 相关串
<!-- CLAUDE_AUDIT_END -->

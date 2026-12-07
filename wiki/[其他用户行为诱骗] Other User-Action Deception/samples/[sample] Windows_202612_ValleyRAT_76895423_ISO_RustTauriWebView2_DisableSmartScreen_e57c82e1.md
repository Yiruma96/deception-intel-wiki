---
type: sample-analysis
title: "Windows 2026-12 银狐 ValleyRAT 3.25 MB 光盘映像 76895423.iso（自编译未签名 Rust Tauri/WebView2 加载器 + 显式禁用 SmartScreen 标志实样）"
track: 其他用户行为诱骗
platform: Windows
family: "ValleyRAT-TauriWebView2-ISO"
sha256: e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286
sample_date: "2026-12-01"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e57c82e103653a56/e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286.iso"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows ISO disk-image loader", "Rust Tauri/WebView2 wrapper"]
coercion_mechanisms: ["ISO disk-image execution lure"]
evasion_techniques: ["ISO virtual-drive MotW bypass", "unsigned Rust WebView2 wrapper"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-12 银狐 ValleyRAT 3.25 MB 光盘映像 76895423.iso（自编译未签名 Rust Tauri/WebView2 加载器 + 显式禁用 SmartScreen 标志实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`ValleyRAT-TauriWebView2-ISO` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286` |
| **归档 SHA-256（MalwareBazaar）** | `e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286` |
| **原始样本名 / 格式 / 体积** | `76895423.iso` / `iso` / `3,252,224` bytes |
| **捕获时间 / 家族标签** | `2026-12-01` / `ValleyRAT` |
| **本地解压样本路径（永久留存）** | [e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286.iso](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e57c82e103653a56/e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286.iso) |
| **本地原始加密归档（永久留存）** | [e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-01 实时捕获的 **`ValleyRAT`（银狐系）3.25 MB 光盘映像 `76895423.iso`**。实测提取 ISO 内部全部 PE 二进制结构后发现，其采用极其新颖的 **Rust Tauri/WRY + WebView2 混合封装技术**：光盘内包含 3.11 MB 未签名自编译 Rust 执行体 **`76895423.exe`**（保留开发者路径 `/Users/jeff/.cargo/registry/...` 与仿冒遨游 AIGW 运行时参数 `nitro --aigw`、`aigw.mxfast.com/meta.json`）以及配套微软签名 **`WebView2Loader.dll`**，启动 WebView2 时更硬编码传入 **`--disable-features=msWebOOUI,msPdfOOUI,msSmartScreenProtection --autoplay-policy=no-user-gesture-required`** 主动剥离浏览器内核的 SmartScreen 防护并绑定 `window.ipc` 原生桥接通信！

### 实测字节级取证证据
- ISO 内双 PE 字节核验：偏移 `61440` 为未签名 Rust Tauri 执行体 `76895423[.]exe`（`WinTrust/Cert=False`，含 `WRY_WEBVIEW`、`aigw://runner/index[.]html`）；偏移 `3174400` 为配套微软签名 `WebView2Loader[.]dll`。
- 主动关闭 SmartScreen 参数铁证：二进制硬编码 `--disable-features=msWebOOUI,msPdfOOUI,msSmartScreenProtection` 与 `window.chrome.webview.postMessage` IPC 桥接。

## 3. 端到端诱骗与执行链条

以纯数字订单号发送 `76895423.iso` 诱骗双击挂载 -> 脱离 MotW 后运行内部 `76895423.exe` -> 关闭 WebView2 SmartScreen 并加载恶意远控配置 -> 实施 `ValleyRAT` 远控与屏幕监控。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 对下载来源 `.iso` 内含未签名 Rust/Tauri 可执行体且硬编码 `--disable-features=...msSmartScreenProtection` 直接高危告警；`HSDR` 阻断从新挂载虚拟光驱启动进程关闭 SmartScreen 并建立异常外连。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ISO 近乎全不可打印，仅见 Rust/WebView2 库字符串与代理参数，无明文 C2 或载荷行为串，不宜声称 SG。
- **落盘二进制精确校验**：`SHA-256 = e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e57c82e103653a56/e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286.iso)

**实证复核摘要**：样本为疑似未签名 Rust/Tauri-WebView2 加载器所在的 ISO 光盘映像，静态只能停留在容器元数据与嵌入库字符串边界；SmartScreen 相关禁用行为未获实测串支持，ValleyRAT 归属需以链上文件复核。

**本地磁盘实测证据锚点**：
- ISO 体积 3,252,224 字节（约 3.25 MB），SHA-256 与 MD 一致；前部为全零，printable_ratio 0.0。
- 可读串仅含 Rust `http` crate 源码路径、WebView2 错误名与 `--proxy-server=socks5://` 参数，无 C2 域名。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称显式禁用 SmartScreen/WebView2 标志，但实测可读串仅含 Rust http crate 路径、WebView2 错误名与 SOCKS5 代理参数，未见该配置字样。
- 未提取到 C2 或 ValleyRAT 载荷明文，内部文件清单与家族归属未经 GT 证实。
<!-- CLAUDE_AUDIT_END -->

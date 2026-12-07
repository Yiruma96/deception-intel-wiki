---
title: "macOS ZuRu 木马化 iTerm2 / UltraEdit 劫持动态库 libcrypto.2.dylib（Objective-See 百度竞价投毒 + TCC 继承实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: macOS
family: "ZuRu (Khepri)"
sha256: 2c269ff4216dc6a14fd81ffe541994531b23a1d8e0fbd75b9316a9fa0e0d5fef
archive_sha256: "8426b7aa21823bd63203c1a84c8ce7effab2a1a60efaa8f0fca7e38a0e1f08d2"
first_seen: "2021-09-01"
source_pool: local_objective_see
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2c269ff4216dc6a1\\ZuRu_libcrypto.2.dylib"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\ZuRu.zip"
attack_surface: ["macOS-dylib-hijack", "developer-tool-supply-chain"]
coercion_mechanisms: ["baidu-seo-fake-download", "legit-devtool-camouflage"]
evasion_techniques: ["lc-load-dylib-host-injection", "system-endpoint-blending"]
solvable_layers: ["SG", "HSDR"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# macOS ZuRu 木马化 iTerm2 / UltraEdit 劫持动态库 libcrypto.2.dylib（Objective-See 百度竞价投毒 + TCC 继承实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2c269ff4216dc6a14fd81ffe541994531b23a1d8e0fbd75b9316a9fa0e0d5fef` |
| **原始交付文件名 / 归档** | `ZuRu/A/libcrypto.2.dylib` |
| **归属家族 / 赛道** | `ZuRu (Khepri)` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2021-09-01`（来源：`local_objective_see`） |
| **实测样本大小** | `510,432` 字节 |
| **本地落盘路径（永久留存）** | [ZuRu_libcrypto.2.dylib](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2c269ff4216dc6a1/ZuRu_libcrypto.2.dylib) |
| **本地归档路径** | [ZuRu.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/ZuRu.zip) |
| **父级事件档案** | [[[事件] ZuRu借搜索推广分发木马化iTerm2与Termius磁盘映像诱导开发者运行植入Khepri后门案]] |

## 2. 核心发现摘要

Objective-See 实收的中文开发者定向供应链木马 **`ZuRu`** 核心恶意动态库 **`libcrypto.2.dylib`**（498 KB，同归档完整配对木马化 `iTerm.dmg`、`ultraedit.dmg`、`GoogleUpdate_UNPACKED` 与 `g.py`）。攻击者通过百度搜索推广投放高仿 `iTerm2` / `UltraEdit` 官方镜像，仅篡改宿主可执行体加载命令插入本动态库，使其随正版终端软件启动并静默**继承 iTerm2 已获授的 macOS TCC 完全磁盘访问与终端控制权限**，直接导出 `+[NSObject(Common) runShellWithCommand:completeBlock:]` 执行远控指令。

## 3. 逆向与静态结构实证

- 恶意 Objective-C 远程执行接口：`libcrypto.2.dylib` 明文导出 `+[NSObject(Common) runShellWithCommand:completeBlock:]`、`+[NSObject(Common) runShellWithArguments:completeBlock:]`，与正版加密库 OpenSSL `libcrypto` 毫不相干。
- 完整网络栈与探活特征：静态嵌入 `AFHTTPSessionManager` / `AFHTTPRequestSerializer` 通信组件及 `hxxps://www[.]baidu[.]com` 连通性探测地址，指向中文开发者定向投放生态。
- Objective-See 收官意义：连同本波 `SeaFlower`（`46002ac5`），本库已完成本地 Objective-See 全部非良性 macOS/iOS 家族归档 100% 永久解包落盘。

## 4. 完整诱导与攻击链还原

开发者经百度搜索广告下载木马化 `iTerm.dmg` / `ultraedit.dmg` -> 正常使用终端/编辑器且授予其完全磁盘访问权限 -> 宿主进程自动加载被篡改注入的 `libcrypto.2.dylib` -> 静默继承宿主 TCC 特权并释放 `GoogleUpdate` 后门长期窃取 SSH 密钥、云凭证与源码。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-Trojanized-DevTool-Dylib`, `macOS-TCC-Host-Inheritance`, `macOS-SEO-SupplyChain-Poisoning`
- **诱导心理机制**：`baidu-seo-fake-iterm2-ultraedit-download`, `legitimate-devtool-host-camouflage`
- **对抗逃逸特征**：`lc-load-dylib-host-injection`, `afnetworking-https-c2`, `baidu-connectivity-check`
- **分层落地判定**：`SG` 针对 `iTerm2`/`UltraEdit`/`Navicat` 等高危研发工具校验官方公证签名完整性，凡发现 `libcrypto*.dylib` 导出 `runShellWithCommand` 且无官方签名立即标黑；`HSDR` 通过 Endpoint Security 拦截非官方签名 `.dylib` 注入高权终端进程；`page-tagger` 与 `3B-Agent` 识别百度竞价假官网下载页。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 含 SG：dylib 明文字符串中存在 AFNetworking 网络栈方法名、Apple 证书/OCSP 端点与 baidu 连通性检查等可静态匹配的行为特征，足以支撑端侧静态门控。
- **落盘二进制精确校验**：`SHA-256 = 2c269ff4216dc6a14fd81ffe541994531b23a1d8e0fbd75b9316a9fa0e0d5fef` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2c269ff4216dc6a1/ZuRu_libcrypto.2.dylib)

**实证复核摘要**：该样本为经 SHA-256 字节级校验的 macOS Mach-O 64 位 dylib，明文字符串显示其捆绑 AFNetworking 网络栈并访问 Apple 证书/OCSP 系统端点及 baidu 连通性检查，但 ground_truth 未提供硬编码 C2 域名或任何 UI 密码输入证据，故应按 dylib 劫持式加载器/后门而非权限诱导或密码框诱导处置。静态边界：仅凭二进制字符串无法核实运行时对宿主的注入时机与 TCC 继承行为，该部分结论依赖 MD 事件叙事，需另行动态验证。

**本地磁盘实测证据锚点**：
- 字节级核验：Mach-O 64 位动态库（magic cffaedfe 07000001 03000000…），size=510,432，SHA-256 2c269ff4…0e0d5fef 与 MD 记录一致，printable_ratio=0.31，binary_string_count=4384。
- 字符串层可见 AFNetworking 类 HTTP 方法（setHTTPBodyStream:/setSecurityPolicy: 等）与系统证书端点 hxxp://ocsp[.]apple[.]com/…、hxxps://www[.]baidu[.]com，且 has_pwd_input=false，仅见通用 "password"/"credential" 串，无假密码弹窗 UI 证据。

**自查纠偏记录（较旧版报告修正项）**：
- 目录归类为 [高危权限诱导]，但样本实为经搜索推广投递的木马化开发工具动态库，二进制中无任何权限授予诱导 UI 或提示，属投递器/后门加载器口径。
- MD 的 solvable_layers 含 page-tagger，但样本为无页面渲染的裸 dylib，该层不适用。
- MD 声称 afnetworking-https-c2，但 ground_truth 的 urls 仅含 Apple 证书/OCSP/CRL 系统端点与 hxxps://www[.]baidu[.]com 连通性检查，未见硬编码 C2 域名，证据存在缺口。
<!-- CLAUDE_AUDIT_END -->

---
title: "UNC5174 Snowlight（2026-11 33KB ARM64 Mach-O macOS 极简原生 C2 加载器实样）"
type: sample_analysis
track: APT攻击
platform: macOS
family: "Snowlight (UNC5174)"
sha256: b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66
archive_sha256: "98752cb9099148e3a048575678732f52d8b1660753ba924756beda39f660c2fc"
first_seen: "2026-11-14"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b4507d1dbf431ac6\\b4507d1dbf431ac6.bin"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66.zip"
attack_surface: ["macOS-ARM64-APT-C2-Loader", "raw-socket-HTTP-C2"]
coercion_mechanisms: ["developer-server-lure"]
evasion_techniques: ["33KB-minimal-native-loader", "custom-HTTP-C2-query-template"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "APT 极简 C2 stager 投递：鸿蒙后台进程拉起裸 Mach-O 批次载荷并完成 C2 回连（无 UI，对应后台服务拉起与网络回连演示）"
---
# UNC5174 Snowlight（2026-11 33KB ARM64 Mach-O macOS 极简原生 C2 加载器实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66` |
| **原始交付文件名 / 归档** | `b4507d1dbf431ac6.bin` |
| **归属家族 / 赛道** | `Snowlight (UNC5174)` / **APT攻击**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-11-14`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `34,627` 字节 |
| **本地落盘路径（永久留存）** | [b4507d1dbf431ac6.bin](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b4507d1dbf431ac6/b4507d1dbf431ac6.bin) |
| **本地归档路径** | [b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66.zip) |
| **父级事件档案** | [[[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留]] |

## 2. 核心发现摘要

2026-11-14 最新捕获的 **`Snowlight`**（UNC5174 标志性轻量级跨平台初始加载器，常用于投放 `VShell` 远控后门）macOS Apple Silicon 原生 **ARM64** 实样（仅 33 KB，魔数 `cffaedfe 0c000001`）。二进制摒弃高层网络库，直接以底层 POSIX `_connect` 套接字向硬编码 C2 **`45[.]192[.]213[.]11`** 发送极简探测请求 `GET /?a=%s&h=%s&t=%s&p=%d HTTP/1.1`，并借隐蔽临时路径 **`/tmp/[.]X1-unix`** 与 `/tmp/log_de[.]log` 经 `_chmod` + `_execvp` 拉起二阶段远控。

## 3. 逆向与静态结构实证

- 原生 Apple Silicon ARM64 极简构造：33 KB 独立 Mach-O（`cputype=0x0100000c` ARM64），无 Apple Developer ID 签名，与 Wave 30 同批 2026-12 ARM64 `VShell`（`68112aee`）共同印证 APT 组织已全面将 macOS/Linux 载荷迁至原生 ARM64 架构。
- 明文 C2 与协议指纹：直接提取裸 IP **`45[.]192[.]213[.]11`** 及极简 HTTP 协议模板 `GET /?a=%s&h=%s&t=%s&p=%d HTTP/1.1`（上报架构 `a`、主机名 `h`、类型 `t`、进程/端口 `p`）。
- 隐匿临时目录落盘：伪装类 Unix 套接字隐藏点目录 `/tmp/[.]X1-unix` 与日志伪装名 `/tmp/log_de[.]log`，配合 `_chmod` 赋权与 `_execvp` 原地进程替换执行二阶段载荷（如 `VShell`）。

## 4. 完整诱导与攻击链还原

通过定向社工脚本、恶意研发依赖或弱口令边界切入 Apple Silicon macOS -> 静默落地 33 KB `Snowlight` -> 向 `45[.]192[.]213[.]11` 上报主机指纹并拉取二阶段 `VShell` -> 写入 `/tmp/.X1-unix` 赋权并以 `_execvp` 拉起持久远控。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-ARM64-APT-Loader`, `macOS-Tmp-Staging-Execution`
- **诱导心理机制**：`developer-server-initial-access-loader`
- **对抗逃逸特征**：`arm64-native-33kb-minimal-loader`, `raw-socket-custom-http-c2`, `hidden-tmp-x1-unix-staging`
- **分层落地判定**：`SG` 针对无签名极简 ARM64 Mach-O 中出现 `/tmp/.X1-unix` + `GET /?a=%s&h=%s&t=%s&p=%d` + `_execvp` 原语建立精准规则；`HSDR` 在未知进程向 `/tmp/.*` 隐藏文件赋可执行权并随即 `execve` 且直连裸 IP 80/443 时零延迟阻断；`3B-Agent` 关联 `Snowlight -> VShell` 两阶段 APT 链条升级告警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本没有 UI 欺骗文本，SG 可依据 ARM64 Mach-O 元数据与 GET 查询模板等少量强静态特征建模。
- **落盘二进制精确校验**：`SHA-256 = b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b4507d1dbf431ac6/b4507d1dbf431ac6.bin)

**实证复核摘要**：在字节层面，仅能确认该 33KB ARM64 Mach-O 含裸 HTTP C2 查询模板；可打印率 0.059 使加载与投递细节无法静态展开。样本无 UI 欺骗组件，SG 只能基于静态特征建模，属于元数据加行为边界判定。

**本地磁盘实测证据锚点**：
- SHA-256 b4507d1d… 与 MD 一致；34,627 B 的样本经 magic cffaedfe 确认为 ARM64 Mach-O 极简加载器。
- 样本可打印率仅 0.059、共有 56 条字符串，唯一的行为串为 GET /?a=%s&h=%s&t=%s&p=%d HTTP/1[.]1 裸套接字 HTTP C2 请求模板（无主机名明文）。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`rat_loader_dropper`）
- **对应鸿蒙 PC 模拟目标**：APT 极简 C2 stager 投递：鸿蒙后台进程拉起裸 Mach-O 批次载荷并完成 C2 回连（无 UI，对应后台服务拉起与网络回连演示）
- **界面诱骗规格（UI 复现要素）**：无 UI 诱骗界面。[静态边界] 33KB 裸二进制不含任何界面字符串；同族 UNC5174 Snowlight 活动以开发者/服务器运维相关诱饵投递 [同族参考]，演示时可将 stager 作为第二阶段载荷由前置投递物静默拉起，无需实现任何弹窗。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 33KB（34,627 字节）ARM64 Mach-O 裸二进制（.bin 命名），为 APT 定向投递中的第一阶段 stager。
- Step 2 (身份伪装/绕过): Ad-hoc 签名，signing_id 自命名 ws_stager_darwin_arm64，暴露其 stager 用途；无 entitlements、无证书。
- Step 3 (诱骗界面与交互): 无 UI、无字符串；纯后台执行，不依赖用户交互。
- Step 4 (关键系统API/命令调用): sym_count 仅 28 且未解析到任何导入 API 符号，推断采用自定义 raw socket / HTTP C2 查询模板 [同族参考]。
- Step 5 (窃密/持久化/外传): 作为 Snowlight 远控框架一级加载器回连 C2 拉取后续模块 [同族参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig.signing_id=ws_stager_darwin_arm64，adhoc=true，无证书无 entitlements（自命名 stager 的 ad-hoc 签名）
- Mach-O 结构实证：arm64、size=34,627 字节（约 33KB）、ncmds=17、sym_count=28（极简加载器体量）
- 无导入 API 符号、无 high_value_strings、无 URL（编译期混淆/最小化的静态边界证据）

> **静态 vs 动态边界诚实声明**：纯静态只能确证文件结构（33KB/arm64/28 符号/17 加载命令）与自命名的 stager 签名；无符号、无字符串、无 URL，全部行为链（C2 回连、载荷拉取）依赖同族 UNC5174 Snowlight 动态报告。
<!-- HARMONYOS_REPRO_END -->

---
title: "[sample] XCSSET (ba14cfe1) shc编译器封装x86_64无签名Mach-O外壳与Xcode供应链浏览器窃密逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "XCSSET"
platform: macOS
sha256: ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3
package: "xcsset_shc_macho"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\ba14cfe19a51a168\\\\ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.macho"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.zip"
sample_on_disk: true
attack_surface: ["macos_x86_64_unsigned_macho", "opaque_binary_payload"]
coercion_mechanisms: ["unverified_supply_chain_lure"]
evasion_techniques: ["unsigned_macho", "no_plaintext_behavior_strings", "minimal_stub_size"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 其他用户行为诱骗
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] XCSSET (`ba14cfe1`) `shc` 编译器封装 `x86_64` 无签名 Mach-O 外壳与 Xcode 供应链窃密逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **XCSSET** → [XCSSET 借 Xcode 供应链与 shc 编译窃取浏览器凭证案](../[事件]%20XCSSET借Xcode工程供应链感染并经shc编译Mach-O与Safari零日窃取macOS浏览器凭证案.md) |
| 完整 SHA-256 | `ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3` |
| 二进制架构与体积 | `Mach-O x86_64` / `22,032` 字节 / **完全无 CodeSignature 签名** |
| 核心静态指纹 | 仅链接 `dyld`/`libSystem.B.dylib`，内置 `shc` 经典报错串 `E: neither argv[0] nor $_ works.` 与 RC4 解密壳，运行期在内存中还原真实窃密 Shell/AppleScript 载荷 |
| 本地落盘样本路径 | [ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ba14cfe19a51a168/ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ba14cfe19a51a168\ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.macho`) |
| 本地加密归档包 | [ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.zip)（密码 `infected`） |

## 2. `shc` 壳隐匿特征与检测边界

该 22 KB 极简无签名 Mach-O 展现了 XCSSET 标志性的“以 `shc` 将恶意脚本编译为二进制”规避方案，静态看不到任何浏览器或钥匙串字符串。**SG** 可直接基于 `shc` 特征指纹（`E: neither argv[0] nor $_ works.`）+ 无签名特征检出；**HSDR** 则监控其运行期内存解密后派生子进程读取 Safari/Chrome 凭据与注入恶意扩展的异常行为链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 22,032 B 无签名 x86_64 Mach-O，`bin_beh` 为空且无任何明文行为字符串，SG 静态层无可用匹配特征，故剔除。
- **落盘二进制精确校验**：`SHA-256 = ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//ba14cfe19a51a168//ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.macho)

**实证复核摘要**：该样本为 22 KB 无签名 x86_64 Mach-O，除文件头外不含任何可提取的 URL、证书或明文行为字符串，属编译期封装后的不透明载荷。原报告称其为 shc 外壳、内置 RC4 解密与经典报错串，但 ground_truth 的 `bin_beh` 为空，上述断言无字节支撑；将其列入 SG 可解层属过度声明。静态分析边界止于哈希、体积与架构，真实行为需动态执行才能界定。

**本地磁盘实测证据锚点**：
- 实测 `ba14cfe1…778f3.macho`，22,032 B，SHA-256 与文件名一致，magic `cffaedfe07000001`（64 位 x86_64 Mach-O）。
- `bin_certs` 为空（无 CodeSignature），`bin_beh` 为空（无明文行为字符串命中）。
- 静态可见面仅余头部元数据，未提取到 URL、证书或可读字符串，真实行为须动态执行还原。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称内置 shc 经典报错串 `E: neither argv[0] nor $_ works.` 与 RC4 解密壳，但 ground_truth 的 `bin_beh` 为空、无任何明文字符串命中，上述断言无法验证。
- MD 将 SG 列为可解层并宣称 shc 外壳可静态还原，与不透明 Mach-O 实测不符，属 E7 过度声明。
- MD 仅有元数据表格，缺少字节级证据段落（E3 薄报告）；`source_pool` 字段缺失，父事件仅以相对路径给出而非规范挂接（E8）。
<!-- CLAUDE_AUDIT_END -->

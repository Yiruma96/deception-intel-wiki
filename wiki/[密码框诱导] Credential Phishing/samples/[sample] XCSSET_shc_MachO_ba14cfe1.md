---
title: "[sample] XCSSET (ba14cfe1) shc编译器封装x86_64无签名Mach-O外壳与Xcode供应链浏览器窃密逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "XCSSET"
platform: "macOS"
sha256: "ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3"
package: "xcsset_shc_macho"
parent_event: "../[事件] XCSSET借Xcode工程供应链感染并经shc编译Mach-O与Safari零日窃取macOS浏览器凭证案.md"
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ba14cfe19a51a168\\ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.zip"
sample_on_disk: true
attack_surface: ["macos_xcode_supply_chain", "macos_browser_credential_theft", "macos_shc_compiled_shell"]
coercion_mechanisms: ["xcode_build_phase_silent_trigger"]
evasion_techniques: ["shc_shell_to_macho_obfuscation", "unsigned_macho_x86_64", "minimal_22kb_stub"]
solvable_layers: ["SG", "HSDR"]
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

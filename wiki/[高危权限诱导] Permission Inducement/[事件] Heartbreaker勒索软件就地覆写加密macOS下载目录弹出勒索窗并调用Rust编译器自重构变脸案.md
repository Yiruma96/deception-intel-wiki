---
title: "[事件] Heartbreaker勒索软件就地覆写加密macOS下载目录弹出勒索窗并调用Rust编译器自重构变脸案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-98B"
ui_self_check: "Mac用户误运行伪装二进制后，下载目录（Downloads）内的全部文件被就地截断加密为.heartbreaker后缀并弹出索要比特币的恐吓窗口，随后木马更在后台试图调用或安装Rust编译器重新编译自身源码以变换哈希指纹。"
---

# [事件] Heartbreaker勒索软件就地覆写加密macOS下载目录弹出勒索窗并调用Rust编译器自重构变脸案

## 0. §四.4 界面诱骗一句话自检
> Mac用户误运行伪装二进制后，下载目录（Downloads）内的全部文件被就地截断加密为.heartbreaker后缀并弹出索要比特币的恐吓窗口，随后木马更在后台试图调用或安装Rust编译器重新编译自身源码以变换哈希指纹。

## 1. 事件摘要与核心载体
Objective-See与Spectrum Security于2026年10月联合剖析VirusTotal全引擎零检出的自重构（Metamorphic）macOS勒索软件Heartbreaker：受害者被诱导运行初始Mach-O样本后，程序首先调用`mimicore::add_to_startup()`注册`RunAtLoad` LaunchAgent开机自启，随即递归遍历当前进程默认可读写的`~/Downloads`目录，就地截断覆写原文件并采用AES-256-GCM加密重命名为`.heartbreaker`，在桌面生成`README.txt`且弹出恐吓式GUI勒索窗口索要0.003 BTC；更罕见的是，加密完成后木马尝试调用本机`cargo`/`rustc`（若未安装甚至试图静默下载安装Rust工具链）基于内嵌源码现场重新编译替换自身二进制以彻底改变静态哈希——但仍被基于Endpoint Security高熵文件写关闭事件的通用行为启发式机制秒级挂起拦截。

## 2. 端侧交互行为链（4 阶段）
1. 诱导Mac用户运行零检出伪装二进制，第一时间写入`RunAtLoad` LaunchAgent确保持久化重入加密新下载文件 → 2. 遍历用户`~/Downloads`目录就地截断原文件并用AES-256-GCM覆写加密为`.heartbreaker`后缀，避免新建副本触发常规监控 → 3. 在桌面投放勒索信并弹出图形化恐吓警告窗口勒索比特币赎金 → 4. 后台检测并调用`cargo/rustc`（缺失时自动拉取安装Rust环境）对内置源码执行投递后重编译自替换，企图抹除静态哈希特征

## 3. 权威披露原话与界面诱骗信号
> Objective-See与Spectrum Security于2026年10月分析指出，零检出的macOS勒索软件Heartbreaker在写入LaunchAgent后就地截断加密Downloads目录文件并弹出图形勒索窗口，随后甚至尝试安装调用Cargo与Rust编译器从内嵌源码重新编译替换自身，但仍可被Endpoint Security高熵改写行为检测精准阻断。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层依托macOS Endpoint Security监控非受信进程高频触发文件截断与高信息熵（High-Entropy）就地写关闭事件立即冻结进程，并拦截非研发终端异常自动拉取Rust工具链执行自编译替换的行为。

## 5. 权威一手信源
- [Heartbreaker: Analyzing Metamorphic macOS Ransomware & Endpoint Security Entropy Detection - Objective-See](https://objective-see.org/blog/blog_0x8A.html)
- [Heartbreaker macOS Ransomware Threat: In-Place Downloads Encryption & Rust Self-Rebuild - Spectrum Security](https://www.spectrum.security/threats/heartbreaker-macos-ransomware)

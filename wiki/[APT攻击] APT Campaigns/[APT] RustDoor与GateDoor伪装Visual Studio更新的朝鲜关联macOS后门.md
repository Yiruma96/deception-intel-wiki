---
title: "[APT] RustDoor与GateDoor伪装Visual Studio更新的朝鲜关联macOS后门"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-37B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "全球/加密行业"
date: "2024-09"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-37B"
  - "APT"
---

# [APT] RustDoor与GateDoor伪装Visual Studio更新的朝鲜关联macOS后门

## 1. 事件摘要与核心载体
Bitdefender 与 Jamf 2024 年先后披露 Rust 编写的 FAT Mach-O macOS 后门 RustDoor，伪装为 Visual Studio 更新程序并通过 LinkedIn 加密招聘编程题定向投递；其伴生模块 `VisualStudioHelper` 冒充 Visual Studio 弹出假系统密码框窃取口令、文件与浏览器扩展数据。

## 2. 端侧交互行为链（4 阶段）
1. 经假冒 Visual Studio 更新或 LinkedIn 招聘面试题诱骗下载 FAT Mach-O 二进制 → 2. 执行系统环境、网络端口与 LaunchAgents 侦察 → 3. 伴生模块冒充 Visual Studio 弹出假密码框套取登录密码 → 4. 窃取敏感文件与 Chrome 扩展数据并建立持久化后门。

## 3. 权威披露原话与诱骗信号
> The backdoor seems to impersonate a Visual Studio update, and all identified files are distributed directly as FAT binaries with Mach-O files for both x86_64 Intel and ARM architectures.

## 4. 3B Agent 端侧防御与检测要点
IDE 更新须通过官方内置渠道获取，外部面试代码须在隔离虚拟机运行；端侧拦截未签名伪装开发工具弹窗索要管理员密码的行为。

## 5. 权威一手信源
- [Bitdefender Labs: New macOS Backdoor Written in Rust (RustDoor)](https://www.bitdefender.com/en-au/blog/labs/new-macos-backdoor-written-in-rust-shows-possible-link-with-windows-ransomware-group)
- [Jamf Threat Labs: Targeted macOS Attacks Amid FBI Warnings](https://www.jamf.com/blog/jamf-threat-labs-observes-targeted-attacks-amid-fbi-warnings/)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_RustDoor_VSUpdaterPatch_5763ab1c|[sample] APT_RustDoor_VSUpdaterPatch_5763ab1c（朝鲜关联RustDoor 6.96MB Universal Fat Rust后门：假Visual Studio补丁+PDF诱饵脚本+硬编码C2）]]（`sha256:5763ab1ccadc` · 本地实样已落盘）

- [`[sample] RustDoor_DPRK_localfile_baa676b6.md`](./samples/%5Bsample%5D%20RustDoor_DPRK_localfile_baa676b6.md) — DPRK 朝鲜 APT Rust Mach-O 实测（内嵌 JSON 动态劫持 Visual Studio / Chrome / **Lark 飞书** / Finder 应用图标 + 150 秒单按钮 `Continue` 假密码框 + Safari Cookies + `.pem/.ppk/.rdp` 私钥窃密）

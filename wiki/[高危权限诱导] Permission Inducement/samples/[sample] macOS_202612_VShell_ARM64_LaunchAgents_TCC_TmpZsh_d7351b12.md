---
title: "macOS 2026-12 VShell ARM64 后门（LaunchAgents/LaunchDaemons 双持久化 + TCC/Cookies 探测 + /tmp/zsh 隐匿实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "macOS"
family: "VShell-macOS-Backdoor"
sha256: "d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe"
first_seen: "2026-12-06"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d7351b123902f7fc\d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.zip"
parent_page: "[APT] CloudMensis伪装macOS系统WindowServer探测十五项TCC隐私权限并持续截屏键盘监听.md"
attack_surface: ["macOS-LaunchAgent-Persistence", "macOS-TCC-Privacy-Access", "macOS-MachO-Backdoor"]
coercion_mechanisms: ["fake-mac-tool-or-clickfix-terminal-drop"]
evasion_techniques: ["arm64-macho-cffaedfe-go-garble", "tmp-hidden-dotfile-and-tmp-zsh-masquerade", "dual-launchagents-launchdaemons-persistence"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# macOS 2026-12 VShell ARM64 后门（LaunchAgents/LaunchDaemons 双持久化 + TCC/Cookies 探测 + /tmp/zsh 隐匿实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe` |
| **归档 SHA-256（MalwareBazaar）** | `d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe` |
| **原始文件名 / 类型** | `vshell_47_100_183_95_m64_d7351b123902.macho` / `macho`（`7,495,858` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `macOS` / `VShell-macOS-Backdoor` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `arm64, Mach-O, macho, macOS, op-2026-023, VShell` |
| **本地解包实样路径** | [d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d7351b123902f7fc/d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d7351b123902f7fc\d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.macho`) |
| **本地原始加密归档路径** | [d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.zip`) |
| **挂载父页面** | [[[APT] CloudMensis伪装macOS系统WindowServer探测十五项TCC隐私权限并持续截屏键盘监听]] |

## 2. 实样深度逆向摘要

2026-12-06 实时捕获的 7.49 MB Apple Silicon ARM64 Mach-O（`0xcffaedfe`）**`VShell` macOS 后门**（`vshell_47_100_183_95_m64`）。相较同日无持久化的精简内存版，本变种完整集成 `LaunchAgents` 与 `LaunchDaemons` 双层开机自启、macOS `Security.framework` 与 `TCC`/浏览器 `cookies` 探测，并将交互式反弹 Shell 与隐藏状态文件伪装在 **`/tmp/[.]%s`** 与 **`/tmp/zsh`** 路径下以规避常规进程与文件监控。

## 3. 二进制 / 静态结构硬证据

- **文件类型与大小**：`macho` / `7,495,858` 字节（Magic: `0xcffaedfe`）
- **关键静态/行为命中**：`launchagents, launchdaemons, tcc, cookies, bash, zsh`
- **提取网络指标（已去活）**：URL `hxxp://integerinvalidlogginglookup, hxxp://nginx[.]com/, hxxp://nginx[.]org/` | IP `1[.]1[.]1[.]1, 1[.]3[.]1[.]1, 2[.]2[.]1[.]1`
- 完整 ARM64 Mach-O 静态特征：链接 `/System/Library/Frameworks/Security.framework/Versions/A/Security`，符号串命中 `launchagents`、`launchdaemons`、`tcc`、`cookies`、`/tmp/[.]%s`、`/tmp/zsh`。
- 面向国内与跨境多平台云主机/办公 Mac 的 Go 远控体系：文件名直指回连节点 `47[.]100[.]183[.]95`（阿里云段），印证云上肉鸡中转模式。

## 4. 真实诱导与攻击链还原

经钓鱼下载/ClickFix 终端粘贴落地并剥离隔离属性 -> 启动后写 `LaunchAgents`/`LaunchDaemons` 持久化 -> 依托 `/tmp/zsh` 建立加密反向 Shell 并回传系统凭据与 Cookies。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对未公证 Go ARM64 Mach-O 含 `/tmp/[.]%s` + `LaunchAgents/LaunchDaemons` + `Security.framework` 特征静态告警；`HSDR` 在非官方应用写入 `LaunchAgents` 或由 `/tmp/` 派生交互式 `zsh` 时拦截。

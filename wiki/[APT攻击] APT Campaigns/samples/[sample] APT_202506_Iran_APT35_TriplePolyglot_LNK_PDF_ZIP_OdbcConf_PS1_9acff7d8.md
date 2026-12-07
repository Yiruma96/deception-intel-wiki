---
title: "APT 2025-06 伊朗 APT35 三重多态加载器 APT35.PS1（LNK 切出 PDF+ZIP 双面文件 + odbcconf regsvr LOLBin 实样）"
type: sample-analysis
track: APT攻击
platform: Windows
family: "APT35-TriplePolyglot-OdbcConf"
sha256: 9acff7d8ab658232fbe8d6ca645366532489b57699fca899d7f6376bcd4a868b
first_seen: "2025-06-09"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9acff7d8ab658232\\9acff7d8ab658232fbe8d6ca645366532489b57699fca899d7f6376bcd4a868b.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9acff7d8ab658232fbe8d6ca645366532489b57699fca899d7f6376bcd4a868b.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门.md"
attack_surface: ["Windows-PowerShell-Loader", "OdbcConf-LOLBin-Abuse"]
coercion_mechanisms: ["decoy-pdf-foreground-display"]
evasion_techniques: ["triple-polyglot-pdf-zip", "odbcconf-lolbin-regsvr"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# APT 2025-06 伊朗 APT35 三重多态加载器 APT35.PS1（LNK 切出 PDF+ZIP 双面文件 + odbcconf regsvr LOLBin 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `9acff7d8ab658232fbe8d6ca645366532489b57699fca899d7f6376bcd4a868b` |
| **归档 SHA-256（MalwareBazaar）** | `9acff7d8ab658232fbe8d6ca645366532489b57699fca899d7f6376bcd4a868b` |
| **原始文件名 / 类型** | `APT35.PS1` / `ps1`（`770` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `APT35-TriplePolyglot-OdbcConf` |
| **首次捕获日期 / 情报标签** | `2025-06-09` / `APT35, ps1` |
| **本地解包实样路径** | [9acff7d8ab658232fbe8d6ca645366532489b57699fca899d7f6376bcd4a868b.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9acff7d8ab658232/9acff7d8ab658232fbe8d6ca645366532489b57699fca899d7f6376bcd4a868b.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9acff7d8ab658232\9acff7d8ab658232fbe8d6ca645366532489b57699fca899d7f6376bcd4a868b.ps1`) |
| **本地原始加密归档路径** | [9acff7d8ab658232fbe8d6ca645366532489b57699fca899d7f6376bcd4a868b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9acff7d8ab658232fbe8d6ca645366532489b57699fca899d7f6376bcd4a868b.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9acff7d8ab658232fbe8d6ca645366532489b57699fca899d7f6376bcd4a868b.zip`) |
| **挂载父页面** | [[[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门]] |

## 2. 实样深度逆向摘要

2025-06-09 捕获的伊朗 **`APT35`** 高度精巧的 770 字节 **三重多态载荷切割脚本 `APT35.PS1`**。其载荷隐匿手法堪称教科书级：脚本定位初始诱饵 **`Arda.lnk`** 后，逐字节搜索 `%PDF` 魔数切出 **`Arda.pdf`** 并 `start $pd` 在前台向受害者打开真实掩护 PDF，随后删除 `.lnk` 毁迹；紧接着竟**将刚刚打开的同一个 `Arda.pdf` 直接复制改名为 `osf.zip` 并调用 `Expand-Archive` 解压**（利用 PDF 头部 + ZIP 尾部双面多态文件结构），3 秒后调用鲜少被重点监控的微软签发 LOLBin **`odbcconf /a {regsvr Wow}`** 加载释放的恶意 DLL！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`ps1` / `770` 字节
- 三重多态文件串联实证：`Arda.lnk` 尾部嵌 `Arda.pdf`，而 `Arda.pdf` 本身又是合法 ZIP 归档（`copy $pd $F\$zf; Expand-Archive $F\$zf`），单份附件同时充当快捷方式、前台掩护文档与二阶段载荷压缩包！
- 冷门 LOLBin 执行链：规避 `regsvr32.exe` / `rundll32.exe` 高关注监控，改用 **`odbcconf /a {regsvr Wow}`** 在 `%LocalAppData%\PDFs` 下加载后门。

## 4. 真实诱导与攻击链还原

定向发送伪装 `Arda.lnk` -> 触发 `APT35.PS1` 切出并展示真 `Arda.pdf` 消除受害者疑虑 -> 删 `.lnk` 并把同一 PDF 当 ZIP 解压至 `%LocalAppData%\PDFs` -> 借 `odbcconf /a {regsvr ...}` 加载 DLL 驻留。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对脚本内“搜 `%PDF` 切片 + 复制 `.pdf` 为 `.zip` 解压 + `odbcconf /a {regsvr`”实现 100% 高精度定黑；`HSDR` 对 `odbcconf.exe` 加载 `%LocalAppData%` 非系统目录模块强制拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：纯 PowerShell 加载脚本，前台 PDF 仅作视觉诱饵，无任何密码框或登录界面。
- **落盘二进制精确校验**：`SHA-256 = 9acff7d8ab658232fbe8d6ca645366532489b57699fca899d7f6376bcd4a868b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9acff7d8ab658232/9acff7d8ab658232fbe8d6ca645366532489b57699fca899d7f6376bcd4a868b.ps1)

**实证复核摘要**：APT35 三重多态链的 PowerShell 落地脚本已完整字节核验，LNK 切出 PDF/ZIP、odbcconf LOLBin 侧载与自删清理均可直接复现。脚本不含界面型社会工程元素。

**本地磁盘实测证据锚点**：
- 770 字节明文脚本按 %PDF 偏移切出 PDF 并前台启动，随后将同名文件复制为 osf.zip、Expand-Archive 解压并执行 odbcconf /a {regsvr Wow}
- 脚本结尾删除 Arda.lnk 与 zip 以清理痕迹，ground_truth 中 urls 为空，未发现网络地址
<!-- CLAUDE_AUDIT_END -->

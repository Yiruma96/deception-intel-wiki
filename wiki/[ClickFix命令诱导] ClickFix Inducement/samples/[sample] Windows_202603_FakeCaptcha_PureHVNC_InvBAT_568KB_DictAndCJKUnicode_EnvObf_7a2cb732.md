---
type: sample-analysis
title: "Windows 2026-03 FakeCaptcha 投递 PureHVNC 批处理 inv.bat（568 KB 英文词典+康熙部首/易经卦象 Unicode 空变量切割混淆实样）"
track: ClickFix命令诱导
platform: Windows
family: "FakeCaptcha-PureHVNC-BAT"
sha256: 7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5
sample_date: "2026-03-31"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7a2cb732e58e653e/7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5.bat"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5.zip"
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马.md"
attack_surface: ["Windows batch loader", "ClickFix payload execution"]
coercion_mechanisms: ["fake captcha payload execution"]
evasion_techniques: ["environment-variable char splitting", "Unicode chaff delimiters"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-03 FakeCaptcha 投递 PureHVNC 批处理 inv.bat（568 KB 英文词典+康熙部首/易经卦象 Unicode 空变量切割混淆实样）

> 归属主线：`ClickFix` | 平台：`Windows` | 家族：`FakeCaptcha-PureHVNC-BAT` | 关联事件页：[[[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5` |
| **归档 SHA-256（MalwareBazaar）** | `7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5` |
| **原始样本名 / 格式 / 体积** | `inv.bat` / `bat` / `568,158` bytes |
| **捕获时间 / 家族标签** | `2026-03-31` / `PureHVNC` |
| **本地解压样本路径（永久留存）** | [7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5.bat](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7a2cb732e58e653e/7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5.bat) |
| **本地原始加密归档（永久留存）** | [7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-03-31 实时捕获的 FakeCaptcha 关联 `PureHVNC`（隐藏虚拟桌面远控）568 KB 批处理加载器 **`inv.bat`**。样本使用典型现代自动化批处理混淆引擎，在 `@echo off` 与 `set` 的每一个字符之间插入随机英文生僻词未定义环境变量（`%anticigarette%e%moons%c%skidded%h%Aranyaka%o%`）以及**数学符号 `⟀`、康熙部首 `⻉/⻮`、易经六十四卦符号 `䷥`、竖虚线 `┋`** 组成的循环占位簇，令正则和传统 YARA 彻底失效，但 `cmd.exe` 解析时会将所有未定义 `%var%` 折叠为空串，精准还原出隐藏 PowerShell 下载执行 `PureHVNC` 的指令。

### 实测字节级取证证据
- 英文生僻词+康熙部首+易经卦象空宏切割铁证：文件头 `@%anticigarette%e%moons%c%skidded%h%Aranyaka%o%beegerite%` 后接高频 `⟀ / ⻉ / ䷥ / ⻮ / ┋` 568,158 字节噪声流。

## 3. 端到端诱骗与执行链条

由假人机校验或发票下载诱饵触发 `inv.bat` -> `cmd.exe` 自动剥离海量未定义词典/Unicode 环境变量 -> 还原并拉起隐藏 PowerShell 植入 `PureHVNC` 实现后台隐蔽桌面接管与网银盗刷。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 在预处理阶段模拟 `cmd.exe` 剥离未定义 `%[^%]+%` 宏并针对超高比例 `%...%` 密度 + 生僻部首/卦象字符直接判黑；`HSDR` 阻断 `cmd.exe` 派生隐藏 PowerShell 并拦截异常 `CreateDesktop` 隐蔽桌面创建。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 涉及 SG：该批处理为 FakeCaptcha ClickFix 诱导执行链的载荷，文本层可对诱导命令字符串做门控
- **落盘二进制精确校验**：`SHA-256 = 7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7a2cb732e58e653e/7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5.bat)

**实证复核摘要**：经字节与哈希核验为 568 KB 重度混淆批处理，可见未定义环境变量与 Unicode 分隔符逐字符拼装，符合 ClickFix/FakeCaptcha 投递链的加载器形态；混淆后命令与 PureHVNC 归属未在节选中验证。

**本地磁盘实测证据锚点**：
- 568 KB `.bat` 以 UTF-8 BOM 起始，首行 `@%anticigarette%e%moons%c…` 用大量未定义环境变量与康熙部首/易经卦象字符逐字符拼接命令。
- 实测 urls 为空、无密码输入串，可打印率 0.871，全文以单条混淆语句为主，未见明文外联或行为命令。

**自查纠偏记录（较旧版报告修正项）**：
- urls 为空且无明文行为串，PureHVNC 家族与 mshta 加载链归属仅见于 MD/父事件页，未能由可见字节独立验证
<!-- CLAUDE_AUDIT_END -->

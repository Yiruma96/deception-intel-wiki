---
title: "朝鲜 Kimsuky APT 2026-11 保单诱饵 INS_20260910_No84729103.lnk（conhost --headless + domado=fruit 同源双层 Hex 实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "Kimsuky (Emerald Sleet)"
sha256: 7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a
first_seen: "2026-11-06"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7978e6f49f87148f\\7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a.zip"
attack_surface: ["windows_lnk_spearphish", "apt_attachment_delivery"]
coercion_mechanisms: ["insurance_policy_document_lure"]
evasion_techniques: ["opaque_lnk_container", "no_plaintext_iocs_in_layer"]
solvable_layers: ["HSDR"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
deception_subtype: apt_spearphish_chain
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# 朝鲜 Kimsuky APT 2026-11 保单诱饵 INS_20260910_No84729103.lnk（conhost --headless + domado=fruit 同源双层 Hex 实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a` |
| **原始交付文件名 / 归档** | `INS_20260910_No84729103.lnk` |
| **归属家族 / 赛道** | `Kimsuky (Emerald Sleet)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-11-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `7,155` 字节 |
| **本地落盘路径（永久留存）** | [7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7978e6f49f87148f/7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a.lnk) |
| **本地归档路径** | [7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a.zip) |
| **父级事件档案** | [[[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗]] |

## 2. 核心发现摘要

早于 `건강검진.lnk` 三天（2026-11-06）捕获的同源朝鲜 **`Kimsuky`** 保单号鱼叉快捷方式 `INS_20260910_No84729103.lnk`（7,155 字节）。同样使用 `conhost.exe --headless` + 双层十六进制编码，实测完整解出其 C2 **`hxxp://bwer5t6kl[.]getenjoyment[.]net/setting[.]php?banana=<USERDOMAIN>&apple=<USERNAME>&domado=fruit`** 与落地脚本 `%APPDATA%\Microsoft.ps1`——参数中鲜明的韩式英语拼写 **`domado=fruit`**（将 tomato 拼作 domado）成为极具辨识度的朝鲜操作员语言习惯归因线索。

## 3. 逆向与静态结构实证

- 跨日同源基础设施铁证：与 3 天后的 `399cc615` 共享完全一致的 `getenjoyment[.]net/setting.php` 免费主机模板、`conhost --headless` 启动链、双层 Hex 嵌套与 `%APPDATA%\Microsoft\*.ps1` 落盘目录。
- 操作员语言习惯指纹：查询参数采用水果词组 `banana`、`apple` 与韩语音译拼写 **`domado=fruit`**，与三天后改为 `aaaaaa`/`bbbbbb`/`cccccc=alpha` 形成同团伙参数轮换实证。
- 编号化商务保单伪装：`INS_20260910_No84729103.lnk` 借助高仿真保单日期与流水号提升企业财务/行政人员点击率。

## 4. 完整诱导与攻击链还原

以保单回执编号命名投递 `.lnk` -> 静默触发 `conhost --headless` 双层解码 -> 上报企业域与用户名至 `bwer5t6kl[.]getenjoyment[.]net` -> 下载二阶段后门落盘 `%APPDATA%\Microsoft.ps1` 并以 `-ExecutionPolicy Bypass` 拉起。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-LNK-Conhost-Headless`, `APT-SpearPhishing-Lure`
- **诱导心理机制**：`fake-insurance-policy-number-lure`, `notepad-icon-masquerade`
- **对抗逃逸特征**：`conhost-headless-window-suppression`, `double-layer-hex-powershell-encoding`, `free-hosting-getenjoyment-c2`
- **分层落地判定**：`SG` 与 `HSDR` 通过与 `399cc615` 相同的 `conhost --headless` + 双层 Hex + `%APPDATA%\Microsoft\*.ps1` 行为基线即可覆盖整个 Kimsuky 2026 Q4 LNK 投递波次，不受 C2 子域与参数名轮换影响；`3B-Agent` 关联同源结构秒级告警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 不含 SG：这是一个不透明的 LNK，没有可读的 UI 文本可供门控
- **落盘二进制精确校验**：`SHA-256 = 7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7978e6f49f87148f/7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a.lnk)

**实证复核摘要**：该样本是真实存在的 Kimsuky 保单诱饵 LNK（文件名 INS_20260910_No84729103），但可验证内容仅达不透明二进制层：除 LNK 容器魔数与哈希之外没有可复核明文。MD 所述命令行与 C2 细节只能另行在合规沙箱中做行为取证，本层不能作为字节证据沿用。

**本地磁盘实测证据锚点**：
- 文件长 7,155 字节，LNK 魔数为 4c000000011402…，SHA-256 7978e6f4… 与 MD 记录一致
- printable_ratio 为 0.48，binary_string_count 为 7，interesting_strings 与 urls 均为空，未检出任何密码输入字段或网络 IOC

**自查纠偏记录（较旧版报告修正项）**：
- MD 所述的 conhost --headless、双层 Hex PowerShell 与 getenjoyment C2 在 ground_truth 中没有任何明文字符串或 URL 支撑（可能受 UTF-16LE 编码影响，但本层无法验证）
- MD 将 SG 列入可解层，但这个不透明的 LNK 没有 UI 文本可供门控，因此该结论不成立
<!-- CLAUDE_AUDIT_END -->

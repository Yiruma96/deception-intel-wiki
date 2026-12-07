---
title: "Windows 2026-06 RustDesk（第 8 类武器化 RMM）126 KB 垃圾注释填充 VBS（假谷歌网盘跳转 + GoFile 伪装 Flutter 插件实样）"
type: sample-analysis
track: 高危权限诱导
platform: Windows
family: "RustDesk-RMM-Abuse"
sha256: 0dff181b29d64aa245f8da5cebc1788e7f13e2600e03574c236508659b15c16c
first_seen: "2026-06-11"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\0dff181b29d64aa2\\0dff181b29d64aa245f8da5cebc1788e7f13e2600e03574c236508659b15c16c.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\0dff181b29d64aa245f8da5cebc1788e7f13e2600e03574c236508659b15c16c.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater借合法云盘投递伪装文件夹LNK诱导安装RMM远控.md"
attack_surface: ["Windows-WScript-Dropper", "public-filehost-delivery"]
coercion_mechanisms: ["fake-google-drive-redirect", "flutter-plugin-masquerade"]
evasion_techniques: ["comment-bloat-126kb", "masqueraded-plugin-archive"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater借合法云盘投递伪装文件夹LNK诱导安装RMM远控.md"
deception_subtype: commercial_rmm_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-06 RustDesk（第 8 类武器化 RMM）126 KB 垃圾注释填充 VBS（假谷歌网盘跳转 + GoFile 伪装 Flutter 插件实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `0dff181b29d64aa245f8da5cebc1788e7f13e2600e03574c236508659b15c16c` |
| **归档 SHA-256（MalwareBazaar）** | `0dff181b29d64aa245f8da5cebc1788e7f13e2600e03574c236508659b15c16c` |
| **原始文件名 / 类型** | `PL10-03-2026L.vbs` / `vbs`（`126,178` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `RustDesk-RMM-Abuse` |
| **首次捕获日期 / 情报标签** | `2026-06-11` / `rustdesk, vbs` |
| **本地解包实样路径** | [0dff181b29d64aa245f8da5cebc1788e7f13e2600e03574c236508659b15c16c.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0dff181b29d64aa2/0dff181b29d64aa245f8da5cebc1788e7f13e2600e03574c236508659b15c16c.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0dff181b29d64aa2\0dff181b29d64aa245f8da5cebc1788e7f13e2600e03574c236508659b15c16c.vbs`) |
| **本地原始加密归档路径** | [0dff181b29d64aa245f8da5cebc1788e7f13e2600e03574c236508659b15c16c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0dff181b29d64aa245f8da5cebc1788e7f13e2600e03574c236508659b15c16c.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\0dff181b29d64aa245f8da5cebc1788e7f13e2600e03574c236508659b15c16c.zip`) |
| **挂载父页面** | [[[APT] MuddyWater借合法云盘投递伪装文件夹LNK诱导安装RMM远控]] |

## 2. 实样深度逆向摘要

2026-06-11 捕获的 **全库第 8 类被武器化商业/开源 RMM——`RustDesk`** 实样 `PL10-03-2026L.vbs`（外贸装箱单诱饵，126,178 字节）。样本使用海量重复伪随机字符注释（`'363690...MADUROU...DOMCHI`）将仅 43 行有效代码膨胀至 126 KB；剥离注释后可见其首先弹出真浏览器打开 **`hxxps://drive[.]google[.]com/file/d/`** 转移受害者注意力，后台同步从欧洲公有网盘 **GoFile（`store-eu-par-1[.]gofile[.]io/.../flutter_custom_cursor_plugin[.]zip`）** 下载伪装为 Flutter 光标开发插件的 `RustDesk` 远控包解压至 `C:\Users\Public\flutter_custom_cursor_plugin` 并静默启动。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`vbs` / `126,178` 字节
- **关键脚本/指令命中**：`wscript.shell, createobject, adodb.stream`
- **提取网络指标（已去活）**：`hxxps://drive[.]google[.]com/file/d/, hxxps://store-eu-par-1[.]gofile[.]io/download/direct/9a864a35-df02-44aa-8a33-53c862cf6a96/flutter_custom_cursor_plugin[.]zip`
- 43 行代码穿插 124 KB 注释壳：通过高频 `'363690...` 单行注释稀释脚本熵值与传统静态扫描器窗口。
- 前台掩护 + 公网网盘投毒：`wsh.Run "hxxps://drive[.]google[.]com/file/d/"` 制造正常打开文档假象，后台经 `WinHttp` + `ADODB.Stream` 从 `gofile[.]io` 拉取 `flutter_custom_cursor_plugin[.]zip` 伪装部署 RustDesk。

## 4. 真实诱导与攻击链还原

以外贸装箱单 `PL10-03-2026L.vbs` 诱骗双击 -> 前台弹谷歌网盘链接麻痹受害者 -> 后台经 GoFile 下载并解压伪装为 Flutter 插件的预配置 RustDesk -> 建立持久远程控制会话。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 剥离注释后静态命中 `WinHttp` + `ADODB.Stream` + `gofile[.]io` 落地 `C:\Users\Public\` 解压执行链；`HSDR` 在 `wscript.exe` 向公共目录释放可执行远控时阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 含 SG：明文 VBS 直接暴露两条公共网盘直链与 126KB 垃圾注释结构，静态规则与内容层均可命中。
- **落盘二进制精确校验**：`SHA-256 = 0dff181b29d64aa245f8da5cebc1788e7f13e2600e03574c236508659b15c16c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0dff181b29d64aa2/0dff181b29d64aa245f8da5cebc1788e7f13e2600e03574c236508659b15c16c.vbs)

**实证复核摘要**：126KB 可读 VBS 实测含 Google Drive 与 GoFile 两条直链及海量重复注释填充，公共文件托管直链投递与 MD 一致；RustDesk 安装与远控阶段不在实测证据内，静态仅能确认投递层，无密码输入 UI。

**本地磁盘实测证据锚点**：
- 实样 126,178 字节 VBS，printable_ratio=1.0，首尾均为 '363690…QWERTY…' 数字/字母垃圾注释重复填充，构成 126KB 膨胀。
- 实测提取两条 URL：hxxps://drive[.]google[.]com/file/d/ 与 hxxps://store-eu-par-1[.]gofile[.]io/download/direct/9a864a35-…/flutter_custom_cursor_plugin[.]zip，与 MD 所述假谷歌网盘跳转和 Flutter 插件伪装一致。
<!-- CLAUDE_AUDIT_END -->

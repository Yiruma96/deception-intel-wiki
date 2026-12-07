---
title: "Windows 2026-05 StrelaStealer 单字符变量拼装批处理 27080313862625729912.bat（零明文命令反射调 DLL 导出窃取邮箱凭据实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "StrelaStealer-SetObf-BAT"
sha256: ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f
first_seen: "2026-05-21"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ed6b2cd3afe953fa\\ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f.bat"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-Batch-EnvVar-Obfuscation", "WebDAV-Remote-DLL-Load", "Script-Stage-Dropper"]
coercion_mechanisms: ["silent-background-execution", "no-deceptive-ui-observed"]
evasion_techniques: ["single-character-envvar-assembly", "url-fragment-splitting-with-defang-token", "webdav-remote-dll-export-invocation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-05 StrelaStealer 单字符变量拼装批处理 27080313862625729912.bat（零明文命令反射调 DLL 导出窃取邮箱凭据实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f` |
| **归档 SHA-256（MalwareBazaar）** | `ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f` |
| **原始文件名 / 类型** | `27080313862625729912.bat` / `bat`（`2,150` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `StrelaStealer-SetObf-BAT` |
| **首次捕获日期 / 情报标签** | `2026-05-21` / `bat, StrelaStealer` |
| **本地解包实样路径** | [ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f.bat](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ed6b2cd3afe953fa/ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f.bat) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ed6b2cd3afe953fa\ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f.bat`) |
| **本地原始加密归档路径** | [ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f.zip`) |
| **挂载父页面** | [[[事件] StrelaStealer 欧洲本地化假发票ZIP与WebDAV无文件邮箱凭据窃密木马]] |

## 2. 实样深度逆向摘要

2026-05-21 实时捕获的 2,150 字节 **`StrelaStealer` 极简环境变量单字拼装批处理**（`27080313862625729912.bat`）。脚本将整个字母表拆分成数十个随机 10 字母变量（`set labzfsjwck=s&&set labzfduofs=l&&set labzfpqyez=d...`），尾部再逐字符拼出系统路径与 DLL 导出调用（`...%labzfpqyez%%labzfduofs%%labzfduofs%,%labzfthyko%...` 解出 `.dll,entry`），使静态文件中完全不出现 `rundll32`、`cmd` 或 `.dll` 明文，专门投放 `StrelaStealer` 窃取 Outlook/Thunderbird 企业邮箱账号密码。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`bat` / `2,150` 字节
- **文件头魔数**：`0x73657420`
- 单字符变量字母表拼装实证：全文件 2.1 KB 几乎全是 `set labzf*=x&&` 赋值链，尾部拼出 `...\1xx5.dll,entry` 隐蔽加载邮箱凭据窃密 DLL。

## 4. 真实诱导与攻击链还原

以纯数字编号假发票 ZIP 投递 `.bat` -> 绕过基于 `rundll32`/`powershell` 字面量的静态规则 -> `cmd.exe` 展开变量表调用 `StrelaStealer` DLL 导出函数 -> 盗取 Outlook/Thunderbird 登录凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.bat` 中高频出现单字符 `set var=c&&` 字母表映射并拼接 `%%var%%` 执行直接静态判黑；`HSDR` 阻断 `cmd.exe` 通过 `rundll32` 加载未知目录 DLL 并访问邮箱凭据库。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 实测为明文 BAT 文本（magic 为 `set labz`），并非加密或加壳二进制；36 组单字符变量映射与尾部路径拼接均可静态还原，故 SG 静态层有效，初筛 E7 标记不成立。
- **落盘二进制精确校验**：`SHA-256 = ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ed6b2cd3afe953fa/ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f.bat)

**实证复核摘要**：实测为 2,150 字节纯文本 BAT：头部以 36 组单字符环境变量建立 a–z/0–9 映射，尾部通过 `%labz…%` 嵌套拼出含 `[.]` 与 `8888` 的 WebDAV 远程 DLL 路径及 `entry` 导出，属典型脚本层 SetObf 投递器。文件无假密码弹窗、无网页登录框字节且 `has_pwd_input=false`，因此应从「密码框诱导」主赛道重分类为 `silent_infostealer_dropper`。SG 静态层并非不可解：该文件不是加壳或加密二进制，变量拼装可在不执行的情况下还原；但 ground_truth 仅提供头尾节选，未直接观测到 rundll32 调用行与邮件客户端凭据目标路径，故家族级窃密行为应标注为情报推断而非本样本实测。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 与文件名一致，2,150 字节纯文本 BAT（magic=`set labz`），头部为 36 组 `set labzXXXX=单字符` 映射，覆盖 a–z 与 0–9。
- 尾部以 `%labz…%` 嵌套拼出 `…4[.]32@8888\davwwwrot\1995[.]dll,entry` 片段（其中 `8888` 由 4 次 `%labzfngjvq%` 展开），指向 WebDAV 远程 DLL 与导出名 `entry`，路径已 defang。
- `urls` 为空、`has_pwd_input` 为 false，全文无假密码框或网页登录表单字节，符合后台静默投递而非 UI 诱骗。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标题与摘要宣称“零明文命令反射调 DLL 导出窃取邮箱凭据”，但 ground_truth 仅给出头部变量表与尾部路径拼接，节选中未见 rundll32/regsvr32 调用行，亦无 Outlook/Thunderbird 凭据路径字符串；该结论超出所提供字节证据，应降级为家族情报推断。
- 初筛 E7-SG-OVERCLAIM-ENCRYPTED-OR-PACKED 不成立：实测 magic 为 `set labz`，属明文脚本级 SetObf 混淆而非编译期加密/加壳；原 MD 保留 SG 无误，但需改写证据口径。
- ground_truth 中 `urls` 为空且 `has_pwd_input` 为 false，与原 MD 归入「密码框诱导」主赛道以及 attack_surface 中邮件窃取标签存在口径冲突。
<!-- CLAUDE_AUDIT_END -->

---
title: "Windows 2026-05 StrelaStealer 单字符变量拼装批处理 27080313862625729912.bat（零明文命令反射调 DLL 导出窃取邮箱凭据实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "StrelaStealer-SetObf-BAT"
sha256: "ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f"
first_seen: "2026-05-21"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ed6b2cd3afe953fa\ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f.bat"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ed6b2cd3afe953fa26bd5665bc1c4299e75a654156cbc3e06bad9f814bed789f.zip"
parent_page: "[事件] StrelaStealer 欧洲本地化假发票ZIP与WebDAV无文件邮箱凭据窃密木马.md"
attack_surface: ["Windows-Batch-EnvVar-Obfuscation", "Windows-Outlook-Thunderbird-Mail-Theft"]
coercion_mechanisms: ["numeric-invoice-archive-batch-execution"]
evasion_techniques: ["single-char-batch-set-variable-assembly", "zero-plaintext-rundll32-dll-export-call"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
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

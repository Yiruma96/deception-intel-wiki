---
title: "[sample] macOS_ShaiHulud_2025NpmCredWorm_fb5c9755（2025 ShaiHulud自传播npm供应链蠕虫：定向收割Bitwarden/pass/gopass密码库与API密钥）"
category: 密码框诱导
platform: macOS
family: ShaiHulud-NpmWorm
sha256: fb5c97557230a27460fdab01fafcfabeaa49590bafd5b6ef30501aa9e0a51142
archive_sha256: aea87eb8060274b828f1170633068e87f9529428b2ea95bb682a0eaa008e7a8b
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fb5c97557230a274\cat.py"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ShaiHulud.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - developer_npm_supply_chain_worm
  - password_manager_and_secret_harvest
coercion_mechanisms:
  - poisoned_open_source_npm_package_install
evasion_techniques:
  - multi_manager_regex_harvest_bitwarden_pass_gopass
  - cross_platform_python_and_js_payload
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] 2025 npm供应链批量投毒s1ngularity与Debug Chalk维护者2FA钓鱼事件.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] macOS_ShaiHulud_2025NpmCredWorm_fb5c9755（2025 ShaiHulud自传播npm供应链蠕虫：定向收割Bitwarden/pass/gopass密码库与API密钥）

> **一句话画像**：2025 年席卷前端与云原生开发生态的 `Shai-Hulud` 供应链自传播蠕虫实样（`cat.py` + JS 载荷）：在开发者运行依赖安装时静默激活，正则全盘搜刮 `password/secret/token/api_key` 并定向窃取 **`bitwarden`、`pass`、`gopass`** 密码管理器与云凭据后自动向受害者维护的 npm 包投毒扩散。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `fb5c97557230a27460fdab01fafcfabeaa49590bafd5b6ef30501aa9e0a51142` |
| 归档包 SHA-256 | `aea87eb8060274b828f1170633068e87f9529428b2ea95bb682a0eaa008e7a8b` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `ShaiHulud-NpmWorm` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `ShaiHulud/cat.py` / `8,081` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `脚本源码（无 Mach-O 签名）` |
| 静态高敏行为命中 | `wallet_browser` |
| 本地解包实体路径 | [cat.py](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fb5c97557230a274/cat.py) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fb5c97557230a274\cat.py`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [ShaiHulud.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ShaiHulud.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ShaiHulud.zip`) |
| 挂载主事件档案 | [[[事件] 2025 npm供应链批量投毒s1ngularity与Debug Chalk维护者2FA钓鱼事件]] |

## 2. 实际攻击手法与静态逆向实证

- **面向开发者的多密码库收割实证**：实样明文包含 `bitwarden`、`pass`、`gopass` 结构化字典与高覆盖度密钥正则表达式，证明开发者终端的凭据防护必须覆盖 CLI/供应链非弹窗通道。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`developer_npm_supply_chain_worm, password_manager_and_secret_harvest`
  - 诱导/胁迫机制：`poisoned_open_source_npm_package_install`
  - 规避与对抗特征：`multi_manager_regex_harvest_bitwarden_pass_gopass, cross_platform_python_and_js_payload`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---
title: "macOS LoseLose（Objective-See 5.90MB 伪装街机射击游戏诱导用户亲手删毁本机文件破坏性木马实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "macOS"
family: "LoseLose"
sha256: "dd4e67950158511eb7c3ac1a047b551a08da73416d45c2ce3b0e507b40274840"
archive_sha256: "0fa4d511f0870f596517a402d3a833ae5488f3f136c932361008a76d3cedd73d"
first_seen: "2009-09-01"
source_pool: "local_objective_see"
parent_event: "[事件] Discord与Telegram假冒“免费游戏内测Playtest”诱导运行窃密木马案.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dd4e67950158511e\LoseLose_LoseLose.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\LoseLose.zip"
attack_surface: ["macOS-Trojanized-Game-App", "macOS-Destructive-File-Wiper"]
coercion_mechanisms: ["arcade-game-play-interaction-trap", "gamified-destructive-action"]
evasion_techniques: ["45-member-complete-game-bundle", "user-context-legitimate-file-deletion"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# macOS LoseLose（Objective-See 5.90MB 伪装街机射击游戏诱导用户亲手删毁本机文件破坏性木马实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `dd4e67950158511eb7c3ac1a047b551a08da73416d45c2ce3b0e507b40274840` |
| **原始交付文件名 / 归档** | `LoseLose.zip` |
| **归属家族 / 赛道** | `LoseLose` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2009-09-01`（来源：`local_objective_see`） |
| **实测样本大小** | `6,044,154` 字节 |
| **本地落盘路径（永久留存）** | [LoseLose_LoseLose.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dd4e67950158511e/LoseLose_LoseLose.zip) |
| **本地归档路径** | [LoseLose.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/LoseLose.zip) |
| **父级事件档案** | [[[事件] Discord与Telegram假冒“免费游戏内测Playtest”诱导运行窃密木马案]] |

## 2. 核心发现摘要

Objective-See 收录的经典破坏性 macOS 游戏木马 **`LoseLose`**（5.90 MB，内含 45 个完整游戏目录与 `lose lose/data/` 素材资源）。该样本以完整可玩的太空射击小游戏作为交互外衣，将受害者本机用户目录下的真实文件映射为游戏中的敌机——玩家每击落一架外星敌机，程序便以当前用户权限永久删除一个真实的个人文件，属于典型的“交互游戏化伪装诱导用户授权并自毁资产”边界对照样本。

## 3. 逆向与静态结构实证

- 完整游戏包结构：45 个归档成员涵盖 `.app` 与 `lose lose/data/` 图像音效资产（5.90 MB），表面行为与常规独立小游戏毫无二致。
- 行为边界教学价值：无需提权或漏洞利用，仅凭用户主动运行未签名游戏即在用户主目录实施批量静默删档，凸显 `HSDR` 对非文件管理器进程批量删除用户文档目录的异常行为兜底价值。

## 4. 完整诱导与攻击链还原

以免费独立小游戏诱骗下载运行 -> 玩家启动游戏开始游玩 -> 每次击杀事件在后台静默删除当前用户主目录中的随机个人文件。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-Trojanized-Game-App`, `macOS-Destructive-File-Wiper`
- **诱导心理机制**：`arcade-game-play-interaction-trap`, `gamified-destructive-action`
- **对抗逃逸特征**：`45-member-complete-game-bundle`, `user-context-legitimate-file-deletion`
- **分层落地判定**：`SG` 标识已知破坏性游戏木马签名与无公证小游戏；`HSDR` 对非 Finder/清理工具进程高频连续 `unlink()` 删除用户 `Documents`/`Desktop` 文档实施行为熔断（与勒索软件批量破坏检测同构）；`3B-Agent` 实时阻断。

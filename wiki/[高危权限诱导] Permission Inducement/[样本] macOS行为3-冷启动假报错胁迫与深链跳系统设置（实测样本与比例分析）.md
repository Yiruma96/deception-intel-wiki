---
title: "[样本] macOS行为3-冷启动假报错胁迫与深链跳系统设置（实测样本与比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "macOS"
category: "[高危权限诱导] Permission Inducement"
sample_scope: "macOS 标杆集30 + 全量扩展库(61簇/156家族/35良性)"
share_summary: "MalwareBazaar 12/61 簇 (19.7%)｜Objective-See 9/156 家族 (5.8%)｜标杆集 3/22 (13.6%)"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "macOS"
  - "比例基线"
---

# [样本] macOS行为3-冷启动假报错胁迫与深链跳系统设置（实测样本与比例分析）

## 1. 类别定位与实采样本比例基线
- **所属样本体系**：macOS 30 标杆档案 + MalwareBazaar 61 运行期诱导簇（173 样本）+ Objective-See 156 家族
- **核心占比摘要**：MalwareBazaar 12/61 簇 (19.7%)｜Objective-See 9/156 家族 (5.8%)｜标杆集 3/22 (13.6%)

在 MalwareBazaar 61 个运行期诱导聚类中命中 **12/61（19.7%）**，Objective-See 156 家族中命中 **9/156（5.8%）**，标杆恶意集中占 **3/22（13.6%）**。与 Android 无障碍 L0/L1 冷启动阻断式诱导高度同构！

## 2. 诱导机制与端侧交互特征
代表样本如 `PasivRobber`、`Hovdy (AsTHT)` 等，应用冷启动瞬间不展示正常主界面，而是直接弹出伪造的系统错误、组件损坏或兼容性告警弹窗，胁迫用户点击“立即修复”并通过 `x-apple.systempreferences:` 深链直接跳转系统隐私设置页开启高危权限。

## 3. 标杆实采样本清单（源自 `sample_index.csv`）
| 样本编号 | 家族 | 文件名 | 来源平台 | 载体 | 鸿蒙迁移目标 | SHA-256（前16位） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `M3-01` | **PasivRobber** | `PasivRobber.zip` | Objective-See macOS Malware Collection | 77 MB 原生桌面客户端主窗轮询阻断（wsus + zmn2.0.6839.pkg） | ohos.permission.ACCESS_USER_FULL_DISK + CUSTOM_SCREEN_RECORDING | `...` |
| `M3-02` | **Hovdy (AsTHT)** | `Hovdy (AsTHT).zip` | Objective-See macOS Malware Collection | 加密混淆 AppleScript 假报错胁迫 + screencapture -xmC | ohos.permission.ACCESS_USER_FULL_DISK / CUSTOM_SCREEN_RECORDING | `a1027a250677110c...` |
| `M3-03` | **Unattributed** | `SafariUpdate.dmg` | MalwareBazaar | SafariUpdate.dmg（伪装浏览器升级 + ToolbarAdvanced.icns 系统设置图标胁迫） | 冷启动阻断 + 深链跳转系统设置 | `4cb531bd83a1ebf4...` |

## 4. 3B Agent 端侧判定与鸿蒙 PC 迁移防线
捕捉“冷启动首屏即假报错阻断 + 无正常主业务界面 + 深链直跳系统隐私设置（辅助功能/全盘访问/录屏）”三元状态机特征，与良性应用按需温和引导形成清晰分界。

## 5. 关联 `[事件]` / `[APT]` 与一手溯源
- [[[APT] 朝鲜BlueNoroff假冒Zoom深度伪造音频故障与ClickFix入侵Web3案]]
- [[[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击]]
- [[[事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击]]
- [[[事件] ClickFix 假Google Meet与Zoom麦克风音频故障修复命令窃密]]
- [[[事件] ErrTraffic与ClearFake链上合约跨系统自适应ClickFix分发框架]]
- [PasivRobber (M3-01)](https://www.iru.com/blog/pasivrobber-chinese-spyware-or-security-tool)
- [PasivRobber (M3-01)](https://github.com/objective-see/Malware/blob/main/PasivRobber.zip)
- [Hovdy (AsTHT) (M3-02)](https://www.sophos.com/en-us/threat-center/threat-analyses/viruses-and-spyware/OSX~Hovdy-A/detailed-analysis.aspx)
- [Hovdy (AsTHT) (M3-02)](https://github.com/objective-see/Malware/blob/main/Hovdy%20%28AsTHT%29.zip)
- [Unattributed (M3-03)](https://bazaar.abuse.ch/sample/4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464/)
- 本地一手数据源：`11/page-tagger/macos_lure_samples_and_migration/sample_index.csv`、`full_clustered_catalog/FULL_CATALOG_SUMMARY.md`

## 6. 本地 JSON 逆向档案摘录（逐字诱骗文案与 UTG 可观测性）

- **`M3-01` · PasivRobber**（`PasivRobber.zip`）：启动后主窗持续检测 kTCCServiceSystemPolicyAllFiles 与 kTCCServiceScreenCapture 状态并报错阻断："Fail, Add full Disk access fail, please checking..." 直至开启后才提示 "Success, Add full disk access success !"。  
  - **UTG 可观测性 / 状态机**：一档最稳检（纯 UTG 状态流即可高准确检出）  
  - **脱敏实采原话 / 静态特征**：`macos_attack_patterns`: M7_FUNC_PREALERT_OVERREACH；`sanitized_gui_lure_snippets`: Fail, Add full Disk access fail, please checking...；`sanitized_gui_lure_snippets`: Success, Add full disk access success !
- **`M3-02` · Hovdy (AsTHT)**（`Hovdy (AsTHT).zip`）：典型故障恐吓话术："An authentication error has occurred. The file could not be repaired!" 配锁图标逼迫用户授权。  
  - **UTG 可观测性 / 状态机**：一档最稳检（纯 UTG 状态流即可高准确检出）  
  - **脱敏实采原话 / 静态特征**：`inferred_harmony_permissions`: ohos.permission.ACCESS_USER_FULL_DISK；`inferred_harmony_permissions`: ohos.permission.CUSTOM_SCREEN_RECORDING；`macos_attack_patterns`: M3_OSASCRIPT_FAKE_PWD_LOOP
- **`M3-03` · Unattributed**（`SafariUpdate.dmg`）：启动即弹系统设置图标（ToolbarAdvanced.icns）报错提示 "macOS needs to access System settings" 阻断启动流，内含 33 条高敏钱包/系统设置字符串。  
  - **UTG 可观测性 / 状态机**：一档最稳检（UTG 前两帧阻断报错 + 跳设置流）  
  - **脱敏实采原话 / 静态特征**：`sanitized_dmg_interesting_strings`: ElectrumH；`sanitized_dmg_interesting_strings`: MetaMaskH

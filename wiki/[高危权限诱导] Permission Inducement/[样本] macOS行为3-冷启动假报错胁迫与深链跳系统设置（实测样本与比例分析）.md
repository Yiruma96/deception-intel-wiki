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

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](./%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](./%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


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
- [【APT】 朝鲜BlueNoroff假冒Zoom深度伪造音频故障与ClickFix入侵Web3案](../%5BClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC%5D%20ClickFix%20Inducement/%5BAPT%5D%20%E6%9C%9D%E9%B2%9CBlueNoroff%E5%81%87%E5%86%92Zoom%E6%B7%B1%E5%BA%A6%E4%BC%AA%E9%80%A0%E9%9F%B3%E9%A2%91%E6%95%85%E9%9A%9C%E4%B8%8EClickFix%E5%85%A5%E4%BE%B5Web3%E6%A1%88.md)
- [【事件】 ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击](../%5BClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC%5D%20ClickFix%20Inducement/%5B%E4%BA%8B%E4%BB%B6%5D%20ClearFake%20%E6%BB%A5%E7%94%A8BSC%E6%99%BA%E8%83%BD%E5%90%88%E7%BA%A6%E6%89%98%E7%AE%A1%E5%8A%A0%E5%AF%86%E5%81%87Turnstile%E4%B8%8EClickFix%E6%94%BB%E5%87%BB.md)
- [【事件】 ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击](../%5BClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC%5D%20ClickFix%20Inducement/%5B%E4%BA%8B%E4%BB%B6%5D%20ClickFix%20%E5%81%87Booking.com%E9%85%92%E5%BA%97%E5%AE%A2%E6%9C%8D%E8%AE%A2%E5%8D%95%E5%BC%82%E5%B8%B8%E4%B8%8E%E4%BD%8F%E5%AE%A2%E4%BA%8C%E6%AC%A1%E7%9B%97%E5%88%B7%E6%94%BB%E5%87%BB.md)
- [【事件】 ClickFix 假Google Meet与Zoom麦克风音频故障修复命令窃密](../%5BClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC%5D%20ClickFix%20Inducement/%5B%E4%BA%8B%E4%BB%B6%5D%20ClickFix%20%E5%81%87Google%20Meet%E4%B8%8EZoom%E9%BA%A6%E5%85%8B%E9%A3%8E%E9%9F%B3%E9%A2%91%E6%95%85%E9%9A%9C%E4%BF%AE%E5%A4%8D%E5%91%BD%E4%BB%A4%E7%AA%83%E5%AF%86.md)
- [【事件】 ErrTraffic与ClearFake链上合约跨系统自适应ClickFix分发框架](../%5BClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC%5D%20ClickFix%20Inducement/%5B%E4%BA%8B%E4%BB%B6%5D%20ErrTraffic%E4%B8%8EClearFake%E9%93%BE%E4%B8%8A%E5%90%88%E7%BA%A6%E8%B7%A8%E7%B3%BB%E7%BB%9F%E8%87%AA%E9%80%82%E5%BA%94ClickFix%E5%88%86%E5%8F%91%E6%A1%86%E6%9E%B6.md)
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

<!-- LINKED_ONDISK_SAMPLES_START -->
## 7. 本库关联落盘单样本剖析直达（界面呈现文字与行为序列实证）

- [【sample】 MacStealer_GoDoHBrowserStealer_77938e7d](./samples/%5Bsample%5D%20MacStealer_GoDoHBrowserStealer_77938e7d.md)（家族：`GoStealer-DoH` · `SHA-256=77938e7d01bf...`）
- [【sample】 PasivRobber_ErrorGate_M3-01](./samples/%5Bsample%5D%20PasivRobber_ErrorGate_M3-01.md)（家族：`PasivRobber` · `SHA-256=0fd32b8f3045...`）
<!-- LINKED_ONDISK_SAMPLES_END -->

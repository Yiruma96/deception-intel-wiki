# CYFIRMA拆解GhostSpy网页远控安卓木马（2025-05）：无障碍自动装包自授权、设备管理器防卸载与骨架视图绕过防截屏链

- **追踪批次**：`Hop-193A`（Android 高危权限诱导专项）
- **涉及地区**：全球
- **披露/更新时间**：2025-05-22
- **§0 准入自检**：具备完整App/界面诱骗环节（GhostSpy借Dropper诱导获取无障碍服务后自动侧载安装update.apk并模拟点击自授全部权限，滥用Device Admin防卸载、劫持系统卸载弹窗与全屏遮罩混淆，并通过骨架视图重构绕过银行App防截屏保护），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

CYFIRMA于2025年5月深度剖析了基于Web面板控制的持久化Android远控木马`GhostSpy`。感染始于伪装投递器，一旦诱导受害者开启无障碍服务（Accessibility Service），投递器即通过UI自动化静默侧载安装二阶段载荷`update.apk`，并全程模拟人工点击自动同意后续所有运行时权限弹窗，彻底消除额外人工确认阻力。主载荷具备键盘记录、截屏、后台音视频录制、短信与通话记录窃取、GPS定位及远程命令执行能力；同时滥用设备管理器（Device Admin）深植系统，通过劫持系统卸载对话框与全屏覆盖遮罩抵抗卸载，并独创“骨架视图重构（skeleton view reconstruction）”从受保护UI层级还原银行App完整界面，绕过`FLAG_SECURE`防截屏/防投屏保护。

## 2. 端侧四阶段交互链

1. **伪装投递器诱导开启无障碍服务**：受害者安装首阶段伪装Dropper并受界面引导开启Android无障碍权限。
2. **UI自动化静默安装`update.apk`并全权限自授**：Dropper借无障碍服务自动拉起并点击确认安装二阶段`update.apk`，随后自动点击通过设备管理器、录屏、麦克风、短信与定位等全部敏感权限弹窗。
3. **Device Admin防卸载与系统对话框劫持**：激活设备管理器权限，在用户尝试进入设置取消授权或卸载时劫持系统弹窗并叠加全屏遮罩强制退回主屏。
4. **骨架视图重构绕过防截屏收割银行界面**：针对开启防截屏/防录屏保护的金融应用，通过无障碍节点树实时采集并重构完整UI骨架视图，窃取账户余额、密码与验证码。

## 3. 核心要点提炼

- 集齐Android高危权限诱导五大典型能力：无障碍自动化装包自授权、Device Admin防卸载、系统弹窗劫持、全屏遮罩混淆、以及绕过`FLAG_SECURE`的骨架视图重构。
- 骨架视图重构使银行App传统的防截屏旗标失效，凸显限制非授权无障碍服务读取金融App节点树的重要性。
- 端侧安全必须在“无障碍首次授权”与“无障碍自动点击系统安装器/权限弹窗”两个节点实施硬阻断。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对系统安装器（`PackageInstaller`）、设备管理器激活页及权限确认页启用防自动化点击保护，禁止第三方无障碍服务模拟点击授权按钮。
- **HSDR（端侧行为检测）**：建立“无障碍服务读取银行App全量控件树构建骨架视图 + 激活Device Admin + 在设置/卸载页面弹出全屏遮罩拦截返回”的综合远控木马检测规则。
- **page-tagger（界面语义识别）**：识别伪装成系统更新的`update.apk`安装诱导页及在卸载流程中强行覆盖的虚假系统提示蒙层。
- **3B Agent（端侧智能决策）**：检测到非系统应用尝试在用户进入“设备管理应用”或“应用卸载”界面时强制执行`GLOBAL_ACTION_BACK`/`HOME`或弹出遮罩，立即触发安全模式强力解除并卸载。

## 5. 一手验证来源

- [GhostSpy Web-Based Android RAT : Advanced Persistent RAT with Stealthy Remote Control and Uninstall Resistance - CYFIRMA](https://www.cyfirma.com/research/ghostspy-web-based-android-rat-advanced-persistent-rat-with-stealthy-remote-control-and-uninstall-resistance/)

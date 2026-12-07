# [事件] Zscaler剖析Atomic、Odyssey与Poseidon macOS窃密木马代际演进（2025-10）：从DMG背景图指导右键绕过Gatekeeper到ClickFix终端粘贴转折

- **追踪批次**：`Hop-160B`
- **涉及地区**：全球
- **披露/更新时间**：2025-10
- **§0 准入自检**：Zscaler 2025-10-09技术报告完整梳理了Atomic（AMOS）、Poseidon与Odyssey三大macOS窃密家族的攻防代际转折：2024年10月Apple彻底封堵“DMG背景图教唆右键点击打开”的Gatekeeper绕过后，经历5个月沉寂，2025年3月Odyssey与AMOS全面转向ClickFix终端粘贴运行诱骗（M2+M3+M4）。

## 1. 机制与诱骗面综述

依据Zscaler 2025年10月9日发布的《Distinguishing Atomic, Odyssey, and Poseidon stealers on macOS》深度分析：2024年之前，macOS窃密木马（AMOS、Poseidon）的黄金分发范式是在恶意DMG磁盘镜像窗口中嵌入定制背景图，用大号箭头明确教唆用户“不要双击，请右键点击图标并选择打开（Right-click -> Open）”以绕过Gatekeeper拦截；2024年10月Apple推送macOS更新彻底堵死这一简易右键绕过路径，叠加Poseidon作者“Rodrigo4”一度退隐，macOS窃密活动短暂沉寂至2025年3月。随后Odyssey Stealer崛起并与AMOS同步完成战术转型——全面转向依赖用户主动交互的Paste-and-Run（ClickFix）终端粘贴与假系统密码框窃密链路，揭开了2025–2026年macOS社工诱骗爆发期。

## 2. 端侧四阶段交互链

1. 旧代际（2024-10前）：恶意DMG挂载后以定制背景图引导用户右键点击“打开”规避Gatekeeper，随后弹出`osascript`假密码框窃取钥匙串 → 2. 平台对抗转折（2024-10）：Apple更新封死右键一键绕过Gatekeeper机制，迫使DMG右键诱骗转化率骤降 → 3. 新代际（2025-03起）：Odyssey与AMOS转向伪造人机验证、假安装包教程与赞助搜索页，诱导用户复制混淆命令粘贴至Terminal直接绕过Gatekeeper隔离属性 → 4. 载荷落地后继续沿用循环假密码框套取开机密码，批量窃取浏览器、钥匙串与加密货币资产

## 3. 核心要点提炼

> 2024年10月Apple封堵右键绕过Gatekeeper是macOS窃密生态从“M2假DMG右键图诱骗”全面转向“M3 ClickFix终端粘贴+M4假密码框”的决定性分水岭。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧检测体系须同步覆盖两代诱骗面：对DMG内含“右键打开/去隔离”图文引导与未公证载荷维持静态拦截，同时将核心重心放在ClickFix剪贴板—终端—`osascript`行为链与循环假密码框的实时HSDR阻断。

## 5. 一手验证来源

- [Distinguishing Atomic, Odyssey, and Poseidon stealers on macOS - Zscaler](https://www.zscaler.com/jp/blogs/cybersecurity-best-practices/atomic-odyssey-poseidon-stealers)

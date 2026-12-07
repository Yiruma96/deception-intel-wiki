# [事件] 消费级安卓间谍软件实证审计研究（2026-10 更新）：`MediaProjection` 与无障碍服务协同窃屏及最近任务伪装链

- **追踪批次**：`Hop-185A`
- **涉及地区**：全球（消费级跟踪软件 / Stalkerware Android 生态）
- **披露/更新时间**：2026-10-29
- **§0 准入自检**：符合 §0：系统性学术实证研究揭示消费级 Android 间谍软件如何通过隐蔽 Activity 触发并结合 `MediaProjection` 与 `AccessibilityService` 协同实现后台持续窃屏，并在“最近任务（Recents）”视图中伪装掩盖真实监控进程。

## 1. 机制与诱骗面综述

发表并持续更新至 2026 年 10 月的学术实证研究《No Privacy Among Spies: Assessing the Functionality and Insecurity of Consumer Android Spyware Apps》对市面主流消费级 Android 监控/间谍软件（Stalkerware）开展了系统化逆向与权限审计。研究指出，虽然 `MediaProjection` API 在 Android 系统设计上强制要求依赖前台 Activity 触发交互授权——理论上增加了后台无界面间谍服务的滥用门槛——但消费级间谍软件普遍通过短期透明/伪装 Activity 配合 `AccessibilityService` 自动确认授权弹窗，打通后台静默录屏通道，并在系统“最近任务”列表中借助伪装状态掩饰自身运行痕迹，同时自身还存在大量明文传输与服务端漏洞导致受害者隐私二次暴露。

## 2. 端侧四阶段交互链

1. **入口植入（物理接触或伪装实用工具安装）**：操作者借短暂接触设备或通过伪装系统服务/设备管理工具诱导侧载安装消费级间谍软件 APK。
2. **Activity 桥接与双高危权限打通**：利用伪装前端向导先开启 `AccessibilityService`，再借短暂拉起的 Activity 触发 `MediaProjection` 录屏授权框并由无障碍或人工一步放行。
3. **隐蔽后台监控与最近任务伪装**：获权后隐藏桌面图标并在系统“最近任务（Recents）”列表中利用伪装条目掩盖真实后台监控服务，持续捕获屏幕内容、通讯记录与位置信息。
4. **隐私外传与二次泄露风险**：采集到的敏感录屏与聊天数据上传至商业间谍后台，因众多消费级间谍软件自身安全设计粗糙，极易引发大规模二次数据泄露。

## 3. 核心要点提炼

- **揭示后台服务突破 `MediaProjection` 前台 Activity 约束的通用模式**：借短暂桥接 Activity + 无障碍服务自动放行，使录屏监控在后台长期静默存活。
- **最近任务（Recents）视图伪装成为消费级间谍软件标配反排查手段**：避免受害者在切换多任务时发现异常监控进程。
- **学术实证为端侧反 Stalkerware 检测提供清晰 API 组合指标**：重点关联隐藏图标 + 无障碍 + `MediaProjection` 桥接 Activity 三元组。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：建立针对隐藏桌面 Launcher 图标（移除 `CATEGORY_LAUNCHER`）、同时声明 `BIND_ACCESSIBILITY_SERVICE` 与 `MediaProjection` 服务的消费级间谍软件静态规则。
- **HSDR（高危行为动态审计）**：拦截无可见常驻界面的后台应用拉起透明/极短生命周期 Activity 请求 `MediaProjection` 并紧随触发无障碍模拟点击。
- **page-tagger（端侧界面意图分类）**：在系统设置与权限审查页高亮提示具有“无障碍 + 录屏 + 隐藏图标”特征的隐蔽监控应用。
- **3B Agent（端侧多模态语义研判）**：结合伪装系统服务名、隐藏桌面图标及后台周期性截屏外传行为，自动判定为 Stalkerware 监控并引导用户一键清除。

## 5. 一手验证来源

- [No Privacy Among Spies: Assessing the Functionality and Insecurity of Consumer Android Spyware Apps - ResearchGate](https://www.researchgate.net/publication/367110564_No_Privacy_Among_Spies_Assessing_the_Functionality_and_Insecurity_of_Consumer_Android_Spyware_Apps)

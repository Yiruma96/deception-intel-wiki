# [事件] ESET 首发披露 PromptSpy 生成式 AI 安卓木马（2026-02）：调用 Gemini 动态锁留后台、隐形防卸载与 VNC 控屏链

- **追踪批次**：`Hop-181A`
- **涉及地区**：阿根廷及拉美地区（西班牙语金融用户）
- **披露/更新时间**：2026-02-19
- **§0 准入自检**：符合 §0：完整包含仿冒摩根银行品牌（`MorganArg`）专属钓鱼站侧载、引导开启无障碍服务、实时调用 Google Gemini 生成式 AI 解析屏幕元素并执行手势锁留最近任务列表、投放隐形防卸载覆盖层及 VNC 远程控屏录屏全链。

## 1. 机制与诱骗面综述

2026 年 2 月 19 日，ESET Research 首发披露全球首个在真实执行流中调用生成式 AI 的 Android 远控木马 PromptSpy（继 2025 年 8 月 AI 勒索软件 PromptLock 后的又一里程碑）。该木马以 `MorganArg` 命名并仿冒摩根系金融机构图标，通过专属网站面向阿根廷等拉美用户侧载传播。PromptSpy 的核心技术突破在于接入 Google Gemini 大模型实时解读不同机型屏幕上的 UI 控件布局，动态生成精准滑动与点击手势将自身锁定在系统“最近任务（Recent Apps）”列表中防清理，同时借 `AccessibilityService` 部署隐形覆盖层阻断用户卸载、捕获锁屏凭据、录制屏幕视频并通过内置 VNC 模块提供实时远控。

## 2. 端侧四阶段交互链

1. **入口伪装（仿冒 `MorganArg` 金融机构钓鱼站）**：攻击者架设未上架 Google Play 的专属钓鱼网站，冒充摩根系银行应用 `MorganArg` 诱导阿根廷目标侧载安装 APK。
2. **无障碍接管与隐形防卸载覆盖**：安装启动后引导授予 `AccessibilityService` 权限，随即在应用管理与卸载按钮位置动态部署透明隐形覆盖层，令受害者点击“卸载/强行停止”时被拦截失效。
3. **生成式 AI 动态保活（Gemini 实时 UI 手势规划）**：面对碎片化的 Android 厂商最近任务界面，木马将当前屏幕 UI 结构发送给 Gemini 模型，由大模型实时返回适配该机型的具体手势指令以将自身锁定在后台任务列表，免去硬编码适配。
4. **VNC 实时远控与全量录屏窃密**：在后台稳定驻留后，PromptSpy 经 AES 加密 C2 通道开启 VNC 远程操控，持续捕获锁屏密码、截取屏幕图像并录制完整操作视频供攻击者实施金融欺诈。

## 3. 核心要点提炼

- **全球首见在运行时执行流嵌入大模型的 Android 木马**：借助 Gemini 动态理解多厂商 UI 差异，彻底克服传统无障碍木马跨机型保活脚本易失效的瓶颈。
- **“隐形防卸载覆盖 + AI 锁定最近任务”双重驻留**：前端靠透明遮罩拦截卸载点击，后台靠大模型动态锁卡防止系统回收。
- **全能 VNC 与视频录屏直指金融账户接管**：兼具锁屏数据采集、实时 VNC 交互控屏与操作录屏三大高危能力。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：拦截仿冒金融品牌（如 `MorganArg`）的侧载包，重点排查应用内硬编码 LLM API 端点（如 Gemini 提示词模板）与 `AccessibilityService` + VNC 框架组合特征。
- **HSDR（高危行为动态审计）**：监测非系统应用在后台高频将无障碍视图树 JSON/XML 外传至大模型 API 并紧随触发 `dispatchGesture` 锁定最近任务或拦截设置页卸载点击的闭环行为。
- **page-tagger（端侧界面意图分类）**：在下载页识别仿冒银行专属侧载页；在系统设置与最近任务页识别透明防卸载覆盖层及异常无障碍引导浮窗。
- **3B Agent（端侧多模态语义研判）**：当终端检测到非可信侧载应用一边向外发送界面结构一边执行自适应保活手势与隐形遮罩拦截卸载时，直接判定为 AI 驱动远控木马并终止无障碍权限。

## 5. 一手验证来源

- [ESET Research discovers PromptSpy, the first Android threat to use generative AI](https://www.eset.com/us/about/newsroom/research/eset-research-discovers-promptspy-first-android-threat-using-genai/)

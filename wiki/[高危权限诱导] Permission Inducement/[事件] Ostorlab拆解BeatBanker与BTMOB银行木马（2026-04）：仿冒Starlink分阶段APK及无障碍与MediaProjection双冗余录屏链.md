# [事件] Ostorlab 拆解 BeatBanker 与 BTMOB 银行木马（2026-04）：仿冒 Starlink 分阶段 APK 及无障碍与 `MediaProjection` 双冗余录屏链

- **追踪批次**：`Hop-183A`
- **涉及地区**：全球（Android 银行与金融客户端用户）
- **披露/更新时间**：2026-04-28
- **§0 准入自检**：符合 §0：完整还原仿冒 Starlink 或实用工具的分阶段 APK 诱导侧载、专门设计的诱骗套件分别骗取无障碍服务与 `FOREGROUND_SERVICE_MEDIA_PROJECTION` 弹窗授权、以 `VirtualDisplay` + `ImageReader` + WebSocket 构建独立冗余实时录屏管线及目标激活精准钓鱼链。

## 1. 机制与诱骗面综述

2026 年 4 月 28 日，Ostorlab 安全研究博客发布 BeatBanker/BTMOB Android 银行木马集群静态与交互深度剖析。该家族常伪装为 Starlink 客户端或实用工具应用，通过分阶段 APK 与原生代码引导链落地终端。其最突出的架构设计在于同时构建两套相互独立的屏幕可视通道：除常规 `AccessibilityService` 界面读取与交互控制外，木马还专门配备针对 `FOREGROUND_SERVICE_MEDIA_PROJECTION` 系统同意弹窗的诱导话术套件，获权后利用 `VirtualDisplay`、`ImageReader` 与 WebSocket 搭建低延迟实时录屏流水线；即便其中一条通道受阻降级，另一条仍能保障操作员对受害者金融操作的连续掌控。

## 2. 端侧四阶段交互链

1. **入口伪装（仿冒 Starlink / 实用工具分阶段投递）**：攻击者借助木马化工具应用或高仿 Starlink 下载站诱导目标侧载首阶段安装包，随后经原生引导链释放核心银行木马载荷。
2. **双弹窗诱导（无障碍 + `MediaProjection` 独立授权）**：内置诱骗套件分步引导受害者先开启 `AccessibilityService`，再专门针对 `MediaProjection` 系统录屏确认框配合提示话术骗取“立即开始”点击。
3. **双冗余实时画面回传**：前端 `VirtualDisplay` 联合 `ImageReader` 捕获连续帧画面经 WebSocket 实时推流至操作员控制台，与无障碍视图树通道形成互备，防止单一通道被金融 App 防护打断。
4. **目标激活精准钓鱼与远控欺诈**：一旦监测到目标银行或支付应用切换至前台，木马立即下发针对性钓鱼页面或由操作员结合双路实时画面远程操控完成转账。

## 3. 核心要点提炼

- **双独立视觉通道（无障碍 + `MediaProjection`）显著提升远控鲁棒性**：即便目标银行屏蔽无障碍节点读取，WebSocket 实时录屏流仍可将屏幕明文完整暴露给攻击者。
- **专用诱骗套件专攻 `FOREGROUND_SERVICE_MEDIA_PROJECTION` 确认框**：系统级独立授权弹窗被包装成常规功能启用步骤，大幅提高授权转化率。
- **分阶段 APK + 原生代码引导对抗静态分析**：将核心银行窃密逻辑隐藏于二阶段原生引导之后，延缓传统应用商店与本地杀软初审检出。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：针对伪装 Starlink/工具应用却同时声明 `BIND_ACCESSIBILITY_SERVICE`、`FOREGROUND_SERVICE_MEDIA_PROJECTION` 且内嵌 `VirtualDisplay` + `ImageReader` + WebSocket 推流模块的侧载包建立高危规则。
- **HSDR（高危行为动态审计）**：监测非录屏/非会议类第三方应用在请求 `MediaProjection` 授权期间同步由无障碍服务模拟点击确认弹窗，并阻断金融前台运行时的后台 WebSocket 连续帧推流。
- **page-tagger（端侧界面意图分类）**：识别仿冒 Starlink/工具安装引导中诱导连续放行“无障碍 + 允许录制屏幕”的双步权限骗局页。
- **3B Agent（端侧多模态语义研判）**：结合工具伪装身份与双通道实时监控银行前台的强烈意图冲突，自动判定为 BeatBanker/BTMOB 银行木马并强制中断录屏与无障碍服务。

## 5. 一手验证来源

- [BeatBanker/BTMOB Android Banking Malware Analysis - Ostorlab Blog](https://blog.ostorlab.co/beatbanker-btmob-tv-v-23-static-analysis.html)

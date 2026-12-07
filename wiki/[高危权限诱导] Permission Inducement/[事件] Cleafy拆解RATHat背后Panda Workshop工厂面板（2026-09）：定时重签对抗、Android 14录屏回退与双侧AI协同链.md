# [事件] Cleafy 拆解 RATHat 背后 Panda Workshop 工厂面板（2026-09）：定时重签对抗、Android 14 录屏回退与双侧 AI 协同链

- **追踪批次**：`Hop-177A`
- **涉及地区**：全球（Cleafy Labs 深度追踪 RATHat / BlackCat -> Panda Workshop 面板演化）
- **披露/更新时间**：2026-09-28
- **§0 准入自检**：满足 §0 准入要求：基于 Cleafy Labs 对 RATHat 背后六个月三代面板演化（BlackCat -> Panda Workshop）的深度拆解，补齐定时自动重编译重签对抗、Android 14+ 回退 `MediaProjection`+无障碍弹窗组合、`/data/local/tmp` 明文落地与双侧 AI 集成。

## 1. 机制与诱骗面综述

2026 年 9 月 28 日，Cleafy Labs 深度揭露了 **RATHat** 背后在六个月内历经三代更迭（从 BlackCat 更名为 **Panda Workshop**）的工厂化 C2 控制面板。该面板如同完整的“恶意软件工厂”，可直接从控制台一键构建、签名并定时自动重编译发布新样本以规避哈希查杀；报告同时厘清了高版本系统下的攻防边界——当面板下发的原生二进制工具在 **Android 14 及以上版本失效**时，木马在最新设备上被迫回退至 **`MediaProjection` 录屏 + 无障碍服务及其同意弹窗**的经典权限诱导组合，且从 C2 拉取落盘至 `/data/local/tmp` 的辅助二进制未做文件名混淆，为端侧取证提供了明确突破口。

## 2. 端侧四阶段交互链

1. 阶段 1（工厂化定时重签多态投递）：Panda Workshop 面板按计划自动重新构建并签名 RATHat 安装包，确保每波钓鱼分发的哈希均不相同以绕过静态特征库。
2. 阶段 2（按系统版本分流的权限诱导）：在旧版本设备上尝试一键下发原生高权工具；而在 Android 14+ 最新终端上回退至引导用户开启无障碍服务并触发 `MediaProjection` 录屏同意弹窗。
3. 阶段 3（`/data/local/tmp` 拉取辅助载荷与双侧 AI 协同）：从 C2 实时拉取辅助二进制写入 `/data/local/tmp`，并在攻击链路双侧集成 AI 能力协助解析界面与筛选目标。
4. 阶段 4（持续远控与金融收割）：结合无障碍模拟操作与实时画面回传，完成银行应用凭据窃取与端侧资金转移。

## 3. 核心要点提炼

- Android 14+ 倒逼攻击回退至显性诱导：原生工具在高版本系统受阻后，木马仍不得不依赖 `MediaProjection` + 无障碍同意弹窗，凸显守住权限弹窗关口的长期价值。
- 哈希黑名单彻底过时：Panda Workshop 面板自动定时重编译重签，静态哈希查杀滞后严重。
- `/data/local/tmp` 清晰取证锚点：从 C2 拉取落盘的未混淆文件名二进制直接暴露了远控辅助模块痕迹。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：持续巡检 `/data/local/tmp` 异常新增可执行文件，并关联“无障碍服务 + 触发 `MediaProjection` 录屏弹窗 + 异常 C2 二进制拉取”行为链。
- **HSDR（高敏权限动态收敛）**：在 Android 14+ 上严格禁止无障碍服务自动点击 `MediaProjection` 屏幕投射同意框，并对高频变更签名但行为同源的侧载包实施家族级阻断。
- **page-tagger**：识别引导开启无障碍与诱导点击“立即开始录屏”的分步遮罩页。
- **3B Agent**：结合多态签名异常、无障碍与录屏并发请求以及 `/data/local/tmp` 载荷落盘证据，快速识别工厂化远控并阻断。

## 5. 一手验证来源

- [From BlackCat to Panda Workshop: Inside the Evolving C2 Panel Behind RATHat - Cleafy](https://www.cleafy.com/cleafy-labs/from-blackcat-to-panda-workshop-inside-the-evolving-c2-panel-behind-rathat)

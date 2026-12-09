# [事件] The Hacker News披露微软追踪MacSync Stealer（2026-08）：30余轮换域名、zsh ClickFix与osascript全量窃密链

* **攻击类型**：高危命令诱骗（ClickFix）、信息窃密（macOS 原生工具链无文件窃密）
* **活跃时间与地区**：2026 年 8 月 19 日由 The Hacker News 援引 Microsoft Defender Experts（8 月 18 日报告）并结合 RST Cloud（5 月 8 日分析）披露；针对全球 macOS 终端，微软确认已发生实际数据外传，但未披露受害者数量与归因组织；本案关联超 30 个轮换域名，同期微软另在一场分发 MacSync 与 Atomic Stealer（AMOS）的 macOS ClickFix 活动中确认超 250 个前端域名（未确认与本案域名集重合）。
* **涉事软件与样本**：恶意家族为 MacSync Stealer（macOS 信息窃密木马）；依托交互式 `zsh` 终端及系统内置传输、解码、解压与 `osascript` 脚本组件执行；关联 30 余个并行运营与轮换基础设施域名（其中 `lalandscapelighting[.]com`、`lumenagnet[.]com`、`nailscanai[.]com`、`numericagent[.]com` 亦见于 RST Cloud 先前追踪集群）；原文未披露文件哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ClickFix 社工诱骗与交互式终端启动

* **行为序列与强迫交互**：
  1. 攻击者采用 ClickFix 社会工程学手法，引导受害者在本地交互式 `zsh` 终端会话中手动粘贴并执行恶意指令，从而绕过浏览器下载隔离（Quarantine）等常规校验防线。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统内置工具链拉取载荷与脚本化调度

* **行为序列与强迫交互**：
  1. 终端会话调用系统内置网络与编码解压工具，从轮换基础设施拉取并还原载荷。
  2. 后续阶段通过 `osascript` 结合 AppleScript 驱动本地 macOS 与 Unix 实用程序展开系统探测与资产收集。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：跨凭据库与开发者云资产全量采集

* **行为序列与强迫交互**：
  1. 木马系统性收集主机与用户信息、macOS 钥匙串材料、主流浏览器凭据、Cookie、会话数据及浏览历史。
  2. 同步扩展至高价值个人与开发者资产，覆盖 Apple Notes、SSH 密钥、AWS 凭证、Kubernetes 配置及常见用户目录敏感文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：本地暂存分片外传与痕迹清理

* **行为序列与强迫交互**：
  1. 窃取数据在临时目录完成汇聚压缩并切分为多个数据分片，经系统传输工具以 HTTP PUT 分片模式上传至并行轮换的控制端基础设施。
  2. 外传完成后立即删除临时归档、暂存目录与锁文件等本地痕迹以增加溯源难度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Microsoft Defender Experts 绘制的 MacSync Stealer 六步端侧攻击与分片外传流程图](../../../../assets/report_screenshots/p1_perm/thehackernews-com-f5e637719f_c9c302bd.png)

---

### 真实样本静态逆向与代码对抗特征

* **原生工具链组合执行**：全链依托 `zsh`、解码解压工具与 `osascript` 等系统预装能力串联载荷拉取、AppleScript 辅助采集与分片外传，减少传统独立二进制落盘暴露面。
* **并行轮换与跨域名稳定通信特征**：基础设施呈现多域名并行运行特征，虽然域名与部署构建令牌高频更换，但在进程父子链、固定 API 密钥头、统一路径模式及分片上传参数结构上保持高度一致，成为跨域名行为关联的核心依据。
* **系统级防御演进**：Apple 已在 macOS 26.4 及以上版本文档化三项针对性缓解机制，包括终端粘贴风险预警（针对近期未使用终端且无常见开发工具环境、来源为浏览器或聊天软件的粘贴操作）、剪贴板命令拦截以及覆盖内存直执行的本地 AppleScript/JXA 扫描。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Links 30+ Rotating Domains to MacSync Stealer Infrastructure - The Hacker News](https://thehackernews.com/2026/08/microsoft-links-30-rotating-domains-to.html)

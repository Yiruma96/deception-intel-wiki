# [事件] Aviatrix 企业级评估 Macfinger ClickFix 窃密活动（2026-09）：WebSocket 远控与桌面文档钥匙串全量暴露防护链

- **追踪批次**：`Hop-177B`
- **涉及地区**：全球（企业研发、金融、医疗与高校 macOS 终端防护视角）
- **披露/更新时间**：2026-09-25
- **§0 准入自检**：满足 §0 准入要求：基于 Aviatrix 威胁研究中心对 Macfinger ClickFix 的企业级影响评估，涵盖假 CAPTCHA 终端注入、广泛系统权限索取、WebSocket C2 与管理员密码/钥匙串/Desktop/Documents/Downloads/Photos/Notes 全量窃密防线。

## 1. 机制与诱骗面综述

2026 年 9 月 25 日，Aviatrix 威胁研究中心针对 **Macfinger ClickFix** 窃密活动发布企业级风险评估，指出随着企业研发、金融、医疗与高校环境中 macOS 终端普及，此类借假 CAPTCHA 诱导终端注入的社工窃密已造成直接合规与源码泄露威胁。载荷运行后会索取广泛系统权限、建立 WebSocket C2 通道并借 HTTP POST 全量外传管理员密码、macOS 钥匙串、Desktop/Documents/Downloads 文档、照片库与 Apple Notes 数据，单起企业失陷预估损失可达 2.5 万美元以上。

## 2. 端侧四阶段交互链

1. 阶段 1（高仿安全界面触发终端注入）：利用员工对常见人机校验界面的习惯性信任，引导在 Terminal 中粘贴执行初始下载命令。
2. 阶段 2（权限扩张与 WebSocket C2 建立）：载荷在终端落盘后索取广泛系统权限并建立持久化 WebSocket 控制通道。
3. 阶段 3（全量用户目录与凭据收割）：集中刮取管理员密码、钥匙串内容、桌面/文档/下载目录源码与机密文件、照片库及备忘录数据。
4. 阶段 4（HTTP POST 外传与零信任出口拦截）：将打包资产外传至未知外部基础设施，凸显企业出口白名单与零信任分段对止血的关键作用。

## 3. 核心要点提炼

- 全行业高敏数据波及：研发源码库、金融钥匙串与医疗受保护文档均位于 Desktop/Documents/Downloads 默认路径，极易被一键扫空。
- WebSocket + HTTP POST 双通道外联：结合控制通道与大文件上传通道，要求出口侧同时监控长连接与异常大包外发。
- 零信任最小权限与出口分段：收紧终端外连未知域名的出口策略可直接在最后一步阻断数据离境。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：在端侧监控终端派生进程遍历 `~/Desktop`、`~/Documents`、`~/Downloads`、钥匙串与 Notes 并同时建立异常 WebSocket/HTTP POST 外联的窃密链。
- **HSDR（高敏权限动态收敛）**：在企业 macOS 终端强制落地最小权限与受保护目录访问审批，并对未知外部 IP/域名实施出口阻断。
- **page-tagger**：在浏览器前置层拦截假 CAPTCHA 与“系统安全验证”类 ClickFix 诱导页面。
- **3B Agent**：结合终端粘贴事件、跨目录文件批量读取与异常出口流量告警，第一时间隔离失陷主机。

## 5. 一手验证来源

- [Macfinger ClickFix Campaign: macOS Information Stealer Analysis 2026 - Aviatrix](https://aviatrix.ai/threat-research-center/macfinger-clickfix-campaign-malware-analysis-2026-sans-33368/)

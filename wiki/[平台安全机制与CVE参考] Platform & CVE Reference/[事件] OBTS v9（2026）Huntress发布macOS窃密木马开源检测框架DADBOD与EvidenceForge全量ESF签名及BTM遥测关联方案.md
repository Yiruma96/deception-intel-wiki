# [事件] OBTS v9（2026）Huntress发布macOS窃密木马开源检测框架DADBOD与EvidenceForge全量ESF签名及BTM遥测关联方案

* **攻击类型**：macOS 窃密木马检测与跨会话遥测关联框架（关联假安装器、ClickFix 与假密码框诱骗的防御治理议题）
* **活跃时间与地区**：2026 年 10 月 · 全球（Objective by the Sea v9 会议发布；本地存档网页未披露具体发案量或感染规模）
* **涉事软件与样本**：防守侧开源工具为 Huntress 发布的检测框架 `DADBOD` 与确定性 ESF 遥测生成工具 `EvidenceForge`（结合 `Zeek` 网络流与 macOS `ESF` / `BTM` 遥测）；未披露具体单一在野恶意样本包名、域名或文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱骗投递与载荷变形（威胁背景）

* **行为序列与强迫交互**：
  1. 据既有档案记载，新型 macOS 信息窃取器持续借助假安装器、ClickFix 与假密码框变换载荷外观以规避传统静态查杀（注：本地同步存档的会议网页 `source.md` 仅捕获到未渲染前端模板占位符，未展开具体在野实例步骤）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无状态单点检测的遥测盲区

* **行为序列与强迫交互**：
  1. Huntress 研究指出，传统人工规则与单次无状态分析往往缺失代码签名身份、后台任务管理（BTM）持久化项与完整进程血缘上下文，难以将初期界面诱骗与后续窃密行为稳定串联。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：ESF 全量字段与 BTM 持久化关联（DADBOD / EvidenceForge）

* **行为序列与强迫交互**：
  1. 研究员 Stuart Ashenbrenner 在 OBTS v9 提出将实时命令行参数（`argv`）、`audit_token`、代码签名身份（`signing_id`、`team_id`、`cdhash`、`is_platform_binary`）、进程谱系及 BTM 后台启动项事件纳入统一关联分析模型。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨会话端网关联捕获钥匙串外传

* **行为序列与强迫交互**：
  1. 将端侧 `EvidenceForge` 生成的确定性 ESF/BTM 遥测与 `Zeek` 网络出站流跨会话关联，用于锁定 macOS 窃密木马从诱骗落地、驻留提权到钥匙串数据外传的完整异常链条。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [#OBTS v9.0: Talks (DADBOD & EvidenceForge for macOS Infostealer Detection) - Objective by the Sea](https://objectivebythesea.org/v9/talks.html)

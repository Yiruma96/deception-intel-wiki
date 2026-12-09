# [事件] Augur Security 2026基础设施预测报告（2026-10）：提前118天预警N26语音钓鱼Copybara与ClickFix复用网段链

* **攻击类型**：跨生态基础设施复用型社工诱导与供应链攻击（语音钓鱼 Vishing 投递银行木马 / ClickFix 与 InstallFix 假验证码及假更新终端注入 / 软件供应链投毒与 AI 基础设施滥用）
* **活跃时间与地区**：2026-06-17 至 2026-10-15（为期 17 周公开威胁报告回溯窗口，预测预警最早追溯至 2024-11-22） · 全球（涵盖欧洲 N26 银行客户、跨端开发者 CI/CD 及企业终端） · 实证覆盖来自 54 家发布机构（含 Unit 42、Microsoft、CrowdStrike、ESET、SentinelOne、Kaspersky Securelist 及 3 份 FBI IC3 公告）的 121 份公开威胁报告、共 1,245 个已披露 IOC，其中 243 个 IOC（19.5%，中位命中率 33.3%）在首次实网活跃前即被基础设施预测模型标红；19 份报告实现 100% IOC 命中，93 份含有效预测的报告中 59 份（63.4%）由预测模型抢先预警，中位提前期达 681 天
* **涉事软件与样本**：
  * **恶意家族与投递载荷**：Copybara（Android RAT）、Octagon（Android 银行与加密钱包木马）、Macfinger ClickFix（macOS 窃密活动）、DriveSurge、DOUBLECUP、CrocoRat、NetSupport RAT（WordPress 投递）、Silent Swap（加密货币剪贴板劫持器）、Insolent Hyena 集群、LokiBot、DCRat、PhantomEnigma、AMOS（macOS 窃密木马）、Linux SSH 挖矿僵尸程序、GlassWASM、Blind Eagle、GhostAction（GitHub Actions 窃密工作流）
  * **供应链与 AI 滥用载体**：npm 与 NuGet 仿冒包（typosquats）、被劫持 npm 包 `keyv` 与 `cacheable`、木马化 Open VSX 与浏览器扩展（假 VPN 浏览器扩展）、LiteLLM 网关与 Ollama 漏洞利用、OpenClaw 技能市场滥用
  * **预测高危复用网段与单点 IP IOC**：
    * `91.92.240[.]0/22`（横跨 10 份独立报告：DriveSurge、DOUBLECUP、OpenClaw、加壳服务、PhantomEnigma、BYOVD 工具包、直连 IP 恶意软件及每周 C2 狩猎；2025-09 预测，重要度 70–80）
    * `178.16.52[.]0/22`（3 份报告：Blind Eagle、酒店业 Photo ZIP 活动、直连 IP 恶意软件；2025-08 预测，重要度 70–80）
    * `158.94.208[.]0/22`（3 份报告：LokiBot `158.94.211[.]95`、DCRat、PhantomEnigma；2025-09 预测，重要度 70）
    * `178.236.252[.]0/24`（3 份报告：Silent Swap 剪贴板劫持器与假 VPN 扩展 `178.236.252[.]133`、Insolent Hyena；2025-01 预测，重要度 80）
    * `45.150.32[.]0/22`（3 份报告：GlassWASM、Octagon Android 银行木马 `45.150.34[.]77`、Macfinger ClickFix；2024-11 预测，重要度 80）
    * `151.241.99[.]0/24`（3 份报告：Check Point SmartConsole 零日利用、CrocoRat；2025-09 预测，重要度 50–60）
    * 典型单点与案例 IP：`37.148.161[.]44`（N26 语音钓鱼 Copybara，提前 118 天）、`193.32.204[.]199`（GhostAction，提前 163 天）、`151.240.151[.]223`（AI 主题 ClickFix/InstallFix，提前 174 天）、`158.94.211[.]95`（多阶段 LokiBot，提前 228 天）、`178.236.252[.]133`（Silent Swap/假 VPN，提前 477 天）、`45.150.34[.]77`（Octagon，提前 476 天）、`91.92.40.13`（同时承载 Linux SSH 挖矿僵尸与 AMOS macOS 窃密木马）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高危防弹托管网段前置预置与跨团伙复用

* **行为序列与强迫交互**：
  1. 不同威胁行为体在发起真实诱骗活动前数月甚至逾一年，集中从相同防弹托管池租用 IP 与网络段（如 `91.92.240[.]0/22`、`45.150.32[.]0/22`、`178.236.252[.]0/24`）。
  2. Augur 预测威胁情报模型基于 IP 地址与网段信誉赋予有效期与重要度评分（如重要度 70–80），在基础设施尚未被任何公开威胁报告收录前提前发出预警：
     * 针对 N26 语音钓鱼 Copybara 控制端 `37.148.161[.]44`：2026-02-14 预测，2026-06-13 首次实网观测（提前 **118 天**）。
     * 针对 GhostAction 窃密 C2 `193.32.204[.]199`：2026-03-21 预测，2026-09-01 首次实网观测（提前 **163 天**）。
     * 针对 AI 主题 ClickFix 与 InstallFix 诱饵 `151.240.151[.]223`：2025-08-16 预测，2026-02-07 首次实网观测（提前 **174 天**）。
     * 针对 Octagon Android 银行与加密钱包木马 `45.150.34[.]77`：2024-11-22 预测，2026-03-14 首次实网观测（提前 **476 天**）。
     * 针对 Silent Swap 剪贴板劫持器与假 VPN 扩展 `178.236.252[.]133`：2025-01-22 预测，2026-05-15 首次实网观测（提前 **477 天**）。
     * 单一网段 `91.92.240[.]0/22` 先后承载了互不关联的 10 份报告所涉活动，横跨 ClickFix 投递（DriveSurge、DOUBLECUP）、AI Agent 供应链滥用（OpenClaw）、BYOVD 工具包与加壳服务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：多渠道社工接触与高仿诱饵投放

* **行为序列与强迫交互**：
  1. **银行语音钓鱼线（N26 + Copybara）**：据 D3Lab 披露，攻击者通过电话冒充 N26 银行客服人员联系受害者（Vishing），诱导其按照电话指示执行后续应用安装操作。
  2. **ClickFix / 假更新 / 假验证码线**：9 份报告涉及 ClickFix 社工诱导（预测 IOC 占比达 **50.0%**，为各主题最高，6/9 抢先预警），涵盖 DriveSurge、DOUBLECUP、Macfinger、CrocoRat、WordPress 投递的 NetSupport RAT 以及 Push Security 披露的 AI 主题 ClickFix / InstallFix 诱饵页；另通过仿冒 VPN 浏览器扩展诱骗用户下载安装。
  3. **软件供应链与 AI 生态线**：17 份软件供应链报告中 14/15 抢先预警（IOC 命中率 38.7%），攻击者利用被攻陷的仓库维护者账号、npm/NuGet 仿冒包（typosquats）、木马化 Open VSX 与浏览器扩展，以及针对 LiteLLM 网关、Ollama 与 OpenClaw 技能市场的攻击触达开发与运维人员。
* **真实诱骗原话 / 界面文案**：

> **【供应链工作流伪装标签】**
> * `"security audit"`（GhostAction 活动中，被攻陷的维护者向数万个 GitHub 仓库推送的伪造「安全审计」GitHub Actions 工作流名称）
>
> **【原文转述话术】**
> * 电话语音钓鱼冒充客服：攻击者通过电话冒充 N26 客服（"Operators impersonated N26 support by phone"），随后催促受害者安装 Copybara Android RAT。
> * ClickFix 与假验证/假工具诱饵：多起活动分别采用假更新（fake updates）、假 CAPTCHA 人机验证（fake CAPTCHA）、AI 主题 InstallFix 诱饵及假 VPN 浏览器扩展（fake VPN browser extensions）作为初始接触伪装。

#### 阶段 3：端侧安装、命令执行与高危授权触发

* **行为序列与强迫交互**：
  1. **移动端银行木马侧载（Copybara / Octagon）**：在电话客服引导下，受害者在 Android 手机端下载并安装 Copybara Android RAT，或受诱骗安装 Octagon Android 银行与加密钱包木马，使木马获得设备侧执行与银行应用欺诈条件。
  2. **桌面端 ClickFix 与供应链触发**：ClickFix 诱导与 AI 主题 InstallFix 页面欺骗用户在本地终端执行指令或运行恶意负载；GhostAction 恶意工作流在 GitHub CI/CD 构建与运行环境触发执行；Silent Swap 与假 VPN 扩展则驻留浏览器环境接管剪贴板操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 电话持续逼装木马：冒充 N26 客服的攻击者在电话中推动受害者安装 Copybara Android RAT（"pushed victims to install the Copybara Android RAT for on-device fraud"）。

#### 阶段 4：复用基础设施 C2 回连与凭据、资金收割

* **行为序列与强迫交互**：
  1. **移动端端上银行与加密钱包欺诈**：Copybara Android RAT 回连提前 118 天被标红的 `37.148.161[.]44` 实施端上金融欺诈；Octagon 针对银行与加密货币钱包执行窃密并回连 `45.150.34[.]77`。
  2. **CI/CD 机密与云凭据批量窃取**：GhostAction 在数万个 GitHub 仓库中收割 CI/CD 机密（secrets）与云凭据，回传至 `193.32.204[.]199`。
  3. **剪贴板加密货币劫持与多家族并行窃密**：Silent Swap 加密剪贴板劫持器与假 VPN 扩展将窃取的剪贴板及敏感数据回传至 `178.236.252[.]133`（所属 `/24` 网段同时关联 BI.ZONE 披露的 Insolent Hyena 集群）；多阶段 LokiBot 通过 `158.94.211[.]95` 完成窃密回传。
  4. **按报告规模与主题呈现的网段拦截规律**：仅含 1 个 IOC 的 17 份聚焦报告（主要列举 C2 与投递服务器）预测命中率达 **100%**；2–5 个 IOC 的 54 份报告命中率为 **41.3%**；41 个及以上 IOC 的大型报告因混入短寿命基础设施、域名与哈希，命中率降至 **7.8%**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Predicted Before Published - Augur Security](https://www.augursecurity.com/post/predicted-before-published)

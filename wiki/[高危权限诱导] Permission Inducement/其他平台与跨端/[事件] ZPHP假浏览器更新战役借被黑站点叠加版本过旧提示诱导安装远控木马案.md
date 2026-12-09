# [事件] ZPHP假浏览器更新战役借被黑站点叠加版本过旧提示诱导安装远控木马案

* **攻击类型**：被黑站点挂马与界面覆盖仿冒 / 假冒浏览器更新诱骗 / 远程访问木马（RAT）与窃密木马投递
* **活跃时间与地区**：2023 年 6 月下旬首次观测，2023 年 8 月与 10 月分别由 Trellix 与 Proofpoint 披露 · 全球（波及联邦政府、金融机构及咨询服务业访客流量，Trellix 观测到某美国商会网站被植入脚本至少持续一天）
* **涉事软件与样本**：
  * 威胁集群与家族：ZPHP（又称 SmartApeSG），属假浏览器更新威胁生态（同期活跃集群还包括 SocGholish/TA569、RogueRaticate/FakeSG 与 ClearFake）
  * 伪装载体与载荷：仿冒 Google Chrome（及主流浏览器）更新包，典型压缩包名为 `UpdateInstall.zip` / `UpdateInstaller.zip`，内含一阶段脚本下载器 `Browser_portable.js`（部分变体投递 `.exe`）
  * 最终恶意软件：滥用合法远程管理工具 NetSupport Manager RAT（含 `client32.exe` 等组件）及 Lumma Stealer
  * 关键域名与代表指标：注入脚本路径 `/cdn/wds.min.php`、`/cdn-js/wds.min.php` 及筛选路径 `/zwewmrqqgqnaww.php`；示例关联域名 `altiordp[.]com`、`cheetahsnv[.]com`、`ponraj[.]com`；NetSupport 回连网关 `5.252.178.48:443`；代表样本 `UpdateInstaller.zip`（SHA-256：`b9711d8d6d1fd59ea9276a70e0b37c28ae26a105c325448e5d62f7858d61b8c2`）与 `Browser_portable.js`（SHA-256：`7f976e221ece8acac5f6ea32d2ad427a9bcb237e6a6f754043265073cc004ce1`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（合法高信誉网站挂马与后台过滤）

* **行为序列与强迫交互**：
  1. 攻击者不直接群发钓鱼邮件，而是批量入侵商会、企业等合法网站，在页面 HTML 中植入异步脚本标签，指向攻击者控制的二阶段域名路径（如 `/cdn-js/wds.min.php`）。
  2. 受害者通过日常合法邮件、新闻订阅、搜索引擎或直接浏览访问该被黑网站时，植入脚本在后台静默发起环境检测与流量筛选请求，屏蔽安全研究人员与自动化分析环境，延长挂马存活时间。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的可见界面文字（流量筛选在页面后台静默执行）。

#### 阶段 2：界面覆盖与假冒浏览器更新诱骗

* **行为序列与强迫交互**：
  1. 对通过筛选的真实访客，二阶段服务端返回混淆脚本，在原合法网站页面上动态创建全屏 `iframe` 覆盖原内容，使其在视觉与域名上下文上仍呈现为受害者主动访问的受信任站点。
  2. 覆盖页根据访客所用浏览器类型（主要瞄准市场份额最高的 Chromium/Chrome 浏览器）呈现版本过旧警示，反向利用用户安全培训中“信赖已知站点并及时更新浏览器”的心理，诱导点击更新按钮。
* **真实诱骗原话 / 界面文案**：

> **【伪造浏览器更新页按钮文案】**
> * `"Update Chrome"`（更新 Chrome）
>
> **【原文转述话术】**
> * 覆盖界面冒充 Chrome、Firefox 或 Edge 等浏览器厂商发出官方通知，宣称当前浏览器版本过旧需要立即更新，诱导点击页面更新链接获取“浏览器更新包”。

#### 阶段 3：诱导下载伪装更新包与手动触发脚本加载器

* **行为序列与强迫交互**：
  1. 受害者点击 `Update Chrome` 链接后，站点以 Base64 编码形式推送伪装更新压缩包 `UpdateInstall.zip`（部分变体推送含可执行程序的压缩包）。
  2. 受害者解压并手动双击运行其中的恶意脚本 `Browser_portable.js`，触发一阶段下载器向控制服务器拉取并执行二阶段混淆脚本 `Chrome_update.js`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗或文字提示。

#### 阶段 4：静默部署远控木马与终端接管

* **行为序列与强迫交互**：
  1. 二阶段脚本在本地 `C:\ProgramData` 目录落地并运行批处理文件，借助系统内置传输工具静默拉取便携版 7-Zip 解压组件、NetSupport Manager 远控软件包及安装脚本（Proofpoint 亦观测到同期分支投递 Lumma Stealer）。
  2. 安装脚本静默解压并配置 NetSupport 远控客户端回连外部网关（`5.252.178.48:443`），通过系统计划任务建立开机持久化，从而使攻击者获得主机远程控制权，进而实施信息窃取、内网探测与横向移动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **三阶段分离式挂马与流量过滤架构**：战役划分为“被黑站点极简注入（阶段 1）→ 独立域流量筛选与诱饵渲染（阶段 2）→ 终端载荷执行（阶段 3）”三层结构。ZPHP 利用带时间戳参数的二阶段校验接口按访客环境筛选投放对象，大幅提高安全团队复现取证与特征提取难度。
* **去 PowerShell 的多脚本组合规避**：与长期使用同类诱饵但依赖 PowerShell 和 WMI 落地载荷的 SocGholish（TA569）不同，ZPHP 改用填充大量冗余注释的混淆 JavaScript 下载器串联 Windows 原生批处理脚本与系统自带 `curl` 工具（伴随未激活的冗余 VBScript 文件）完成全链路组件拉取，绕过聚焦 PowerShell 的传统终端检测规则。
* **合法商业远控软件武器化与生态演进**：通过便携解压工具释放并隐蔽部署合法远程管理工具 NetSupport Manager，借助系统计划任务维持持久访问。同期假浏览器更新生态（如使用 HTA 的 RogueRaticate、利用云存储或区块链托管并支持多语种页面的 ClearFake）均呈现高复用社会工程诱饵与快速轮换基础设施的共性特征。
* **端侧与网络防御要点**：结合浏览器隔离与恶意二阶段域名阻断降低网页触发风险；在终端侧严格限制压缩包内直接启动脚本解释器，并重点审计非授权计划任务注册及商业远控客户端的静默落地。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Exploring New Techniques of Fake Browser Updates Leading to NetSupport RAT - Trellix](https://www.trellix.com/blogs/research/new-techniques-of-fake-browser-updates)
  * [Beware Fake Browser Updates: TA569, Rogueraticate & More | Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/are-you-sure-your-browser-date-current-landscape-fake-browser-updates)

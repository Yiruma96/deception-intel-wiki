# [事件] Dr.Web季度监测揭示Android.Proxy代理木马伪装实用工具占移动恶意检出逾22%将用户手机变为匿名跳板案

* **攻击类型**：恶意软件代理网络劫持与静默权限滥用（`Android.Proxy` 住宅代理僵尸网络 / `Android.Joker` 代理与扣费木马 / `Android.FakeApp` 欺诈引流）
* **活跃时间与地区**：2026 年第三季度（报告发布于 2026 年 10 月 1 日；数据统计截至 2026 年 8 月底） · 全球（含针对俄罗斯求职者的 `Android.FakeApp.2022` 定向欺诈） · `Android.Proxy.60.origin` 与 `Android.Proxy.61.origin` 合计占当季全部移动恶意软件检出量的 **22% 以上**；Google Play 当季检出 **50 余款**恶意应用；具备代理出口功能的 `Android.Joker` 变种已感染 **187,000 余台**设备，非法代理网络活跃租户达 **93 名**；同期 `Android.Banker` 占移动恶意检出 **18.06%**，`Program.FakeAntiVirus` 占非必要软件检出从 **44.10%** 升至 **51.09%**，`Adware.AdPush` 占广告软件检出 **39.46%**
* **涉事软件与样本**：恶意家族：`Android.Proxy.60.origin`、`Android.Proxy.61.origin`、`Android.Joker`（含 Google Play 伪装应用 `Special Camera` / `Android.Joker.2679`、`Color Messages` / `Android.Joker.2682`）、`Android.FakeApp.2022`、`Android.Banker.Mamont.263.origin`、`Android.SpyMax.17`、`Android.HiddenAds.4236`、`Android.MobiDash`；关联灰色/广告与伪装程序：`Program.FakeAntiVirus`（`.1` / `.5` / `.5.origin`）、`Program.FakeMoney.11`、`Program.CloudInject.1`（`Tool.CloudInject`）、`Tool.Obfuscator.TrashCode`（`.1` / `.2`，占比 69.01%）、`Tool.NPMod`（`.1` / `.3`，占比 19.16%）、`Tool.LuckyPatcher.2.origin`（占比 5.77%）、`Adware.AdPush`（`.3.origin` / `.21846`）、`Adware.Airpush.7.origin`（占比 10.34%）、`Adware.Opensite.15`（占比 7.90%）、`Adware.Bastion.1.origin`（占比 5.73%）；高危权限与能力：SMS 短信拦截、系统通知内容劫持、后台代理流量转发、设备与已安装应用/SIM卡/通话及短信记录采集（报告未披露具体包名、哈希与 C2 域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装应用分发

* **行为序列与强迫交互**：
  1. 攻击者将 `Android.Proxy` 代理模块或扩展了代理功能的 `Android.Joker` 木马，伪装成即时通讯工具、设备优化工具、相机应用（如 `Special Camera`）、短信美化应用（如 `Color Messages`）、文本识别工具及影视流媒体播放器等常见实用软件，通过 Google Play 官方商店（当季被检出逾 50 款）及第三方渠道向用户分发。
  2. 同季度的 `Android.FakeApp` 家族（如 `Android.FakeApp.2022`）则伪装为财务管理、家庭预算规划、笔记工具、求职软件及游戏上架 Google Play，初期正常提供表面功能以掩盖恶意意图。
  3. 同步活跃的 `Adware.Bastion.1.origin` 与 `Program.FakeAntiVirus` 分别伪装为系统优化工具与安全查杀软件，`Program.FakeMoney.11` 则以完成任务攒余额提现为饵诱导安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Android.FakeApp.2022` 加载仿冒俄罗斯国家政务门户 *Gosuslugi*（*Госуслуги*）徽标配色与风格的欺诈页面，展示高薪优厚条件的“在招职位”（`"current vacancies"`），承诺提交申请后即可“今日开始赚钱”（`"start earning today"`），并引导填写全名、年龄、国籍、手机号及预约“专员”（`"specialist"`）来电时段。
> * `Program.FakeAntiVirus` 向用户告警“检测到不存在的威胁”或将安全程序误判为恶意软件，随后推销购买完整版以“清除”（`"cure"`）所谓感染。
> * `Adware.Bastion.1.origin` 定期推送误导性通知，谎称设备存在低内存与系统错误，借“优化”（`"optimization"`）流程弹出广告。
> * `Program.FakeMoney.11` 伪造完成任务累计奖励的界面并列出主流银行及支付系统提现通道，声称达到特定门槛即可提现（实际永不兑付）。

#### 阶段 2：端内隐蔽保活与通信/通知权限窃取

* **行为序列与强迫交互**：
  1. 受害者安装并运行上述伪装实用工具后，`Android.Proxy.60.origin` 与 `Android.Proxy.61.origin` 在后台维持持久化代理服务，静默将受害者设备加入代理僵尸网络。
  2. 对整合了代理功能的 `Android.Joker` 变种，应用在后台同时请求或利用短信与通知读取能力，拦截银行及移动运营商下发的一次性确认码，在用户不知情的情况下私自订购付费移动增值服务。
  3. 同季流行的 `Android.HiddenAds.4236` 在感染后隐藏桌面图标以隐匿存在；`Program.CloudInject.1` 则借助远程服务器二次篡改并注入高危系统权限，使操纵者可远程弹窗、阻断应用运行或追踪设备上其他软件的安装与卸载。
* **真实诱骗原话 / 界面文案**：原文未披露 `Android.Proxy` 与 `Android.Joker` 在权限授予阶段的具体界面文案。

#### 阶段 3：未鉴权控制端调度与代理出口商业化租售

* **行为序列与强迫交互**：
  1. 受感染终端回连代理僵尸网络控制端（C2）完成注册，成为对应代理网络中的出口节点（exit node），使攻击者能够经由普通用户的移动终端网络重定向流量并隐藏真实源 IP。
  2. Dr.Web 实验室专家在分析其中一处未设置访问鉴权的 `Android.Joker` 代理僵尸网络 Web 控制面板时，直接观测到其运营统计数据：截至 2026 年 8 月底，已有超过 **187,000 台**设备被更新版 `Android.Joker` 木马感染并接入代理池，非法代理网络的活跃租户已达 **93 名**，黑产运营者借此直接对外售卖经由受害者网络的互联网接入服务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：流量匿名滥用、资费扣取与关联二次收割

* **行为序列与强迫交互**：
  1. 外部攻击者或代理网络租户通过受感染手机的本地网络出口转发任意恶意流量，将受害者设备转化为黑产匿名跳板。
  2. 对 `Android.Joker` 感染设备，受害者在毫不知情的情况下承担高额付费移动订阅扣费；对 `Android.FakeApp.2022` 等欺诈引流类应用，受害者提交的姓名、年龄、国籍与手机号等个人敏感信息被上传，供诈骗团伙后续实施精准电话或社交工程诈骗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Doctor Web Q3 2026 Mobile Virus Activity Review: Android.Proxy.60.origin & .61.origin Exceed 22% of Detections - Dr.Web](https://news.drweb.com/show/?i=15305&lng=en&c=38)

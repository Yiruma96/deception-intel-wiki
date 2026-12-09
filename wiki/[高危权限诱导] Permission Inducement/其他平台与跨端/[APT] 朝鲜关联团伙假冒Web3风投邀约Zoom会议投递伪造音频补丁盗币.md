# [APT] 朝鲜关联团伙假冒Web3风投邀约Zoom会议投递伪造音频补丁盗币

* **攻击类型**：社交工程与远程接入诱导（假冒熟人/Web3 风投 Zoom 视频会议投递伪造客户端补丁；同源团伙并行实施 GitHub 虚假招聘与远程桌面渗透）
* **活跃时间与地区**：2025 年上半年（SlowMist 2025 H1 报告披露 Hypersphere Ventures 合伙人 Mehdi Farooq 被盗全部 6 个加密钱包，掏空多年个人积蓄）；2025-12-04（ANY.RUN 联合 BCA LTD、NorthScan 披露 Lazarus / Famous Chollima 长期渗透监控调查） · 全球范围（重点面向欧美与 Web3 创业者、金融、加密及科技从业者）
* **涉事软件与样本**：伪造 `"upgraded version"` Zoom 安装包及假冒 Zoom 音频修复补丁（关联朝鲜关联组织 `dangrouspassword`）；Lazarus / Famous Chollima 远程控制工具链含 `AnyDesk`（观测 ID：`1686564829`、`1291915543`，预设密码 `123qwe!#QWE`）、`Google Remote Desktop`（`remoting_start_host.exe`，PIN `123456`）、`AstrillVPN`（出口 IP `194.33.45.162`）；浏览器扩展含 `Simplify Copilot`、`AiApply`、`Final Round AI`、`Saved Prompts (GPT)`、`OTP.ee` / `Authenticator.cc`；联络与钓鱼基础设施含 `t[.]me/peregrine423f`、`aaronzeeshan[.]slack[.]com`、`aaronsfazzy[.]slack[.]com`、`calendly[.]com/7codewizard/30min`、`github[.]com/7codewizard`、`github[.]com/neymafullstack`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗号冒充熟人或假冒 Web3 风投建立信任与邀约

* **行为序列与强迫交互**：
  1. **案例 1（假冒熟人/Zoom 合规会议盗币）**：2025 年上半年，Hypersphere Ventures 合伙人 Mehdi Farooq 在 Telegram 上收到熟人 `"Alex Lin"`（其真实账号此前已被长期盗控）发来的消息，对方以“合规要求（compliance requirements）”为由邀约参加 Zoom Business 会议，并声称另一位共同熟人也会参会，以此消除戒心。
  2. **案例 2（假冒风投/IT 劳工并行社工链路）**：ANY.RUN 报告指出，同一归因源（Lazarus / Famous Chollima）亦常假冒 Web3 风险投资人向初创团队发起融资视频会议；此外在 IT 劳工渗透分支中，攻击者通过 GitHub 批量发送 Pull Request 垃圾邀请（署名 `Neyma Diaz`，附 Calendly 预约链接）诱骗开发者出让身份与 24/7 笔记本远程访问权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Mehdi Farooq 遇袭案）】**
> * 冒充已被盗号的熟人 `"Alex Lin"` 通过 Telegram 联系受害者，以 `"compliance requirements"`（合规要求）为由邀请其加入 Zoom Business 会议，并提及另一位共同熟人将一同参会。
>
> **【GitHub 批量招聘诱饵原文（Famous Chollima 分支）】**
> * `"I’d like to offer your an opportunity that I think could be interesting. I run a US-based job hunting business... I’m looking for someone to attend these interviews on my behalf, using my name and resume... As for the pay, we can split the salary, and you can expect to make around $3000 per month."`（我想为你提供一个可能很有趣的机会。我经营着一家美国求职业务……我正在找人用我的名字和简历代我参加这些面试……至于报酬，我们可以平分薪水，你每月大约能赚 3000 美元。）

![阶段 1 实景（报告原图）：ANY.RUN、NorthScan 与 BCA LTD 调查中记录的 Lazarus（Famous Chollima）关联人员视频通话实景画面](../../assets/report_screenshots/p1_perm/medium-com-4f4729bbd1_f95ab0fd.png)

#### 阶段 2：投递伪造软件链接或诱导安装远控工具

* **行为序列与强迫交互**：
  1. 在 Mehdi Farooq 案中，受害者基于对熟人账号的信任，点击并下载了对方在链接中提供的伪造 `"upgraded version"`（升级版）Zoom 客户端。
  2. 在 Famous Chollima 招聘/协作场景中，化名 `"Aaron"` / `"Blaze"` 的招募者通过视频通话要求目标下载 `AnyDesk` 并设置指定连接密码 `123qwe!#QWE`，同时索要身份证件、地址、SSN 社安号、Payoneer/PayPal 或银行账户信息及 Gmail/LinkedIn 登录权限。
* **真实诱骗原话 / 界面文案**：

> **【远程接入与身份索取原话（Famous Chollima 招募者 Aaron / Blaze）】**
> * 视频通话中要求获取设备 `"access to my laptop 24/7"`（全天候访问笔记本权限），以便 `"he can work remotely from it"`（他能从该设备远程办公），并要求关闭背景虚化 `"remove my background"` 以看清设备。
> * Notepad 留言逼迫交付凭据：`"I want you to give me your all doc and info today so that I can start ASAP. And now, could you possibly log in your email and linkedin here in laptop?"`（我要你今天把所有证件和资料给我，好让我尽快开工。现在你能不能在这台笔记本上登录你的邮箱和 LinkedIn？）

#### 阶段 3：会中制造音频故障并施压诱导运行“Zoom 修复补丁”

* **行为序列与强迫交互**：
  1. 进入视频会议后，攻击者刻意制造“听不到声音”的音频故障，甚至搭配深度伪造（Deepfake）音视频营造真实参会假象。
  2. 攻击者以“无法完成通话、可能耽误融资或合规议程、建议改期”制造时间与机会焦虑，随后主动提出协助更新 Zoom 客户端或发送所谓 `"Zoom fix"` 音频修复补丁。
  3. 受害者在急于恢复会议的心理压力下运行该补丁，触发内嵌后门。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Zoom 假会议音频故障诱骗）】**
> * 会中受害者遭遇音频故障时，参会对方（假冒风投或熟人）声称完全听不到声音并提议改期，随后主动提出协助升级 Zoom 客户端或分享 `"Zoom fix"` 补丁，诱使受害者执行恶意程序。

#### 阶段 4：设备接管、持续聊天麻痹与钱包资产洗劫

* **行为序列与强迫交互**：
  1. 恶意补丁触发后门后，攻击者在数分钟内完全接管 Mehdi Farooq 的主机控制权，提取密钥并盗空其全部 6 个加密货币钱包。
  2. 在盗币实施全过程中，攻击者仍在 Telegram 上继续与受害者闲聊以麻痹其警觉、拖延发现时间；事后确认该次攻击疑似由朝鲜关联黑客组织 `dangrouspassword` 实施。
  3. 在同类远控渗透中，Lazarus 成员接入主机后立即执行 `dxdiag`、`systeminfo` 探测硬件与网络归属，配置 `Google Remote Desktop` 持久化通道，并同步加载 AI 面试/求职辅助扩展与 OTP 插件继续扩大渗透。
* **真实诱骗原话 / 界面文案**：

> **【盗币同步麻痹话术原文（Mehdi Farooq 遇袭案）】**
> * 攻击者在后台窃取 6 个钱包资产的同时通过 Telegram 照常寒暄调侃：`"See you in Singapore"`（新加坡见）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SlowMist: 2025 Mid-year Blockchain Security Report (EN PDF)](https://www.slowmist.com/report/SlowMist-first-half-of-the-2025-report(EN).pdf)
  * [ANY.RUN: Inside Lazarus Group's Fake Call & IT Workers Scheme](https://medium.com/@anyrun/smile-youre-on-camera-a-live-stream-from-inside-lazarus-group-s-it-workers-scheme-fdc952c02bbf)

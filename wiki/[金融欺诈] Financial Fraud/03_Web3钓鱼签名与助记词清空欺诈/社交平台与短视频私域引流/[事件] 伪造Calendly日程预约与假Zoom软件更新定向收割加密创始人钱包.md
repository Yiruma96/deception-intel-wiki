# [事件] 伪造Calendly日程预约与假Zoom软件更新定向收割加密创始人钱包

* **攻击类型**：高危权限诱导 · 假冒视频会议/采访社工、伪造会议客户端更新与远程控制权限欺骗（OWASP Web3 攻击向量 WA05）
* **活跃时间与地区**：2021 年持续活跃并在 2025 年上半年爆发（SlowMist 2025 半年报与 OWASP Web3 Top 15 披露） · 全球 Web3 项目创始人、投资人及加密行业求职者 · SlowMist 统计 2025 年上半年区块链安全事件 121 起、总损失约 23.73 亿美元；单案中 Hypersphere Ventures 合伙人 Mehdi Farooq 名下全部 6 个加密钱包被瞬间盗空；GrassCall 行动致数百名受害者钱包被盗，Recorded Future 归因同类假面试/会议骗局自 2021 年以来累计窃取超 500 万美元
* **涉事软件与样本**：
  * 伪装身份与渠道：被劫持的熟人 Telegram 账号（如 `"Alex Lin"`）、伪冒 `"Bloomberg Crypto"` 记者的 X 账号与 Calendly 预约链路、CryptoJobsList 与 WellFound 上的虚假招聘方 `"ChainSeeker.io"`
  * 恶意软件与家族：假冒 `"Zoom Business"` 升级版客户端与后门更新包（疑似朝鲜关联组织 `"dangrouspassword"`）、恶意定制会议软件 `"GrassCall"`（俄语团伙 `"Crazy Evil"` 投放 Windows 端 `Rhadamanthys` 与 macOS 端 `AMOS Stealer` 窃密木马）、`ELUSIVE COMET` 团伙滥用的 Zoom 原生远程控制功能
  * 滥用高危能力：桌面端本地可执行文件/更新包运行权限、Zoom 远程桌面控制授权（Remote Control）、本地浏览器钱包插件及助记词/私钥文件访问权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：劫持熟人账号或冒充媒体/雇主发起日程邀约

* **行为序列与强迫交互**：
  1. **案例一（Hypersphere Ventures 合伙人 Mehdi Farooq 遇袭案 — 疑似 `dangrouspassword`）**：攻击者事先攻陷受害者熟人 `"Alex Lin"` 的真实 Telegram 账号，冒充本人私信 Farooq，以「合规要求」为由邀请其参加 Zoom Business 会议，并特意提及另一位双方共同熟人也将参会，借熟人背书彻底打消戒心。
  2. **案例二（`ELUSIVE COMET` 仿冒媒体采访案）**：攻击者冒充 `"Bloomberg Crypto"` 媒体记者，通过 X 平台私信 Web3 创始人或行业高管邀约采访，并发出 Calendly 日程预约链接完成正式排期，营造高度可信的商务流程感。
  3. **案例三（`Crazy Evil` / `GrassCall` 假招聘面试案）**：俄语攻击团伙在 CryptoJobsList 与 WellFound 发布虚假项目 `"ChainSeeker.io"` 的招聘岗位，邀约加密行业求职者进入定制视频会议进行线上面试。
* **真实诱骗原话 / 界面文案**：

> **【Telegram 熟人劫持私信原话与托词（Farooq 案）】**
> * 借 `"compliance requirements"`（合规要求）邀约加入 Zoom Business 会议，并持续寒暄调侃 `"See you in Singapore"`（新加坡见）以稳住受害者情绪。
>
> **【原文转述话术】**
> * 冒充 `"Bloomberg Crypto"` 通过 X 与 Calendly 邀约视频采访（OWASP WA05 援引 Trail of Bits 与 Malwarebytes 报告转述）。
> * 在招聘平台以 `"ChainSeeker.io"` 雇主名义邀请候选人下载指定会议软件参加线上面试（OWASP WA05 援引 BleepingComputer 报告转述）。

![阶段 1 实景（报告原图）：OWASP Web3 攻击向量 Top 15 全景榜单，将「WA05 — Fake Interview & Video Call Social Engineering（假面试与视频通话社工）」列为非智能合约核心威胁之一](../../../assets/report_screenshots/p1_perm/scs-owasp-org-3de0cec1bd_5c0f4dee.png)

#### 阶段 2：投递假会议安装包或伪造会场深度伪造交互

* **行为序列与强迫交互**：
  1. 在假 Zoom 更新链路中，攻击者先向受害者发送伪造会议邀请链接，诱导其下载所谓的 `"upgraded version"`（升级版）会议软件（实为夹带木马的假冒客户端）；在 `GrassCall` 行动中，求职者被直接引导下载安装恶意定制会议程序 `"GrassCall"`。
  2. 进入视频会场后，部分攻击者使用深度伪造（Deepfake）生成的音视频冒充高管、技术专家或熟人参与对话，利用逼真的音画反馈维持现场真实感。
* **真实诱骗原话 / 界面文案**：

> **【下载诱饵命名】**
> * `"upgraded version"`（Zoom 升级版本） / `"meeting software."`（会议软件） / `"GrassCall"`（指定面试会议客户端）

#### 阶段 3：制造音视频故障诱导安装后门更新或冒名骗取远程控制权

* **行为序列与强迫交互**：
  1. **故障诱导更新（Farooq 案）**：会议进行中故意制造音频故障，随后「熟人」顺理成章地提出协助升级 Zoom 客户端以解决无声问题；受害者执行对方发来的更新包后，终端后门即刻触发。
  2. **显示名伪装骗取远程控制（`ELUSIVE COMET` 案）**：攻击者在 Zoom 通话中将自身参会昵称改为 `"Zoom"`，随即发起 Zoom 原生远程控制（Remote Control）请求，使终端弹出的权限确认框看起来像是 Zoom 官方系统提示，诱导受害者点击批准从而交出完整系统控制权。
* **真实诱骗原话 / 界面文案**：

> **【Zoom 远程控制权限弹窗仿冒显示名（ELUSIVE COMET）】**
> * `"Zoom"`（将攻击者账号更名为 Zoom，令系统远控授权弹窗伪装成官方组件请求）
>
> **【原文转述话术】**
> * 会场出现音频故障后，对方主动提出协助受害者更新 Zoom 客户端以修复问题（SlowMist 2025 半年报转述）。

#### 阶段 4：端侧静默接管、信息窃密与钱包清空

* **行为序列与强迫交互**：
  1. 恶意更新包或远控权限生效后，攻击者在数分钟内取得主机控制权，部署窃密木马（如 Windows 端 `Rhadamanthys`、macOS 端 `AMOS Stealer`）或直接远控操作。
  2. 攻击者提取终端存储的浏览器钱包数据、私钥/助记词、云端资料与登录凭据，并迅速发起未授权链上转账。
  3. 在 Farooq 案中，攻击者一边在 Telegram 保持日常聊天麻痹受害者，一边在数分钟内将其全部 6 个加密钱包资产清空，卷走多年个人积蓄。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SlowMist: 2025 Mid-year Blockchain Security Report (PDF)](https://www.slowmist.com/report/SlowMist-first-half-of-the-2025-report(EN).pdf)
  * [OWASP: Web3 Attack Vectors Top 15](https://scs.owasp.org/sctop10/Web3-Attack-Vectors-Top15)

# [事件] 仿冒Discord验证机器人私信诱骗扫码与假登录页劫持会话

* **攻击类型**：凭据钓鱼与会话劫持（被盗账号/好友私信社会工程 × "Is this you" / `#shame` 曝光频道诱导 × 恶意二维码扫码登录与虚假 Nitro/验证钓鱼）
* **活跃时间与地区**：2022 年 7 月首次集中披露（Malwarebytes 于 2022 年 7 月报道 `#shame` 频道二维码钓鱼变体；Kaspersky 威胁中心收录了虚假 Nitro 赠礼、仿冒验证及账号钓鱼等长期变体） · 全球范围（Discord 桌面端与移动端跨平台用户） · 具体受感染账号总量未在原始报告中公布，报告指出已有多名用户收到相关私信并在扫码后丧失账号控制权，继而引发联系人链式传播。
* **涉事软件与样本**：
  * **受波及平台与客户端**：Discord（桌面端/网页端及移动端 App 的二维码扫码登录机制）
  * **涉案恶意 Discord 服务器与频道名称**：`Shame | Exposing | Packing | Arguments`（内设 `#shame` 频道）
  * **钓鱼传播载体**：已失陷的 Discord 用户/好友账号发送的私信（DM）与服务器邀请链接（`[url]`），以及引导进入频道后的二维码登录验证界面（另有 Kaspersky 披露的虚假 Discord Nitro 赠礼与常规钓鱼登录页变体）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：通过被盗好友账号发送“违规曝光”恐吓私信（接触与引流）

* **行为序列与强迫交互**：
  1. 攻击者操纵已攻陷的 Discord 好友账号向目标用户发送私信（DM），沿用社交媒体常见的 `"Is this you"` 社工套路，谎称在某频道发现与受害者同名、同头像的账号向女生发送了不当内容。
  2. 私信以“在解释清楚之前先拉黑你”“不想让好友列表里存在变态”相威胁，制造强烈社交焦虑与自证清白的紧迫感，并附上指向恶意服务器的链接（`[url]`）要求受害者前往 `#shame` 频道查看所谓“曝光证据”。
  3. 在其余同类 Discord 钓鱼变体（Kaspersky 威胁中心收录）中，攻击者亦以虚假 Discord Nitro 赠礼或仿冒账号验证通知作为诱导入口。
* **真实诱骗原话 / 界面文案**：

> **【Discord 私信恐吓诱饵（Malwarebytes 披露原文）】**
> * "heyy ummm idk what happened of its really you but it was your name and the same avatar and you sent a girl erm **** stuff like what the ****? [url] check #shame and youll see. anyways until you explain what happened im blocking you. sorry if this is a misunderstanding but i do not wanna take risks with having creeps on my friendslist."（“嘿 呃 我不知道发生什么了，如果是你本人吗，但那是你的名字和一样的头像，而且你给一个女生发了 呃 **** 的东西，这到底怎么回事？[url] 去 #shame 看看你就知道了。总之在你解释清楚之前我会拉黑你。如果是误会抱歉，但我不想冒着好友列表里有变态的风险。”）
>
> **【原文转述话术】**
> * 另据 Kaspersky 威胁中心摘要，同类 Discord 诈骗亦常采用虚假 Nitro 赠礼（"fake Nitro giveaways"）等诱饵实施账号钓鱼。

---

#### 阶段 2：诱导进入涉诈服务器与“验证/曝光”频道

* **行为序列与强迫交互**：
  1. 受害者出于自证清白或核实截图的焦虑，点击私信中的邀请链接，跳转进入名为 `Shame | Exposing | Packing | Arguments` 的恶意 Discord 服务器。
  2. 受害者试图访问其中的 `#shame` 频道查看所谓曝光内容时，界面并不直接展示消息，而是要求访客先完成“登录/验证”前置步骤。
* **真实诱骗原话 / 界面文案**：

> **【涉诈服务器与频道名称】**
> * 服务器名：`Shame | Exposing | Packing | Arguments`
> * 目标频道：`#shame`

---

#### 阶段 3：诱导手机端扫描恶意二维码或提交账号凭据

* **行为序列与强迫交互**：
  1. 访客进入 `#shame` 频道或外部关联页面后，被要求通过扫描页面展示的 Discord 登录二维码（QR Code）来完成所谓身份核验或查看频道权限解锁；在常规钓鱼页面变体中，则要求直接输入账密及双因素认证（2FA）动态码。
  2. 受害者误将攻击者远程生成的登录二维码当作入群/查看频道的验证二维码，使用已登录本人账号的手机端 Discord 扫码并确认授权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 进入该频道的访客被要求通过扫描二维码完成登录（"Visitors to the channel are asked to log in via a QR code"）。

---

#### 阶段 4：劫持有效会话、夺取账号并向联系人链式群发传播

* **行为序列与强迫交互**：
  1. 受害者使用手机端扫码确认后，攻击者端立即获得该账号的合法登录会话授权，受害者随即失去对自身 Discord 账号的访问控制权。
  2. 接管账号后，攻击者立即控制该被盗账号，向受害者的好友与联系人列表自动批量发送完全相同的 `"Is this you"` / `#shame` 钓鱼私信，形成在 Discord 社交关系链中持续扩散的蠕虫式传播闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Discord Scams: How to Spot Them and Protect Your Account - Kaspersky](https://me-en.kaspersky.com/resource-center/threats/discord-scams)
  * [Discord Shame channel goes phishing - Malwarebytes](https://www.malwarebytes.com/blog/news/2022/07/discord-shame-channel-goes-phishing)

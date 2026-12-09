# [事件] Telegram Mini-App与TON生态假点击赚币空投Drainer钓鱼潮

* **攻击类型**：金融欺诈 · 即时通讯内置小应用钓鱼、假冒加密空投（Airdrop）与名人赠品账号劫持（Telegram Mini-App Phishing / Account Hijacking）
* **活跃时间与地区**：2024 年全年持续高发并延续至 2025 年（卡巴斯基 2025 年 2 月发布 2024 年度报告及专题博客披露） · 全球范围（俄语与英语双语同步投放，波及近 10 亿 Telegram 全球用户生态） · 卡巴斯基安全解决方案在 2024 年共拦截 **893,000,000+（超过 8.93 亿）** 次钓鱼链接点击尝试（较 2023 年近 7.1 亿次增长 **26%**）；假冒“papakhas”数字礼物诱饵针对官方限量 **29,000 份** 的稀缺空缺定向收割粉丝
* **涉事软件与样本**：伪装平台/载体：Telegram 内置 **Mini Apps（小程序/小应用）**；仿冒合法市场平台：**Portals**（合法官方机器人用户名为 `@portals`，钓鱼小程序在资料页嵌入官方频道链接混杂视听）；借势热点 IP 与资产载体：**Telegram Gifts**（NFT 数字礼物）、**Toncoin（TON）**、**TON 钱包**、**Hamster Kombat** 加密点击赚币游戏、**TikTok Shop**（同类多品牌钓鱼潮）；冒用名人：**Snoop Dogg**、UFC 选手 **Khabib Nurmagomedov**（“papakhas”传统帽数字藏品），以及 2024 年同类假名人赠品模板冒用的 **Jennifer Aniston**、**Beyoncé** 等

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：热点借势与高仿空投/名人赠品私信引流

* **行为序列与强迫交互**：
  1. 攻击者紧盯 Telegram 生态与加密市场热点（如 2024 年爆火的点击赚币游戏 **Hamster Kombat**、**TON 钱包** 生态，以及与 Snoop Dogg、Khabib Nurmagomedov 等名人联名的 NFT 数字藏品 **Telegram Gifts**），通过私信（DM）或虚假社媒帖向潜在受害者定向推送“零投入免费领取高价空投/数字礼物”消息，重点收割在目标运动员或热门项目频道内活跃的粉丝群体。
  2. 例如在卡巴斯基专题披露的案例中，Telegram 曾与 Khabib Nurmagomedov 联合推出达吉斯坦传统帽“papakhas”数字礼物拍卖（Telegram 创始人 Pavel Durov 曾在 X 与 Telegram 发文宣传，Khabib 亦曾转发后在拍卖结束删除）。由于官方仅限量发行 **29,000 份**，大量粉丝未能购得；诈骗分子随即借此供需缺口向该运动员频道活跃用户群发“免费领取专属礼物”的私信诱饵，声称领到后可装饰个人资料或转售换取 Toncoin。
  3. 为提升批量投放效率，攻击者使用生成式 AI 同时制作俄语与英语双语引流文案；部分俄语诱饵因赶工甚至遗留了 AI 询问攻击者的提示词残片。同时，2024–2025 年间同源“假冒名人社媒赠品”钓鱼还通过伪造高赞 Instagram 帖文叠加“剩余库存倒数”制造紧迫感。
* **真实诱骗原话 / 界面文案**：

> **【俄语引流消息遗留的 AI 生成提示词残片（原文实录）】**
> * `"Do you need bolder, more official, or humorous options?"`（中文直译：“您需要更大胆、更正式还是更幽默的选项？”——攻击者在俄语钓鱼诱饵中遗漏删除的神经网络确认提问）
>
> **【假冒名人社媒赠品页面倒数与帖文文案（2024 年报告同类实景原话）】**
> * `"10,000 Macbook Giveaway"` / `"3128 MACBOOKSREMAINING"` / `"Dear FRIENDS!!! My Macbook PRO giveaway is now LIVE. 10,000 macbooks to giveaway. They're going fast!! Good luck!"`（中文直译：“10,000 台 MacBook 赠品派送 / 剩余 3128 台 MacBook / 亲爱的朋友们！！！我的 MacBook PRO 赠品活动现已上线。共赠送 10,000 台 MacBook，抢得很快！！祝好运！”）
> * `"10 000 Macbook à gagner"` / `"2653 MACBOOKS RESTANTS"` / `"Chers AMIS ! Mon offre de Macbook PRO est maintenant EN LIGNE. 10 000 macbooks à distribuer. Ils partent vite ! Bonne chance !"`（中文直译：“10,000 台 MacBook 待赢取 / 剩余 2653 台 MacBook / 亲爱的朋友们！我的 MacBook PRO 赠品活动现已上线。10,000 台 MacBook 待发放，正在迅速领完！祝好运！”）
>
> **【原文转述话术】**
> * 陌生账号通过私信联系目标用户，声称其运营着完全合规的空投活动，用户无需任何投资即可免费领取若干 Telegram Gifts 数字礼物，并强调可将其挂载至个人主页或出售换取 Telegram 原生代币 Toncoin。

![阶段 1 实景（报告原图）：2024 年卡巴斯基钓鱼报告披露的假冒名人（Jennifer Aniston）限时限量赠品诱饵页面，展示虚假蓝标认证、292 万点赞与剩余库存倒数](../../../assets/report_screenshots/p3_ff/www-kaspersky-com-175ff230e2_9b36ecb2.png)

![阶段 1 实景（报告原图）：2024 年卡巴斯基钓鱼报告披露的法语版假冒名人（Beyoncé）限时限量赠品诱饵页面，同源复用限量倒数话术](../../../assets/report_screenshots/p3_ff/www-kaspersky-com-175ff230e2_d60e6b16.png)

*(注：上述两张截图为卡巴斯基 2024 年度钓鱼报告所载“假冒名人社媒赠品”同源钓鱼页面原图，其以限量倒数与高仿蓝标社媒界面引流的机制与 Telegram 名人数字礼物钓鱼一脉相承。)*

#### 阶段 2：免外跳直接唤起 Telegram 内置高仿 Mini-App

* **行为序列与强迫交互**：
  1. 与传统诱导用户点击外部链接跳转浏览器钓鱼网页不同，本案攻击者直接在 Telegram 内部创建并托管钓鱼 **Mini App**。受害者只需点击私信或机器人消息中的内嵌按钮，即可直接在官方 Telegram 客户端界面内打开小应用，无需跳转至外部浏览器（因而不会出现外部浏览器地址栏与可疑域名提示）。
  2. 攻击者冒用合法应用分发与交易平台 **Portals** 的品牌名称，批量创建视觉外观与真实 Portals 几无二致的高仿 Mini App，并将其包装为免费空投/赠品领取入口。
  3. 为进一步降低受害者戒心，钓鱼 Mini App 在其资料页中故意挂上 **Portals 的官方 Telegram 频道链接** 进行背书（但实际上合法 Portals Market 机器人的唯一官方用户名为 `@portals`，与钓鱼机器人并不相同），同时在页面内为每位用户设置看似合理的“每人限领数量上限”。
  4. 由于 Telegram 在 Mini App 上线前几乎不对其代码、功能逻辑或开发者意图进行事前审核（与 Google Play 或 App Store 的上线审核形成鲜明对比，Telegram 平台审查高度依赖事后投诉或执法介入的被动响应），受害者往往误以为“既然运行在官方 Telegram App 内部，必然经过官方审核”，从而彻底放松警惕。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼 Mini App 界面模仿 Portals 官方视觉设计，宣称为合法免费空投（airdrop）活动，并为每位用户设定看似可信的礼物领取限额，以此强化活动真实性。

#### 阶段 3：以“领奖验证”为由诱导输入账号凭据或连接 TON 钱包

* **行为序列与强迫交互**：
  1. 在钓鱼 Mini App 的首个或后续交互界面中，页面向受害者展示“填写字段即可领取礼物（receive a gift）”的引导流程，要求受害者重新进行身份认证。
  2. 在 Telegram 账号劫持变体中，Mini App 内嵌高仿登录表单，诱导用户输入手机号码、Telegram 一次性登录验证码以及两步验证密码；在 TON 生态与点击赚币变体（如假借 **Hamster Kombat** 与 **TON 钱包** 热度的活动）中，则诱导用户连接 TON 钱包并批准后续交互请求。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体话术原句，仅指出界面以“填写字段领取礼物（receive a gift）”的名义要求输入手机号、验证码及登录凭据。

#### 阶段 4：即时劫持 Telegram 账号或收割钱包资产

* **行为序列与强迫交互**：
  1. 一旦受害者在内置 Mini App 的表单中提交手机号码、一次性验证码与密码，相关凭据便实时回传至攻击者服务器。
  2. 攻击者随即接管并控制受害者的 Telegram 账号（若未及时在 24 小时黄金窗口内采取恢复措施，账号将面临永久丧失风险）；受害者不仅无法获得任何承诺的 NFT 数字礼物或空投代币，还可能因账号被盗沦为攻击者继续向好友群发钓鱼诱饵的跳板，或在已连接的 TON 钱包与关联服务中遭受进一步资产损失。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Blog: Telegram Mini-App Phishing](https://www.kaspersky.com/blog/telegram-mini-app-phishing/55041)
  * [Kaspersky: 900 Million Phishing Attempts Report](https://www.kaspersky.com/about/press-releases/kaspersky-reports-nearly-900-million-phishing-attempts-in-2024-as-cyber-threats-increase)

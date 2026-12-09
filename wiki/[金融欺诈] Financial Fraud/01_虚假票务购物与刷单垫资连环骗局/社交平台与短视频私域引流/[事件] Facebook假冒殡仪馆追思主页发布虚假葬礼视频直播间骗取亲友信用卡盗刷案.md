# [事件] Facebook假冒殡仪馆追思主页发布虚假葬礼视频直播间骗取亲友信用卡盗刷案

* **攻击类型**：金融欺诈与网络钓鱼（社交媒体假冒逝者追思群组/虚假葬礼直播付费墙信用卡盗刷 + 冒充殡仪馆员工向丧属电话/短信勒索）
* **活跃时间与地区**：2023 年 6 月 – 2024 年 9 月（FTC 于 2023 年 6 月 15 日预警冒充殡仪馆员工骗局；KrebsOnSecurity 于 2024 年 9 月深度披露 Facebook 虚假葬礼直播群组产业） · 美国、欧美及全球（幕后黑产基础设施溯源指向孟加拉国拉杰沙希 `Rajshahi` 与达卡 `Dhaka`，托管于德国 Hetzner 机房） · 单台关联服务器 IP `148.251.54.196` 上托管了**近 6,000 个域名**（含数百个视频直播相关域名及数千个含 `.bd`/`bd` 字符的域名）；Facebook 上存在大量针对各类葬礼及社区活动（毕业典礼、音乐会、颁奖礼、婚礼、牛仔竞技及警方社区活动）的山寨直播群组
* **涉事软件与样本**：涉案社交平台为 **Facebook（Meta）**；假冒葬礼/活动直播钓鱼域名包括 **`livestreamnow[.]xyz`**（2023 年 11 月注册）、**`watchliveon24[.]com`**、**`foxsportsplus[.]com`**、**`live24sports[.]xyz`**、**`onlinestreaming[.]xyz`**、**`apkdownloadweb[.]com`**、**`espnstreamlive[.]co`**、**`skysports[.]live`**，以及拼接式复合域名 **`watchliveon24[.]com.playehq4ks[.]com`**、**`livestreaming24[.]xyz.allsportslivenow[.]com`**；关联 IP **`148.251.54.196`**（德国 Hetzner）；DNS 与托管商包括 **`webhostbd[.]net`**、**`cloudswebserver[.]com`**；DomainTools 与 Constella Intelligence 窃密日志溯源披露的关联实体与人员：`apkdownloadweb`（注册于孟加拉国 `Rajshahi`）、`Mazidul Islam`、`Mehedi Hasan` / `Mohammod Mehedi Hasan`（关联邮箱 `webhostbd.net@gmail.com` 与博客 `gadgetsbiz[.]com`）、`Mohammod Abdullah Khondokar`（达卡 `Dhaka`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（窃取公开讣告信息建立假冒追思群组，或直接冒充殡仪馆致电丧属）

* **行为序列与强迫交互**：
  1. **分支 A（Facebook 假冒葬礼直播群组——KrebsOnSecurity 2024 年 9 月披露）**：诈骗团伙批量搜索并抓取近期逝者的公开信息，在 Facebook 上为刚去世的人创建“追思纪念群组（Memorial Group）”。所有此类群组均盗用逝者本人照片作为群组头像，并在页面中准确标出真实的葬礼举行日期与时间（如读者 George 发现好友刚去世，Facebook 上随即出现纪念该好友的群组并列出正确葬礼时间；George 的另一位女性朋友在两周前好友去世时也遭遇完全相同手法）。该团伙还将同一套手法扩展至毕业典礼、演唱会、颁奖礼、婚礼、牛仔竞技，甚至盗用美国马萨诸塞州普林普顿（Plympton, Mass.）警局主办的社区活动 `"Plympton Night Out"` 创建两个山寨直播群组。
  2. **分支 B（冒充殡仪馆员工直接施压丧属——FTC 2023 年 6 月披露）**：另一类关联变体中，诈骗分子通过电话、短信或电子邮件直接联系正处于丧亲之痛中的家属，冒充承接丧事的殡仪馆工作人员（例如 FTC 博客留言者 Deniece Leistner 于 2023 年 6 月 19 日反映，骗子前一天致电其父亲，经她直接联系殡仪馆核实确系本地正在发生的骗局）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（假冒追思群组主页与冒充殡仪馆话术）】**
> * Facebook 假冒追思群组主页列出逝者照片与真实的葬礼时间、日期，宣称可通过页面提供的外部链接在线观看葬礼现场视频直播（`"live stream"`），部分假冒主页还会以逝者名义向亲友募集所谓“丧葬/纪念捐款”。
> * 冒充殡仪馆员工的来电/短信/邮件向悲痛中的家属谎称：除非家属立即支付更多费用，否则葬礼将被直接取消（`"unless the family pays more money immediately, the funeral will be canceled"`）。

#### 阶段 2：诱导关注并点击跳转至山寨直播或高仿付费页面

* **行为序列与强迫交互**：
  1. 逝者的好友、关注者与远方亲友因无法亲自到场吊唁，看到包含逝者遗像与准确葬礼时间的 Facebook 群组后纷纷点击订阅（subscribe）等待直播；部分亲友甚至因此误以为葬礼已安排线上直播而放弃到场，最终错过了与逝者告别的真实仪式。
  2. 当亲友在葬礼时间临近时点击群组内的“观看直播（live stream）”链接，页面立即从 Facebook 站外跳转至攻击者新近注册的山寨视频流媒体域名（如 `livestreamnow[.]xyz`、`watchliveon24[.]com.playehq4ks[.]com`、`livestreaming24[.]xyz.allsportslivenow[.]com`，以及假冒警局社区活动直播的 `espnstreamlive[.]co` 和 `skysports[.]live`）。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体话术。

#### 阶段 3：设置付费墙门槛索取信用卡全套信息或不可逆汇款

* **行为序列与强迫交互**：
  1. **虚假直播间信用卡付费墙**：亲友跳转至高仿视频流媒体落地页后，页面并不会直接播放葬礼画面，而是弹出注册/付费墙界面，明确要求访客在继续观看前必须输入信用卡信息并完成信用卡付款（require a credit card payment before one can continue）。
  2. **冒充殡仪馆催款通道**：在直接冒充殡仪馆员工的变体中，骗子利用家属生怕葬礼被取消的极度焦虑心理，强硬催促立即通过电汇（wire transfer）、加密货币（cryptocurrency）、礼品卡（gift card）等不可逆通道付款，或采用虚假支票套现手法要求家属先存支票再汇回差额。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（山寨直播间付费墙与殡仪馆催款要求）】**
> * 跳转后的山寨直播网站页面提示访客：在继续观看视频直播之前，必须提交信用卡信息并完成信用卡付款（`"require a credit card payment before one can continue"`）。
> * 冒充殡仪馆员工的诈骗分子坚持要求丧属立即通过电汇、加密货币或礼品卡支付额外费用，或要求兑付支票并返还资金。

#### 阶段 4：信用卡盗刷、资金不可逆流失与黑产基础设施复用

* **行为序列与强迫交互**：
  1. 悲痛中失去防备的亲友输入信用卡号等敏感卡片信息或汇出“加急丧葬费”后，诈骗分子即刻窃取信用卡数据实施盗刷或转移不可逆款项，而受害人既无法看到葬礼直播，还蒙受财产损失与错过追思仪式的双重伤害。
  2. 溯源调查揭示，幕后团伙以高度工业化方式复用同一批服务器基础设施：IP `148.251.54.196`（德国 Hetzner）托管近 6,000 个域名，大量关联站点的联系页面甚至直接留存 `"lorem ipsum"` 占位文本；同一黑产团伙（`apkdownloadweb` / `webhostbd[.]net`）同时运营体育赛事、葬礼、婚礼与警局活动等多主题钓鱼直播站群，并通过盗号木马（infostealer）感染日志被 Constella Intelligence 反向关联至孟加拉国运营者身份。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Scam Funeral Streaming Groups Thrive on Facebook - Krebs on Security](https://krebsonsecurity.com/2024/09/scam-funeral-streaming-groups-thrive-on-facebook)
  * [Scammers impersonate funeral home staff to prey on mourning families - FTC](https://www.ftc.gov/business-guidance/blog/2023/06/scammers-impersonate-funeral-home-staff-prey-mourning-families-can-it-get-any-lower)

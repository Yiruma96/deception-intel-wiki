# [事件] WhatsApp_GhostPairing八位配对码钓鱼与语音信箱默认PIN接管盗号

* **攻击类型**：密码框诱导 · 即时通讯设备关联配对码钓鱼（`GhostPairing` 滥用 WhatsApp Web 手机号绑定流程）结合呼转/语音信箱验证码拦截与多语言投票/照片诱饵社工接管
* **活跃时间与地区**：2024–2026 年（2025 年 10 月卡巴斯基披露全球多语种投票钓鱼；2025 年 12 月 Gen Digital / Avast 披露发源于捷克并向全球扩散的 `GhostPairing` 攻击；2026 年 Moonlock 与 Norton 披露呼转/语音信箱与二维码劫持变体） · 捷克、欧洲及全球 WhatsApp 与 Telegram 用户（多语种模板覆盖英语、西班牙语、德语、土耳其语、丹麦语、保加利亚语等） · 披露量化指标：Palo Alto Networks 于 2026 年发现逾 35,000 个含 Telegram 应用内深链的恶意二维码；FBI 2025 年记录 971 起 SIM 卡劫持（SIM-swap）投诉、损失 1,740 万美元
* **涉事软件与样本**：受攻击平台：WhatsApp（Web 端「通过手机号关联设备 / Link device via phone number」及二维码绑定功能）、Telegram；`GhostPairing` 伪装照片/Facebook 查看器钓鱼域名集群：`photobox[.]life`、`postsphoto[.]life`、`yourphoto[.]life`、`photopost[.]live`、`yourphoto[.]world`、`top-foto[.]life`、`fotoface[.]top`（路径常含 `/login/post.com`、`/login/facepost.com`）；冒充少儿体操投票（“Voting” phishing）的跨语种钓鱼套件；呼转/语音信箱旁路与运营商 USSD 呼叫转移机制；无本地下载样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：熟人失陷账号信任背书与诱饵投递（接触与引流）

* **行为序列与强迫交互**：
  1. **案例变体 A（`GhostPairing` 熟人照片诱饵，Gen Digital / Avast 2025-12 披露）**：攻击者利用已失陷的熟人 WhatsApp 账号，向受害者及家庭群、学校群、运动队群和工作群发送极其简短、口语化的私信，营造“无陌生号码、无长篇大论、无语法破绽”的日常沟通假象。
  2. 信息内附带的恶意域名（如 `photobox[.]life`、`postsphoto[.]life`、`yourphoto[.]life`、`photopost[.]live`、`yourphoto[.]world`、`top-foto[.]life`、`fotoface[.]top`）故意在 URL 路径中拼接 `/login/post.com` 或 `/login/facepost.com`，使链接在 WhatsApp 聊天框内渲染出逼真的 Facebook 样式预览卡片。
  3. **案例变体 B（跨语种少儿才艺投票诱饵，Kaspersky 2025-10 披露）**：攻击者假冒受害者已失陷的亲友或熟人，在 WhatsApp 私聊、群聊、社交网络或邮件中发送个性化拉票请求，称其外甥女/亲友孩子正参加少儿比赛（如少年体操比赛），急需点击链接投票。
  4. **案例变体 C（Telegram 恶意二维码与熟人借钱/代收验证码诱饵，Moonlock 2026 披露）**：攻击者通过隐藏消息机制（Hidden-messages mechanism）伪装 Telegram 应用内深链或恶意二维码，或在接管账号后冒充机主向联系人发送紧急借款、包裹追踪或代收登录验证码的话术。
* **真实诱骗原话 / 界面文案**：

> **【`GhostPairing` 熟人发现照片诱饵私信（Gen Digital / Avast）】**
> * `"Hey, I just found your photo!"`（嘿，我刚发现你的照片！）
>
> **【WhatsApp 少儿比赛拉票诱饵私信（Kaspersky）】**
> * `"Hi! My niece is in a contest! Can you vote for her? It means the world to her"`（嗨！我外甥女正在参加比赛！你能给她投一票吗？这对她来说太重要了）
>
> **【Telegram 失陷账号冒充机主发送的欺诈/诱骗私信（Moonlock）】**
> * `"Can you lend me $200? I’ll pay you back by the end of the week!"`（能借我 200 美元吗？周末前还你！）
> * `"My phone isn’t working well, so I sent my login codes to yours. Can you send me the code?"`（我手机不太好使，把登录验证码发你手机上了，能把码发我吗？）
> * `"Your package is on its way! Click the link to track it."`（你的包裹正在派送！点击链接追踪物流。）

#### 阶段 2：高仿第三方页面拦截与手机号/配对码中继请求

* **行为序列与强迫交互**：
  1. **假 Facebook 照片查看器（`GhostPairing`）**：受害者点击链接后打开一个界面极简、沿用 Facebook 徽标与蓝白配色布局的高仿网页，页面提示用户必须先“验证”才能查看照片。由于大多受害者在手机端同时使用浏览器与 WhatsApp，无法用同一部手机扫描屏幕上的二维码，因此钓鱼页主推“输入手机号”的流程，在后台实时将受害者手机号代理转发至官方 WhatsApp Web「通过手机号关联设备（Link device via phone number）」接口。
  2. **假投票认证页（Voting Scam）**：受害者在假投票站看到真实参赛选手照片、`Vote` 按钮与实时票数统计后，点击 `Vote` 按钮即被跳转至所谓“WhatsApp 快速认证”页面，要求输入绑定的手机号码，页面同时伪装出关心用户隐私与时间的说辞。
  3. **后台实时回显一次性 8 位配对码**：官方 WhatsApp 接口为本次关联请求生成 8 位一次性配对码（8-character single-use code）后，钓鱼网页立即将其展示给受害者，并贴心附带「一键复制至剪贴板」按钮，引导受害者切回 WhatsApp 客户端输入该码。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Facebook 照片页引导文案（Gen Digital / Avast）】**
> * `"verify"`（验证）
> * `"enter this in WhatsApp to confirm the login and see the photo."`（在 WhatsApp 中输入此代码以确认登录并查看照片。）
>
> **【高仿投票站按钮与假意关怀话术（Kaspersky）】**
> * `"Vote"`（投票）
> * `"your valuable time"`（您的宝贵时间）
> * `"fast and easy authorization"`（快速便捷的授权）
> * `"Connected devices"`（已连接设备 —— 原文注：钓鱼页错误使用了该名称，WhatsApp 实际菜单为 `Linked devices` / 已关联设备）

#### 阶段 3：端内原生通知强迫交互、绕过 2FA PIN 或呼转/语音信箱拦截

* **行为序列与强迫交互**：
  1. **WhatsApp 原生配对提示绕过 6 位二步验证（主线）**：在钓鱼页请求配对的同时，受害者手机端的 WhatsApp 收到官方推送通知，提示有新设备尝试关联并要求输入配对码。尽管 WhatsApp 界面展示了关联新设备的提示警告，但受害者误以为“输入代码只是为了投票/看照片的普通安全验证”，粘贴并确认该 8 位配对码。
  2. **6 位二步验证 PIN 失效机理**：即便受害者已在 WhatsApp 开启两步验证（6 位 PIN 码），该攻击依然生效——因为 WhatsApp 将用户主动输入的 8 位一次性设备配对码直接视为已通过“第二认证因素”，因此在本次设备关联流程中不会再向受害者或攻击者索要 6 位 PIN 码，攻击者的无头浏览器即刻成为永久授权的“幽灵从属设备”。
  3. **占线/呼转与语音信箱旁路截获验证码（旁路机制，Moonlock / Norton 2026）**：在针对 Telegram 或 WhatsApp 验证码的另一条旁路手法中，攻击者通过恶意软件或社工手段诱骗开启呼叫转移（包括无条件呼转 `*#21#` 及遇忙/不可达条件呼转 `*#67#`、`*#62#`），或在认证呼叫发出时持续占线受害者手机，使平台发出的自动语音验证码电话被强制转接至运营商语音信箱，随后攻击者从远程提取语音留言中的登录验证码（而在 Telegram 场景中，还存在利用伪造登录页展示恶意二维码诱骗用户扫码授权会话的手法）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方新增话术（本阶段交互主要由 WhatsApp 原生设备关联弹窗及运营商通信转发机制完成）。

#### 阶段 4：幽灵设备静默潜伏、数据窃取与关系链裂变传播

* **行为序列与强迫交互**：
  1. 绑定完成后，受害者手机端 WhatsApp 仍保持完全正常工作状态、不会强制登出或修改密码，受害者极难察觉后台已多出一台持续在线的浏览器会话（在 Gen Digital 的观测中，即使常规操作也未必能自动清除该已关联会话，必须手动进入 `Settings → Linked Devices` 逐一注销未知设备）。
  2. 攻击者以等同于本人登录 WhatsApp Web 的权限，在后台静默同步历史聊天记录、实时接收新消息，并下载照片、视频、语音消息以及聊天中分享的家庭住址、邮箱、验证码与敏感链接。
  3. 攻击者利用掌握的真实对话习惯、照片与语音素材实施更精准的深度伪造（Deepfake）诈骗、冒充勒索或向联系人直接借钱；同时冒充受害者向其全部通讯录好友及家庭、工作、校园群聊批量转发相同的 `GhostPairing` 或拉票钓鱼链接，依靠熟人信任关系实现雪球式裂变传播。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Norton Security: USSD Codes to Check Call Forwarding & Voicemail Hijacking (2025/2026)](https://us.norton.com/blog/hacking/what-to-dial-to-see-if-your-phone-is-hacked)
  * [Kaspersky Official Blog: How to Protect Yourself from WhatsApp "Voting" Pairing-Code Phishing Scams (2025-10-02)](https://www.kaspersky.com/blog/whatsapp-phishing-vote/54515)
  * [Gen Digital Threat Research: GhostPairing Attacks — From Phone Number to Full Access in WhatsApp (2025-12-15)](https://www.gendigital.com/blog/insights/research/ghostpairing-whatsapp-attack)
  * [Avast Blog: The WhatsApp Pairing Scam That Doesn't Need Your Password (2025-12-15)](https://blog.avast.com/blog/onlinescams/whatsapppairingscam)
  * [Moonlock Lab: How Attackers Hijack Telegram & WhatsApp via Carrier Voicemail Default PINs (2026)](https://moonlock.com/telegram-hacked)

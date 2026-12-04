# [事件] WhatsApp GhostPairing 八位关联设备配对码钓鱼与语音信箱默认 PIN 码盗号

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 欧洲、拉美、东南亚与全球 WhatsApp 及 Telegram 个人与商务用户
* **涉事软件与样本**：`GhostPairing` 反向代理配对码钓鱼套件（`photobox.life`、`postsphoto.life`、`yourphoto.life`、`fotoface.top`）、多语种少儿才艺拉票配对码模板及运营商远程语音信箱默认 PIN（`0000` / `1234`）旁路接管

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 盗用熟人失陷账号向通讯录好友群发简短私信，链接尾部刻意拼接 `/login/post.com` 渲染出逼真的 Facebook 照片预览卡片，或以“外甥女参加少儿比赛急需投票”博取同情点击。 | **【熟人私密照片好奇诱饵与亲友拉票话术】**<br>照片诱饵：「Hey, I just found your photo!」<br>投票诱饵：「Hi! My niece is in a contest! Can you vote for her? It means the world to her」 |
| **2. 诱导进入/下载** | 由于受害者在单部手机浏览器内无法扫描本机屏幕上的二维码，钓鱼页要求输入手机号后，在后台实时向官方 WhatsApp Web「通过手机号关联设备」接口发起请求，将生成的 **8 位一次性字母数字配对码**回显在钓鱼网页上并提供「一键复制」按钮。 | **【将高危设备绑定码伪装为看图/投票登录确认码】**<br>「enter this in WhatsApp to confirm the login and see the photo.」<br>「fast and easy authorization」 |
| **3. 端内强迫交互** | **配对码支线**：受害者手机同时弹出 WhatsApp 原生系统通知「输入代码以关联新设备」，受害者点开粘贴 8 位码后，WhatsApp 将其视作已通过二步验证（**直接绕过 6 位二步验证 PIN**），攻击者无头浏览器即刻成为持久从属设备。<br>**语音信箱旁路支线**：攻击者在凌晨睡眠时段或用并发呼叫打爆受害者手机制造占线，触发 WhatsApp / Telegram 自动语音验证码电话转入运营商语音信箱，随即拨打远程提取号用默认出厂 PIN（`0000`/`1234`）听取录音盗取 6 位验证码。 | — |
| **4. 盗刷/收割** | 幽灵从属设备在后台静默同步全部私密聊天记录、财务单据与图片，并冒充机主向全量联系人发起借款诈骗或横向投递 `GhostPairing` 钓鱼链。 | — |

### 汇聚信源与样本
* [Norton Security: USSD Codes to Check Call Forwarding & Voicemail Hijacking (2025/2026)](https://us.norton.com/blog/hacking/what-to-dial-to-see-if-your-phone-is-hacked)
* [Kaspersky Official Blog: How to Protect Yourself from WhatsApp "Voting" Pairing-Code Phishing Scams (2025-10-02)](https://www.kaspersky.com/blog/whatsapp-phishing-vote/54515/)
* [Gen Digital Threat Research: GhostPairing Attacks — From Phone Number to Full Access in WhatsApp (2025-12-15)](https://www.gendigital.com/blog/insights/research/ghostpairing-whatsapp-attack)
* [Avast Blog: The WhatsApp Pairing Scam That Doesn't Need Your Password (2025-12-15)](https://blog.avast.com/blog/onlinescams/whatsapppairingscam)
* [Moonlock Lab: How Attackers Hijack Telegram & WhatsApp via Carrier Voicemail Default PINs (2026)](https://moonlock.com/telegram-hacked)

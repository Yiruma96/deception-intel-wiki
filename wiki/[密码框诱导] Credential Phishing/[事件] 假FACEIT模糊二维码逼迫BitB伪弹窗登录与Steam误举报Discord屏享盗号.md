# [事件] 假 FACEIT 模糊二维码逼迫 BitB 伪弹窗登录与 Steam「误举报」Discord 屏享盗号

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球 PC 游戏玩家与企业 SSO 用户
* **涉事软件与样本**：假冒 `FACEIT` 验证与战队抽奖页（`faceit-clubs-verify.com`、`caserevs.com`）、木马化安装包 `FaceitInstaller_x64.exe`（`1a01ad25712d306f27f526332fdccf959f2de53207b54e4e80f60faa804d6cb6`，释放 `Starland RAT` `162e436f18fe6099c57855c8d63fd747493624e87702dc749b242eb9a6b758ca` 与 `CastleStealer` `896185a89bd7eb0520b03fdcfb8db0be98b43cf15f14041d73b23d3988c1bcab`）及自适应企业 SSO BitB 套件（`Sneaky2FA` / `Bluekit`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | **支线 A（赛事验证与抽奖引流）**：在 Discord 开黑频道或 Steam 私信邀请加入战队俱乐部，要求完成反作弊实名验证。<br>**支线 B（好友号“误举报”恐吓引流）**：盗用好友号发来伪造客服封号工单截图，声称不慎把受害者当成骗子误举报，催促立即加指定“Valve 管理员”的 Discord 账号自证清白。 | **【误举报封号恐吓引流话术】**<br>「I'm so sorry but I accidentally reported your account to the steam admin for scamming me and duping items... if my report on your account gets process you will get ban too」<br>「can you add him on discord?」 |
| **2. 诱导进入/下载** | 假 `FACEIT` 页面保留全部官方外链，但故意将页面上的 **Steam 手机扫码登录二维码做高斯模糊处理**，导致玩家反复扫码失败后被迫放弃扫码、转而点击旁边的账号密码登录按钮（或诱导下载 `FaceitInstaller_x64.exe` 反作弊更新）。 | **【诱导回退账密登录与假管理员安抚】**<br>按钮：「Sign in through Steam」<br>假管理员话术：「I will remove the banned report issue in your account. All you need to do is to prove that your account is in good condition」 |
| **3. 端内强迫交互** | 点击登录不唤起真实系统窗口，而是在当前网页 DOM 内绘制像素级逼真的**伪原生浏览器独立小窗（BitB）**（顶部带 SSL 锁标与真实 `steamcommunity.com` 地址栏文字，但无法拖出父浏览器视口），企业版 BitB 还用空 `<b>` 标签打碎品牌词（`Ado<b></b>be`）绕过文本扫描；「误举报」支线则要求受害者开启 **Discord 屏幕共享**查看 Steam 消费历史页（偷看右上角不公开的真实登录名）并诱骗退出账号实时截获找回验证码。 | — |
| **4. 盗刷/收割** | 后台实时重放凭据与 Steam Guard 令牌，生成恶意 Web API Key 洗劫高价 CS2 游戏饰品，并将被盗账号立即变为下一轮群发“误举报”话术的肉鸡。 | — |

### 汇聚信源与样本
* [Silent Push: Browser-in-the-Browser Attacks Target Counter-Strike 2 Players (2025-03-24)](https://www.silentpush.com/blog/browser-in-the-browser-attacks/)
* [Push Security: Analyzing the latest Sneaky2FA BITB phishing page (2025-11-18)](https://pushsecurity.com/blog/analyzing-the-latest-sneaky2fa-phishing-page)
* [Bitdefender: Discord 'Accidentally Reported Your Steam Account' Scam Analysis (2026-02)](https://www.bitdefender.com/en-us/blog/hotforsecurity/discord-scam-accidentally-reported)
* [Malwarebytes: Fake FACEIT verification pages with blurred QR codes steal Steam accounts (2026-06-12)](https://www.malwarebytes.com/blog/threat-intel/2026/06/fake-verification-pages-are-stealing-steam-accounts-from-players)
* [Netcraft: Bluekit Phishing-as-a-Service BitM DOM Streaming Threat (2026-06)](https://www.netcraft.com/blog/bluekit-phishing-as-a-service-threat)
* [Cisco Talos: UAT-11795 Deploys Starland RAT & CastleStealer via Fake FaceitInstaller (2026-07)](https://blog.talosintelligence.com/uat-11795-deploys-novel-starland-rat-and-bespoke-wldr-c2-implant-in-financially-motivated-campaign/)

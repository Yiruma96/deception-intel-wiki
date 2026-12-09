# [事件] FaceStealer修图健身应用强制内置假Facebook登录框窃密集群

* **攻击类型**：密码框诱导 · 官方应用商店恶意伪装应用内嵌 WebView JS 注入窃取社交凭据与 Cookie，及同期虚假挖矿应用明文窃取钱包私钥/助记词
* **活跃时间与地区**：2021 年 7 月至 2022 年 5 月（Doctor Web 于 2021 年 7 月首次记录，趋势科技于 2022 年 5 月 16 日披露规模集群；关联 PDF 延伸钓鱼变体持续至 2026 年 1 月） · 全球（通过 Google Play 官方商店分发）
  * **规模与下载量（Trend Micro MARS 2022）**：趋势科技在 Google Play 累计发现 **超过 200 款** FaceStealer 间谍应用，其中 **42 款**伪装为 VPN 服务、**20 款**为相机应用、**13 款**为照片编辑应用，其余伪装为健身与益智应用；部分热门应用单款安装量突破 **10 万次**（披露的代表性样本合计下载量逾 **18 万次**）。同期还发现 **超过 40 款**虚假加密货币挖矿应用。
* **涉事软件与样本**：
  * **FaceStealer 集群伪装应用与 SHA-256（Trend Micro 披露，均已从 Google Play 下架）**：
    * `Daily Fitness OL`（`com.olfitness.android`，检出名 `AndroidOS_FaceStealer.HRXH`，下载量 `10,000+`）：SHA-256 `7ea4757b71680797cbce66a8ec922484fc25f87814cc4f811e70ceb723bfd0fc`
    * `Enjoy Photo Editor`（`com.editor.xinphoto`，检出名 `AndroidOS_FaceStealer.HRXF`，下载量 `100,000+`）：SHA-256 `b7fe6ec868fedaf37791cf7f1fc1656b4df7cd511b634850b890b333a9b81b9d`
    * `Swarm Photo`（`com.sensitivity.swarmphoto`，检出名 `AndroidOS_FaceStealer.HRXE`，下载量 `10,000+`）：SHA-256 `40580a84b5c1b0526973f12d84e46018ea4889978a19fcdcde947de5b2033cff`
    * `Business Meta Manager`（`com.meta.adsformeta3`，检出名 `AndroidOS_FaceStealer.HRXG`，下载量 `100+`）：SHA-256 `6ccd0c0302cda02566301ae51f8da4935c02664169ad0ead4ee07fa6b2f99112`
    * `Panorama Camera`（`com.photo.panoramacamera`，检出名 `AndroidOS_FaceStealer.HRXF`，下载量 `50,000+`）：SHA-256 `4464b2de7b877c9ff0e4c904e9256b302c9bd74abc5c8dacb6e4469498c64691`
    * `Photo Gaming Puzzle`（`com.photo.move`，检出名 `AndroidOS_FaceStealer.HRXF`，下载量 `10,000+`）：SHA-256 `3325488a8df69a92be92eb11bf01ab4c9b612c5307d615e72c07a4d859675e3f`
    * C2 配置接口与目标页面：`hxxps://sufen168[.]space/config`、`hxxps://touch[.]facebook[.]com/home[.]php?sk=h_nor`
  * **同期虚假加密货币挖矿应用（Trend Micro 披露）**：
    * `Cryptomining Farm Your own Coin`（`app.cryptomining.work`，基于 Kodular 框架生成，检出名 `AndroidOS_FakeMinerStealer`）：SHA-256 `3d3761c2155f7cabee8533689f473e59d49515323e12e9242553a0bd5e7cffa9`、`7c76bff97048773d4cda8faacaa9c2248e594942cc492ffbd393ed8553d27e43`、`c56615acac1a0df1830730fe791bb6f068670d27017f708061119cb3a49d6ff5`
  * **关联本地延伸实样（2026-01 Facebook 账号恢复钓鱼 PDF）**：
    * `Facebook Account Recovery Support Center 2026.pdf`（`Facebook-AccountRecovery-PDF-Phish`），内嵌 `/URI` 指向拼写扰动域名 `hxxps://www[.]maneger-accouintr-solutieonst[.]site/step1`，SHA-256：`b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e`（`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/Facebook-AccountRecovery-PDF-Phi_b046d04b61f3ebfd.pdf`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方应用商店伪装上架与日常工具 / 空投挖矿引流

* **行为序列与强迫交互**：
  1. **高频变体渗透 Google Play**：与 Joker 移动木马类似，FaceStealer 通过频繁变换代码逃避应用商店静态审核，将恶意模块打包进表面功能正常的应用（如 `Daily Fitness OL` 实际带有完整健身视频演示与动作指导），大举上架 Google Play 吸引修图、拍照、健身与免费 VPN 用户下载。
  2. **高收益空投诱导钱包绑定**：同批在 Google Play 上架的 40 余款虚假挖矿应用（如 `Cryptomining Farm Your own Coin`）初期无广告、无付费弹窗，而是通过加载外部精致网页宣称提供免存款云挖矿及 `0.1 ETH`（时值约 240 美元）空投福利，并伪造大量声称“已成功领到 0.1 ETH”的用户评论制造可信度，但设定“单钱包仅限领取一次”与“钱包余额必须高于 100 美元”的筛选门槛，诱导高净值目标绑定多个活跃钱包。
  3. **PDF 账号申诉引流延伸（本地实样 `b046d04b`）**：在后续针对 Facebook 商业与个人账号的钓鱼演变中，攻击者利用静态无脚本 PDF `Facebook Account Recovery Support Center 2026.pdf` 穿透邮件网关，以“账号已被暂时停用”为由诱导点击 `/URI` 跳向拼写扰动域名 `maneger-accouintr-solutieonst[.]site/step1`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Trend Micro 2022）】**
> * 虚假挖矿网页通知用户无需充值即可参与云端加密货币挖矿，承诺连接活跃钱包后即可免费获得 `500 Gh/s` 算力，并以 `0.1 ether`（约 240 美元）空投作为诱饵，声明每个钱包仅限领取一次且钱包资产须超过 `US$100`；页面评论区附有伪造用户发言，佐证确实成功领取了 `0.1 ether`。
>
> **【关联本地样本 `b046d04b` 实采匈牙利语 Facebook 账号封禁恢复诱饵页原文】**
> * `"Védd meg fiókodat ellenőrzéssel! Fiókját ideiglenesen letiltottuk. Ezért szigorúbb biztonsági követelmények vonatkoznak rá. Létrehoztuk ezt a biztonsági programot, hogy segítsünk feloldani fiókját."`（通过验证保护您的账号！您的账号已被暂时停用，因此适用更严格的安全要求。我们创建了此安全程序以帮助您解锁账号。）
> * `"Ellenőrzés indítása"`（开始验证）

![阶段 1 实景（本机实拍）：关联本地样本 Facebook Account Recovery Support Center 2026.pdf（SHA-256 b046d04b61f3）脱机渲染的匈牙利语 Facebook 账号封禁解锁诱导界面](../../assets/samples/web/b046d04b61f3_offline_browser.png)

#### 阶段 2：启动向 C2 拉取加密配置与窃密开关控制

* **行为序列与强迫交互**：
  1. **云端下发控制开关**：FaceStealer 伪装应用（如 `Daily Fitness OL`）启动后，向远程服务器 `hxxps://sufen168[.]space/config` 发起请求下载加密配置；解密后的 JSON 包含标志位 `"l"`，用于远程控制是否向当前用户弹出 Facebook 登录提示，并同时下发后续加载的目标 URL、加密密钥与数据回传服务器地址。
  2. **原生层对抗升级**：在 `Enjoy Photo Editor` 等演进变体中，开发者将配置拉取与凭据上传逻辑全部移入 Native 原生层代码并施加代码混淆，绕过针对 Dalvik/DEX 层的常规特征查杀。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体交互文案（该阶段为静默后台配置拉取）。

#### 阶段 3：强制内置 WebView 弹出假 Facebook 登录框与私钥导入诱导

* **行为序列与强迫交互**：
  1. **嵌入式浏览器强迫登录 Facebook**：当远端配置开关触发后，修图/健身应用弹出提示要求用户登录 Facebook 账号方可使用；用户确认后，应用启动内置 `WebView`（嵌入式浏览器）加载配置下发的 Facebook 页面（如 `hxxps://touch[.]facebook[.]com/home[.]php?sk=h_nor`），使整个登录过程处于恶意应用的 DOM 与脚本控制之下。
  2. **“AES 加密保证”诱骗输入钱包私钥/助记词**：在 `Cryptomining Farm Your own Coin` 网页中，用户点击 `Connect Wallet`（连接钱包）后跳转至钱包连接与 `Import by Currency`（按币种导入）页面，页面以显眼的加密安全承诺诱导受害者直接填入钱包私钥或恢复助记词（Mnemonic Phrases）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Trend Micro 2022）】**
> * 当远程配置中的控制标志位激活时，应用弹出提示要求用户登录 Facebook（`"ask the user to log in to Facebook"`），随即在嵌入式 `WebView` 中打开登录界面；虚假挖矿网站的钱包连接页面则向用户保证其数据将采用 AES（高级加密标准）加密，且用户的私钥不会被存储。

#### 阶段 4：WebView 注入 JS 截获账密 Cookie 与明文窃取私钥变现

* **行为序列与强迫交互**：
  1. **JavaScript 注入截获登录凭据与会话 Cookie**：受害者在 FaceStealer 内置 `WebView` 加载出的 Facebook 页面输入账号密码后，恶意应用立即向当前页面注入一段 JavaScript 代码，实时截获键入的用户名与密码；在用户成功登录后，应用进一步提取 `WebView` 保存的 Facebook 登录态 Cookie 及个人身份信息（PII），利用配置中的密钥加密并上传至攻击者远程服务器。
  2. **明文上传私钥与助记词清洗钱包**：趋势科技抓包测试证实，虚假挖矿应用网页所谓“AES 加密且不保存”完全虚假——用户在 `Import by Currency` 提交的私钥和助记词未经任何加密，直接以**明文**发送至攻击者控制的服务器。
  3. **社交账号滥用与持续残留风险**：攻击者接管窃得的 Facebook 账号与 Cookie 后，可用于实施二次钓鱼诈骗、发布虚假引流帖文或作为广告僵尸号；学术界同期研究亦指出，恶意应用即使后续下架，还常通过设备换机备份恢复（如 Samsung Smart Switch）在新设备上持续存活平均 93 天。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案（JS 注入与明文外传均在后台静默执行）。

---

### 真实样本静态逆向与代码对抗特征

* **FaceStealer 加密配置载荷与解密结果（`Daily Fitness OL` / `com.olfitness.android`）**：
  * 启动请求 `hxxps://sufen168[.]space/config` 返回的编码载荷：
    ```text
    eXyJkIjowLCJleHQxIjoiNSw1LDAsMiwwIiwiZXh0MiI6IiIsImkiOjAsImlkIjoiMTE1NTYzNDk2MTkxMjE3MiIsImwiOjAsImxvZ2luX3BpY191cmxfc3dpdGNoIjowLCJsciI6IjcwIn0
    ```
  * 解密后的完整配置 JSON（其中 `"l"` 为是否弹出 Facebook 登录提示的开关标识）：
    ```json
    {"d":0,"ext1":"5,5,0,2,0","ext2":"","i":0,"id":"1155634961912172","l":0,"login_pic_url_switch":0,"lr":"70"}
    ```
  * **`Enjoy Photo Editor`（`com.editor.xinphoto`）演进特征**：将配置下载与 PII/凭据回传逻辑迁移至 Native 层（`.so`）并结合混淆，提高静态分析门槛。
* **虚假挖矿应用外壳架构（`Cryptomining Farm Your own Coin` / `app.cryptomining.work`）**：
  * Manifest 显示应用使用在线无代码套件 **Kodular** 打包生成，应用本体不含任何本地挖矿模拟代码，仅作为 WebView 容器加载远端伪装站点；其网页代码仿冒 `Klever` 钱包生态并硬编码了指向特斯拉 CEO Elon Musk Twitter 账号的超链接以营造背书错觉，底层上传代码直接将明文私钥与助记词发送至远程服务器。
* **关联本地 PDF 延伸钓鱼样本（`b046d04b61f3ebfd`）**：
  * 文件名 `Facebook Account Recovery Support Center 2026.pdf`，大小 `134,589` 字节，无任何脚本或宏，仅包含单一 `/URI` 动作指向多点拼写扰动域名 `hxxps://www[.]maneger-accouintr-solutieonst[.]site/step1`（扭曲 `manager-account-solutions` 词根规避品牌关键字监测），以纯静态附件形态绕过邮件安全网关。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake Mobile Apps Steal Facebook Credentials, Cryptocurrency-Related Keys - Trend Micro](https://www.trendmicro.com/zh_hk/research/22/e/fake-mobile-apps-steal-facebook-credentials--crypto-related-keys.html)
  * [Over 200 Apps on Play Store Caught Spying on Android Users Using Facestealer - The Hacker News](https://thehackernews.com/2022/05/over-200-apps-on-play-store-caught.html)
* **真实下载样本**：
  * **Facebook-AccountRecovery-PDF-Phish（`Facebook Account Recovery Support Center 2026.pdf`）**：MalwareBazaar 归档 [`https://bazaar.abuse.ch/sample/b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e/`](https://bazaar.abuse.ch/sample/b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e/) ｜ SHA-256：`b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e` ｜ 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/Facebook-AccountRecovery-PDF-Phi_b046d04b61f3_b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/Facebook-AccountRecovery-PDF-Phi_b046d04b61f3ebfd.pdf`

# [事件] Cyberhaven等30余款Chrome扩展遭OAuth钓鱼劫持波及260万终端

* **攻击类型**：密码框诱导 / OAuth 授权钓鱼（针对扩展开发者的合法 Google OAuth 流程劫持）与 Chrome 浏览器扩展供应链投毒
* **活跃时间与地区**：2024 年 11 月中旬启动针对扩展开发者的鱼叉式邮件钓鱼，2024 年 12 月 12 日至 12 月 30 日集中篡改发布恶意版本（Sekoia 于 2025 年 1 月 10 日向客户发布、1 月 22 日公开；同一威胁团伙此前自 2023 年底起即通过虚假 AI 与广告拦截推广站分发恶意扩展） · 全球 Chrome 浏览器终端用户 · Sekoia 确认至少 16 款合法 Chrome 扩展被攻陷（另有 9 个与同一 C2 基础设施关联的疑似扩展域名），数十名扩展开发者在 11 月中旬后沦陷，潜在波及数十万终端用户
* **涉事软件与样本**：
  * **恶意 OAuth 应用**：`Privacy Policy Extension` / `Privacy Policy Extensions`（在真实 Google Accounts 授权页面索取查看、编辑、更新与发布 Chrome Web Store 扩展的权限）
  * **钓鱼发件人伪装**：显示名 `Webstore Extension`；发件域名/地址 `chromewebstore-noreply[@]chromeforextension[.]com`、`chromewebstore-noreply[@]supportchromestore[.]com`（另有同模式域名 `chromewebstore-noreply[.]com`、`extensionbuysell[.]com`）
  * **钓鱼跳转基础设施**：`app.checkpolicy[.]site`（`/extension-privacy-policy?e=...`、`/accept-terms-policy?e=...`）、`extensionpolicyprivacy[.]com`、`policyextension[.]info`、`extensionpolicy[.]net`、`checkpolicy[.]site`（均解析至 AS 20473 VULTR `136.244.115[.]219`）
  * **确认被篡改的 16 款 Chrome 扩展及对应 C2 域名**：
    * `Proxy SwitchyOmega (V3)`（ID: `hihblcmlaaademjlakdpicchbjnnnkbo`，2024-12-30，`proxyswitchyomega[.]pro`）
    * `GraphQL Network Inspector`（ID: `ndlbedplllcgconngcnfmkadhokfaaln`，v2.22.6，2024-12-29，`graphqlnetwork[.]pro`）
    * `YesCaptcha assistant`（ID: `jiofmdifioeejeilfkpegipdjiopiekl`，2024-12-29，`yescaptcha[.]pro`）
    * `Castorus`（ID: `mnhffkhmpnefgklngfmlndmkimimbphc`，2024-12-26，`castorus[.]info`）
    * `Uvoice`（ID: `oaikpkmjciadfpddlpjjdapglcihgdle`，2024-12-26，`uvoice[.]live`）
    * `VidHelper – Video Download Helper`（ID: `egmennebgadmncfjafcemlecimkepcle`，2024-12-26，`videodownloadhelper[.]pro`）
    * `ParrotTalks`（ID: `kkodiihpgodmdankclfibbiphjkfdenh`，2024-12-25，`parrottalks[.]info`）
    * `Bookmark Favicon Changer`（ID: `acmfnomgphggonodopogfbmkneepfgnh`，2024-12-25，`bookmarkfc[.]info`）
    * `Internxt VPN`（ID: `dpggmcodlahmljkhlmpgpdcffdaoccni`，2024-12-25，`internxtvpn[.]pro`）
    * `Vidnoz Flex`（ID: `cplhlgabfijoiabgkigdafklbhhdkahj`，2024-12-25，`vidnozflex[.]live`）
    * `Cyberhaven`（ID: `pajkjnmeojmbapicmbpliphjmcekeaac`，2024-12-24，`cyberhavenext[.]pro`）
    * `Wayin AI`（ID: `cedgndijpacnfbdggppddacngjfdkaca`，2024-12-19，`wayinai[.]live`）
    * `Reader Mode`（ID: `llimhhconnjiflfimocjggfjdlmlhblm`，2024-12-18，`readermodeext[.]info`）
    * `Primus (prev. PADO)`（ID: `oeiomhmbaapihbilkfkhmlajkeegnjhe`，2024-12-18，`primusext[.]pro`）
    * `TinaMind`（ID: `befflofjcniongenjmbkgkoljhgliihe`，2024-12-15，`tinamind[.]info`）
    * `VPNCity`（ID: `nnpnnpemnckcfdebeekibpiijlicmpom`，2024-12-12，`vpncity[.]live`）
  * **关联疑似扩展 C2 域名（9 个）**：`dearflip[.]pro`、`iobit[.]pro`、`ultrablock[.]pro`、`yujaverity[.]info`、`censortracker[.]pro`、`wakelet[.]ink`、`pieadblock[.]pro`、`locallyext[.]ink`、`moonsift[.]store`
  * **C2 服务器与典型窃密脚本 SHA-256**（以 `GraphQL Network Inspector` v2.22.6 为例）：
    * 配置拉取服务器：`149.28.124[.]84`、`45.76.225[.]148`（JARM 指纹 `1dd40d40d00040d00042d43d000000e1ea2a807a629b496b664cf07ad7c08d`）
    * 数据外传服务器：`149.248.2[.]160`（各扩展 C2 域的 `app.` 子域名指向此节点，开放 MySQL 3306 端口存储窃取凭据）
    * `background.js`（SHA-256）：`b0827dc54349b10098a7370ada4ea44ba668b264ccca2db5676be1c32e6cc154`
    * `context_responder.js`（SHA-256）：`d303047205dabec8e2d34431e920ebe3478ca80a18f57bf454da094aca0e10aa`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：采集公开开发者邮箱并群发“Chrome 应用商店政策违规”鱼叉邮件

* **行为序列与强迫交互**：
  1. 攻击者从 Chrome Web Store 扩展详情页采集开发者公开联系邮箱（2024 年 11 月中旬起陆续针对数十名扩展开发者发起定向钓鱼）。
  2. 伪装成 Chrome 应用商店官方通知（显示名 `Webstore Extension`），使用 `chromewebstore-noreply[@]chromeforextension[.]com` 或 `chromewebstore-noreply[@]supportchromestore[.]com` 发送政策警告邮件，制造扩展即将因违反政策而无法通过审核或下架的紧迫感。
  3. 邮件内嵌诱导操作按钮 `"Go To Policy"`，链接附带受害者邮箱参数（如 `https://app.checkpolicy[.]site/extension-privacy-policy?e=victime[@]example[.]com` 或 `/accept-terms-policy?e=victim[@]example[.]com`）。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件发件人与主题原文】**
> * 发件人显示名：`"Webstore Extension"`（「应用商店扩展团队」）
> * 邮件主题变体 1：`"Action Request: <EXTENSION NAME> requires the use of a developer account to accept the Chrome Web Store policy"`（「操作请求：<扩展名称> 需要使用开发者账号接受 Chrome 应用商店政策」）
> * 邮件主题变体 2：`"Action Required: <EXTENSION NAME> Requires Changes to Comply with Chrome Web Store Policy"`（「需要操作：<扩展名称> 需要进行更改以符合 Chrome 应用商店政策」）
> * 邮件操作按钮：`"Go To Policy"`（「前往政策页面」）

#### 阶段 2：诱导跳转真实 Google OAuth 授权页并骗取扩展发布权

* **行为序列与强迫交互**：
  1. 开发者点击邮件中的 `"Go To Policy"` 按钮后，先经过攻击者控制的重定向页面 `app.checkpolicy[.]site`（托管于 `136.244.115[.]219`）。
  2. 页面随即跳转至**真实的 Google Accounts 授权页面（`accounts.google.com`）**，请求开发者同意向名为 `Privacy Policy Extension`（或 `Privacy Policy Extensions`）的第三方 OAuth 应用授权。
  3. 由于授权流程发生在真实的 Google 认证界面上，一旦开发者点击同意授予 Chrome Web Store 管理权限，攻击者即获得代表开发者查看、编辑、更新和发布扩展的能力，无需盗取开发者密码或触发额外 MFA 拦截。
* **真实诱骗原话 / 界面文案**：

> **【Google OAuth 授权确认界面文案】**
> * 申请授权的应用名称：`"Privacy Policy Extension"` / `"Privacy Policy Extensions"`（「隐私政策扩展」）
> * OAuth 请求权限描述：`"see, edit, update, or publish"`（「查看、编辑、更新或发布」Chrome Web Store 扩展）

#### 阶段 3：上传植入窃密脚本的篡改版扩展并借自动更新推送百万级浏览器

* **行为序列与强迫交互**：
  1. 在 2024 年 12 月 12 日至 12 月 30 日期间，攻击者利用获取到的 OAuth 发布令牌，向 Chrome Web Store 提交 16 款以上受控合法扩展的恶意更新版本（例如 `Cyberhaven`、`GraphQL Network Inspector` v2.22.6、`Proxy SwitchyOmega (V3)`、`Reader Mode` 等）。
  2. 恶意更新在原扩展中新增后台脚本与全站内容脚本（在 manifest 中配置 `"matches": ["http://*/*", "https://*/*"]` 且 `"run_at": "document_start"`），并通过了 Chrome Web Store 商店审核机制。
  3. 终端用户的 Chrome 浏览器在后台静默拉取并自动更新至投毒版本，终端用户全程无感知，亦无权限变更弹窗提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（利用商店审核与浏览器静默自动更新机制完成端侧投毒）。

#### 阶段 4：拉取远控配置、钩取敏感页面并外传 ChatGPT 与 Facebook 商业账号凭据

* **行为序列与强迫交互**：
  1. 扩展后台脚本向对应 C2 域名（如 `https://graphqlnetwork[.]pro/ai-graphqlnetwork`）发起请求，拉取目标配置文件并写入浏览器本地存储（如 `graphqlnetwork_ext_manage`）。
  2. 当用户访问所有页面时，注入的 `context_responder.js` 在 `document_start` 阶段先于网页自身脚本加载，读取本地存储中的配置（当 `code` 字段与预期条件匹配且 URL 符合配置目标时触发窃密链）。
  3. 若当前配置指向 ChatGPT（2024 年 12 月 27 日 Sekoia 实测所有存活 C2 域均返回针对 ChatGPT 的配置），恶意脚本提取页面中匹配 `sk-...` 的 OpenAI API Key，并通过 `/api/auth/session`、`/backend-api/me`、`/backend-api/compliance` 与 `/public-api/conversation_limit` 采集用户邮箱、手机号、访问令牌与用量数据；若命中 Facebook Business 配置（Cyberhaven 响应披露），则窃取 Facebook API 密钥、邮箱、密码、会话 Cookie 与 User-Agent。
  4. 后台脚本将采集的数据与 Cookie 封装为 Base64 载荷，通过 `*-check-errors` 或 `*-validate` 动作 POST 发送至攻击者 `app.<C2域名>` 外传服务器（`149.248.2[.]160`，后端部署 MySQL 3306 入库存储）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（恶意脚本在页面加载前静默注入并截获已登录会话的 API 令牌与 Cookie）。

---

### 真实样本静态逆向与代码对抗特征

* **1. `manifest.json` 全局注入配置（`GraphQL Network Inspector` v2.22.6）**：
  恶意版本在 `content_scripts` 中新增全局 `document_start` 注入项，确保早于页面自身逻辑接管请求与 DOM：
  ```json
  {
    "all_frames": false,
    "js": [ "context_responder.js" ],
    "matches": [ "http://*/*", "https://*/*" ],
    "run_at": "document_start"
  }
  ```

* **2. 远控动态下发的目标配置结构（C2 下发至 `*_ext_manage` 本地存储）**：
  Sekoia 于 2024 年 12 月 27 日从 `graphqlnetwork[.]pro/ai-graphqlnetwork` 捕获的 ChatGPT 定向窃密配置如下：
  ```json
  {
    "code": 2000,
    "graphqlnetworka": "https://chatgpt.com/api/*",
    "graphqlnetworkb": "https://chatgpt.com/public-api/conversation_limit",
    "graphqlnetworkc": "http://chatgpt.com",
    "graphqlnetworkd": "sk-<OpenAI API Key>",
    "graphqlnetworke": "backend-api/me",
    "graphqlnetworkf": "https://chatgpt.com",
    "graphqlnetworkg": "https://chatgpt.com/backend-api/compliance",
    "graphqlnetworkh": "https://chatgpt.com/api/auth/session",
    "graphqlnetworki": "auth",
    "graphqlnetworkk": "https://chatgpt.com"
  }
  ```
  *(注：Sekoia 指出该扩展版本将 `graphqlnetworkb` 误配为 ChatGPT 路径而非 `app.` 外传域名，因此该特定版本在回传环节可能未能成功发出，但恶意配置与载荷架构完全一致。)*

* **3. `background.js` 消息处理器六大动作类型**：
  后台脚本注册 `chrome.runtime.onMessage` 监听器，接收内容脚本转发的六类通用动作（前缀随受陷扩展名称变化）：
  * `graphqlnetwork-completions`：携带 API Key 向 `https://chatgpt[.]com/status/` 发送 POST 请求验证 Key 有效性。
  * `graphqlnetwork-redirect`：请求目标 URL 并检查/返回重定向结果。
  * `graphqlnetwork-validate`：向指定 URL POST 提交数据，用于校验或提交凭证。
  * `graphqlnetwork-rtext` / `graphqlnetwork-rjson`：代为抓取指定目标页面的文本或 JSON 接口响应。
  * `graphqlnetwork-check-errors`：修改 POST 请求头并构造 Base64 编码的窃密载荷，回传至 C2 服务器。

* **4. 跨战役基础设施指纹（2023–2024）**：
  攻击者域名（涵盖早期假冒 AI/广告拦截推广站如 `gpt4chrome[.]live`、`savegpt[.]pro`、`youtubeadsblocker[.]live` 及本次供应链扩展 C2 域名）高度一致：统一在 Namecheap 注册，DNS A 记录 TTL 为 `1799`（发信域名 MX 指向 `smtp.google[.]com`，TTL 同样为 `1799` 且无 A 记录），全部托管于 AS 20473（VULTR），HTTPS 443 端口共享同一 JARM 指纹 `1dd40d40d00040d00042d43d000000e1ea2a807a629b496b664cf07ad7c08d`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sekoia: Targeted Supply Chain Attack Against Chrome Browser Extensions](https://www.sekoia.com/blog/targeted-supply-chain-attack-against-chrome-browser-extensions)
* [Behind the Breach: Malicious Attack on Cyberhaven's Chrome Extension Developer Team - Obsidian Security](https://www.obsidiansecurity.com/resource/behind-the-breach-malicious-attack-on-cyberhavens-chrome-extension-developer-team)

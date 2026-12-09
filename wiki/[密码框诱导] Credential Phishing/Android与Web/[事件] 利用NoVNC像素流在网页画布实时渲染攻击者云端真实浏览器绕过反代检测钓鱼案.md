# [事件] 利用NoVNC像素流在网页画布实时渲染攻击者云端真实浏览器绕过反代检测钓鱼案

* **攻击类型**：中间人对手（Adversary-in-the-Middle, AiTM）凭据与会话劫持 · 基于像素流（Pixel Streaming / Browser-in-the-Middle, BitM / noVNC Phishing / Remote Browser Phishing）及向 DOM 镜像演进的远程真实浏览器中继钓鱼
* **活跃时间与地区**：技术原理由安全研究员 `mrd0x` 于 2022 年首次公开；2023 年出现红队工具 `EvilPuppetJS`；2026 年在野大规模演进（`NakedPages` 与 `DOMDIFFER` 域名统计覆盖 `2023-03` 至 `2026-09`，其中 `DOMDIFFER` 自 `2026-03` 起成为主导变种，并在 2026 年 8–10 月以第 2 名工具包 2 至 4 倍的突破率位居榜首；`PhantomDOM` 于 2026 年 11 月 5 日被披露） · 面向全球使用 Google 与 Microsoft 365 等企业身份认证服务的组织与个人 · 原文未披露具体受害人数与涉案金额，但指出 `DOMDIFFER` 在多月实测中以绝对优势突破邮件、网络及终端防护
* **涉事软件与样本**：
  * **像素流（BitM / noVNC）代表工具包**：`Laurseraph`（又名 `GhostFrame`，针对 Google 账号，通过 Cloudflare Workers 域名上的 `blob:` URL 加载，近期已进一步切换为 DOM 镜像方案）
  * **同源演进及对比 AiTM 工具包**：反向代理类（`Evilginx`、`Evilginx Pro` 及其 `EvilPuppet` 模块、`NakedPages` 示例域名 `loqinsession1ine.top`、`VoidProxy`）；仿制页面/中继类（`Sneaky 2FA`、`Mamba 2FA`、`Tycoon 2FA`、`Doko's Panel` 关联 ShinyHunters、`XXEVITE` 经 Telegram 手工中继、`LIDSID` 托管于 Google Cloud Storage `blob:` URL）；DOM 镜像类（`DOMDIFFER` 使用重命名的开源库 `diffDOM`、`Bluekit` 使用开源会话回放库 `rrweb`、`PhantomDOM`、`3D+` 托管于 Cloudflare Workers 随机子域）；以及授权钓鱼降级路径（`Kali365` 设备码流程）
  * **基础设施与抗分析手段**：云端容器化真实浏览器实例、WebSocket 双向交互通道、住宅代理（Residential Proxies）、Cloudflare Workers / Google Cloud Storage `blob:` URL、机器人校验（Bot checks）、伪装屏蔽（Cloaking）、可信重定向、快闪轮换域名及禁用开发者工具的反分析脚本
  * **哈希与本地实样**：原文未披露 SHA-256/MD5 哈希，无本地下载实样

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多渠道投递与基础设施规避引流（接触与引流）

* **行为序列与强迫交互**：
  1. 攻击者通过电子邮件（例如伪造语音邮件通知 `fake voicemail notification lure` 或仿冒 Paperless Post / evite 电子邀请函）、日历邀请、搜索广告、即时通讯应用、社交媒体或二维码等任意渠道向受害者投递钓鱼链接。
  2. 为绕过安全网关与沙箱扫描，攻击链路普遍滥用合法云托管与文件共享服务（如 Cloudflare Workers 随机子域、Google Cloud Storage `blob:` URL、SaaS 平台或被攻陷网站），并在落地前叠加可信重定向、访客身份甄别（Cloaking）、人机验证（Bot checks）与代码混淆，同时屏蔽浏览器开发者工具。
  3. 同一套前端诱饵页面还具备动态载荷切换能力：例如同一批虚假活动页面会将 Google 用户分流至 `VoidProxy`，而将 Microsoft 用户分流至 `Kali365` 设备码（Device Code）授权钓鱼流程；即使目标账号启用了通行密钥（Passkey），只要账户仍允许降级使用密码与一次性验证码，攻击套件便会主动诱导降级认证。
* **真实诱骗原话 / 界面文案**：

> **【原文转述诱饵场景】**
> * 报告提及部分攻击链路以虚假语音邮件通知作为开场诱饵（`starting from a fake voicemail notification lure`），以及通过伪造 Paperless Post、evite 等品牌活动邀请函引流。

#### 阶段 2：云端容器启动真实浏览器并通过 `<canvas>` 流式渲染（诱导进入与像素流搭建）

* **行为序列与强迫交互**：
  1. 当受害者通过验证并打开钓鱼页面（如 `Laurseraph` / `GhostFrame` 从 Cloudflare Workers 域名加载的 `blob:` URL 页面）时，攻击者后端基础设施会为该名受害者单独拉起一个运行在容器中的真实浏览器实例。
  2. 攻击者控制的云端真实浏览器在后端直接访问真正的厂商登录页（如 Google 或 Microsoft 登录入口），并将流量经由住宅代理转发，使认证服务器看到的是一台普通家庭网络中的真实浏览器及真实前端遥测信号，从而绕过 Google 等平台对反代中间人流量的检测拦截。
  3. 前端钓鱼页面并不包含任何厂商原生登录表单 HTML（令基于表单特征的静态扫描器完全失效），而是通过像素流（Pixel Streaming / noVNC）机制，将攻击者云端真实浏览器渲染出的真实登录画面以视频帧或图像流形式实时绘制到钓鱼网页的 `<canvas>` 画布中。
  4. 与之对照，在演进出的 `NakedPages` 等反向代理方案中（如域名 `loqinsession1ine.top`），页面则直接代理并重写微软原生 Knockout 数据绑定登录页；而在 `DOMDIFFER`、`Bluekit`、`PhantomDOM`、`3D+` 等更新的 DOM 镜像方案中，后端浏览器将实时 DOM 结构抽取并通过开源库（`diffDOM`、`rrweb`）同步到前端重建（剥离厂商安全脚本），以消除像素流带来的画面模糊与操作延迟。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露像素流画布载入前的额外过渡提示文字；在画布呈现层面，受害者看到的即是云端真实浏览器拉取的官方原生登录页面画面。

![阶段 2 实景（报告原图）：Push Security 绘制的四大 AiTM 攻击架构对比图，展示像素流（Pixel streaming）与浏览器中间人（Browser in the middle）通过攻击者云端浏览器实时中继登录流程的完整路径](../../assets/report_screenshots/p2_cred/pushsecurity-com-6ba4b50cb7_a1c33116.png)

#### 阶段 3：透明输入框对齐捕获与 WebSocket 实时键鼠回传（凭据与 MFA 输入）

* **行为序列与强迫交互**：
  1. 针对像素流（`Laurseraph` / `GhostFrame`）方案的开发者工具深度剖析显示，在云端实时传回的登录画面 `<canvas>` 之上，攻击者页面精确叠加了与 Google 官方输入框坐标一一对齐的**透明输入文本框（Invisible input boxes）**，用于直接捕获受害者的键盘输入。
  2. 受害者在画布上看到的界面、错误提示、验证码刷新及厂商改版内容完全与官方同步；其所有鼠标点击与键盘敲击均通过 WebSocket 实时回传至攻击者的云端真实浏览器，并由云端浏览器逐字代填进真实登录页面中。
  3. 在同类同步中继面板（如 `Doko's Panel`）中，受害者输入账号后甚至会被置于“加载等待门（loading gate）”后，直至后台操作员手动核验并将匹配的 MFA 多因素认证提示推送到受害者界面；而在反向代理对照案例（`NakedPages` 托管于 `loqinsession1ine.top`）中，界面则直接呈现高仿微软 `Sign in` 凭据与多选项登录表单。
* **真实诱骗原话 / 界面文案**：

> **【报告对比展示的 NakedPages 仿冒微软登录页（`loqinsession1ine.top`）界面文案】**
> * 标签页标题与网址：`MOD-jhn17i5jr7` · `loqinsession1ine.top/?ib8ipjfka=...`
> * 主登录框：`"Microsoft"` / `"Sign in"`（登录） / `"Email, phone, or Skype"`（电子邮件、电话或 Skype）
> * 辅助链接与按钮：`"No account? Create one!"`（没有账号？创建一个！） / `"Can't access your account?"`（无法访问您的账号？） / `"Next"`（下一步）
> * 其他登录方式面板：`"Sign-in options"`（登录选项） / `"For personal accounts"`（适用于个人账号） / `"Continue with Google"`（使用 Google 继续） / `"Continue with Apple"`（使用 Apple 继续）
> * 页脚条款：`"Terms of use"`（使用条款） / `"Privacy & cookies"`（隐私和 Cookie）

> **【LIDSID 仿冒框架源码内开发者注释原话】**
> * 源码注释文本：`"TAP CODE TO SIGN Div"`

![阶段 3 实景（报告原图）：Push Security 报告中对比展示的 NakedPages 反向代理高仿微软登录界面（域名 loqinsession1ine.top），呈现 Microsoft Sign in 凭据输入框及多账号登录选项](../../assets/report_screenshots/p2_cred/pushsecurity-com-6ba4b50cb7_eac8db72.png)

#### 阶段 4：云端容器直接完成 MFA 登录并接管原生会话（会话窃取与收割）

* **行为序列与强迫交互**：
  1. 当受害者在像素流画布或中继界面输入密码并完成第二因素验证（MFA）后，整个认证流程直接在攻击者云端容器的真实浏览器中完成闭环。
  2. 因为目标服务的合法认证会话自始至终诞生于攻击者的云端设备，攻击者无需将 Cookie 导出到另一台设备重放——即便目标组织部署了设备绑定会话凭据（DBSC）等防护机制，该会话也会直接绑定在攻击者的云端设备上（而 Entra Token Protection 仅绑定原生应用令牌，无法约束浏览器会话）。
  3. 攻击者由此获得已通过 MFA 校验的持久化有效会话，直接接管受害者企业邮箱或云端账号。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [From reverse proxies to DOM mirroring: the evolution of AiTM attacks in 2026 - Push Security](https://pushsecurity.com/blog/aitm-phishing-dom-mirroring)

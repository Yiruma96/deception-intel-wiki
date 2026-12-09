# [事件] macOS与跨端PhantomVNC实时WebRTC会话流式劫持绕过MFA（Iru）

* **攻击类型**：浏览器中间人（Browser-in-the-Middle, BitM）实时流式钓鱼与 MFA 后置会话劫持（商业化钓鱼即服务）
* **活跃时间与地区**：2026-10-20 首次在黑产网络观测到公开售卖贴，2026-11-24 由 Iru 公开披露 · 跨平台（覆盖 macOS、Windows、iOS、Android/Pixel 7），控制台提供英语、俄语与越南语三语界面（原文未披露具体受害人规模或涉案金额）
* **涉事软件与样本**：恶意平台 `PhantomVNC`（对外售卖名称 `"PhantomVNC - Advanced Universal Phishing Platform"`）；售卖者代号 `dom1no` / Telegram `@dom1no0o`；冒充品牌：`Adobe`、`Apple iCloud`、`Google sign-in`；已披露仿冒与面板域名：`authv2o-adobe[.]pro`（面板宿主与 Adobe 认证诱饵）、`authdoc-icloud[.]com`（iCloud 实时捕获诱饵）；底层基础设施与支付渠道：Chromium 远程浏览器、WebRTC（60 FPS）与 noVNC 备选推流引擎、GoLogin 反检测浏览器与云端配置、Cloudflare Origin SSL 反向代理、Docker（非 root 容器 + seccomp）、BTCPay 加密货币支付网关及 Telegram 订阅/外传机器人

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：黑产商业化售卖、多租户开通与仿冒域名绑定

* **行为序列与强迫交互**：
  1. 卖家 `dom1no`（`@dom1no0o`）自 2026 年 10 月 20 日起公开兜售 PhantomVNC，打包提供安装部署、操作手册与终身更新，使无技术背景买家可直接运行 BitM 钓鱼攻击。
  2. 平台内置多租户管理后台与订阅计费体系：管理员经 6 位身份验证器动态码登录，按套餐分配并发会话、内存、存储与带宽配额，并通过 BTCPay 处理加密货币收款、由 Telegram 机器人自动完成订阅开通与续费提醒。
  3. 运营者在链接管理器（Browser links manager）中绑定目标品牌（Adobe、Apple iCloud、Google 登录等）、仿冒域名（如 `authv2o-adobe[.]pro`、`authdoc-icloud[.]com`）与推流引擎，同时为接入域名启用反爬虫扫描拦截、单 IP 速率限制与国家地区访问控制。
* **真实诱骗原话 / 界面文案**：

> **【地下黑产平台售卖宣传原文】**
> * `"PhantomVNC - Advanced Universal Phishing Platform"`（“PhantomVNC —— 高级通用钓鱼平台”）
>
> **【PhantomVNC 运营者控制台登录界面实景文案】**
> * `"Welcome back. Sign in with your authenticator code."`（“欢迎回来。请使用身份验证器验证码登录。”）
> * `"Enter the 6-digit code from your authenticator app."`（“请输入来自身份验证器应用的 6 位验证码。”）
> * `"A clearer view. A better flow. Your links, sessions, and settings. All in one place."`（“更清晰的视图，更流畅的操作。你的链接、会话与设置尽在一处。”）

![阶段 1 实景（报告原图）：PhantomVNC 运营者控制台登录页面，使用 6 位身份验证器动态码门禁保护](../../../assets/report_screenshots/p1_perm/www-iru-com-0d61aed298_f4acc347.png)

#### 阶段 2：诱骗访问仿冒域名与远程官方登录页实时推流

* **行为序列与强迫交互**：
  1. 受害者点击仿冒域名链接（如 Adobe 或 iCloud 认证主题链接）后，页面并不加载传统静态克隆表单，而是读取配置指向真实目标登录页，由攻击者云端服务器启动真实 Chromium 浏览器访问官方登录入口。
  2. 云端浏览器以 60 FPS 通过 WebRTC（低延迟主通道，支持多人并发围观）或 noVNC（备选引擎）将官方登录画面作为视频流推送至受害者屏幕；受害者的敲键与点击经独立通道回传至远端浏览器执行。
  3. 为绕过目标服务的风险认证（RBA），平台详细采集访客设备指纹，并在远端浏览器伪造匹配的 `macOS`、`Windows`、`iOS` 或 `Pixel 7` 设备画像（视口参数、触控点、像素比、User-Agent 及会话级 Canvas/Audio/WebGL 指纹），还可接入买家的 GoLogin 反检测配置与代理节点。
* **真实诱骗原话 / 界面文案**：原文未披露具体钓鱼邮件诱饵文本；受害者在仿冒域名页面中直接交互的是经远程浏览器实时推流的 Adobe、Apple iCloud 或 Google 原生官方登录界面。

#### 阶段 3：诱导完成凭据输入与 MFA 强认证交互

* **行为序列与强迫交互**：
  1. 由于前端不存在静态克隆表单，也不会向可疑脚本直接提交表单数据，仅靠静态特征和表单投递检测的钓鱼过滤工具难以拦截。
  2. 受害者在看似 100% 真实的官方界面中输入账号与密码，并继续在手机或验证器上完成一次性验证码（OTP）输入或推送审批等多因素认证（MFA）。
  3. 攻击者通过后台预设的字段提取规则（基于浏览器开发者工具选择器）实时记录已通过校验的邮箱与密码，摒弃无效误输入，同时可在控制台实时观看完整登录流程。
* **真实诱骗原话 / 界面文案**：原文未披露额外伪造弹窗文案（整个认证与 MFA 确认界面均直接流式投射自官方登录流程）。

#### 阶段 4：匹配完成路径冻结会话并持久化接管账户

* **行为序列与强迫交互**：
  1. 客户端以每秒数次的频率轮询远端页面地址，当检测到目标登录完成路径标记后自动冻结已认证会话，并可将受害者重定向至真实官方页面以掩盖劫持痕迹。
  2. 受害者完成 MFA 后的完整认证会话及浏览器配置文件直接留存在攻击者云端基础设施中，后台提供“一键恢复已保存会话”功能，并将提取的数据转发至攻击者绑定的 Telegram 机器人（相关密钥采用 AES-256-GCM 加密存储）。
  3. 由于会话凭据在 MFA 之后仍由攻击者远程浏览器持有，仅重置密码难以立即踢出攻击者；防御侧需部署绑定设备与真实域名的硬件级 Passkey（FIDO2/WebAuthn）及登录设备态势校验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心中间人流式架构**：采用云端真实 Chromium + WebRTC（60 FPS）/ noVNC 双引擎向仿冒域名推流，配合独立输入回传通道与自定义选择器提取，规避传统静态钓鱼页特征扫描。
* **反检测与运行环境加固**：支持按 `macOS` / `Windows` / `iOS` / `Pixel 7` 模板注入会话级 Canvas、Audio、WebGL 指纹及 GoLogin 云端画像；基础设施部署于非 root + seccomp 的 Docker 容器中，前置 Cloudflare Origin SSL 反向代理与反扫描/国家限流策略。
* **报告披露的可检测行为面**：Iru 指出该套件存在明确检测信号——页面会在访问阶段实施细粒度设备指纹采集、以每秒数次高频轮询远端页面状态、监测 URL 完成标记，且暴露了无需认证即可返回目标站点与流媒体配置信息的接口端点。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Iru (2026-11-24) — New PhantomVNC Phishing Kit Hijacks Sessions After MFA](https://www.iru.com/blog/phantomvnc-phishing-kit)

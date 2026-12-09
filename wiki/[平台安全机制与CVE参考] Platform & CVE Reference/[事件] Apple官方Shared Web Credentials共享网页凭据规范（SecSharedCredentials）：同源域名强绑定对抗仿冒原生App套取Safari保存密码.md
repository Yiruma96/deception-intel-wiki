# [事件] Apple官方Shared Web Credentials共享网页凭据规范（SecSharedCredentials）：同源域名强绑定对抗仿冒原生App套取Safari保存密码

* **攻击类型**：高危权限诱导 · 仿冒知名服务原生 App 因无法通过 `SecSharedCredentials` 同源域名校验而伪造“自动登录失效”钓鱼框套取账密与 2FA
* **活跃时间与地区**：2026-12（归档披露时间，基于 Apple 官方 `Shared Web Credentials` / `Security.SecSharedCredentials` 安全规范） · 全球 · 权威来源为 Apple 官方安全文档，未披露具体涉案发案数、感染量或涉案金额
* **涉事软件与样本**：涉事系统框架与机制包括 Apple `Security` 框架、`Security.SecSharedCredentials`、`iCloud Keychain`、`Safari`、`Associated Domains`（`apple-app-site-association`）；未披露具体在野仿冒应用包名、开发者/TeamID、恶意家族、钓鱼域名、C2 或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼广告或假客服引流安装仿冒原生客户端

* **行为序列与强迫交互**：
  1. 攻击者通过搜索引擎钓鱼广告、仿冒官网或假冒客服话术，诱导受害者下载并安装高仿知名加密货币交易所、银行或云服务的桌面/移动原生客户端。
  2. 受害者在日常使用中往往已通过 Safari 登录正版网站并将用户名与密码保存在 `iCloud Keychain`（iCloud 钥匙串）中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：同源域名强绑定阻断恶意客户端读取 Safari 保存凭据

* **行为序列与强迫交互**：
  1. 依据 Apple Developer 官方 `Shared Web Credentials` 规范，系统提供 `Security.SecSharedCredentials` 接口，允许**同一开发者**旗下的原生应用在无需用户重新输入用户名和密码的情况下，直接访问用户在 Safari 登录对应网站时保存于 iCloud 钥匙串中的凭据（并支持在 App 内创建新账号、更新密码或删除账号后同步回 Safari）。
  2. 但 Apple 官方明确限定：**访问共享网页凭据必须同时获得应用（App）、网站（Website）与用户（User）三方许可**，底层依赖同开发者签名与网站侧 `Associated Domains`（`apple-app-site-association`）双向密码学绑定校验。
  3. 仿冒 App 因无法伪造正版网站的 `Associated Domains` 控制权与同源开发者签名，启动后绝无可能通过合法 API 自动读取 Safari/iCloud 钥匙串中受保护的真实账密，也无法触发正版无缝共享登录与自动填充。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Apple Shared Web Credentials 通过 iCloud 钥匙串在同源原生 App 与 Safari 之间双向共享网页凭据的官方架构图](../assets/report_screenshots/p1_perm/developer-apple-com-df6d64d9e2_ec107083.png)

#### 阶段 3：弹窗谎称“自动登录失效”强迫手工重输账密与 2FA

* **行为序列与强迫交互**：
  1. 由于底层 `SecSharedCredentials` 同源域名校验必然失败，仿冒 App 为诱导受害者亲手交出受钥匙串保护的敏感凭据，在启动或登录环节主动弹出高仿真异常提示框。
  2. 弹窗以“检测到 Safari 登录态失效”或“系统安全升级导致自动登录失效”为借口，催促受害者绕过系统安全共享与自动填充保护，手工输入账号、密码及 2FA 动态验证码以完成“重新绑定”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（据原有归档记录）】**
> * 仿冒客户端高仿真弹窗向受害者提示：「系统升级导致自动登录失效，请手动输入您的账号、密码及2FA动态码以重新绑定」。
> * 相关登录引导谎称检测到 Safari 登录态失效或安全升级，需要手动重新输入账号密码。

#### 阶段 4：绕过钥匙串隔离的明文凭据回传与账户接管

* **行为序列与强迫交互**：
  1. 受害者信以为真，绕开系统原生的同源凭据共享与钥匙串防护，在仿冒客户端自绘钓鱼输入框中手工键入真实用户名、主密码与一次性 2FA 验证码。
  2. 仿冒客户端立即将捕获的明文凭据与动态码实时回传至攻击者服务端，完成对受害者银行、交易所或云服务账户的接管与资产盗转。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple 官方 `Security.SecSharedCredentials` API 集合与绑定前提（源自官方技术文档）**：
  * **核心前提**：访问共享网页凭据必须同时满足三方授权——`Supporting associated domains`（网站与 App 双向关联配置）+ 同开发者应用权限 + 用户授权确认。
  * **密码共享 API 符号**：
    * `func SecAddSharedWebCredential(CFString, CFString, CFString?, (CFError?) -> Void)`（异步为网站存储或更新共享密码，文档标记 `Deprecated`）
    * `func SecRequestSharedWebCredential(CFString?, CFString?, (CFArray?, CFError?) -> Void)`（异步获取网站对应的一个或多个共享密码，文档标记 `Deprecated`）
    * `func SecCreateSharedWebCredentialPassword() -> CFString?`（返回随机生成的强密码）
    * `let kSecSharedPassword: CFString`（值为共享密码的字典键）
* **端侧鉴伪对抗逻辑**：
  * 正版客户端与同源网站通过 `Associated Domains` 建立强绑定后，可由系统安全协调 `iCloud Keychain` 与 `Safari` 凭据共享；任何冒用知名品牌外观却无法完成官方域名关联、转而强催用户“手工重输密码与 2FA 以修复自动登录”的界面交互，均构成高置信度仿冒钓鱼破绽。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Shared Web Credentials | Apple Developer Documentation](https://developer.apple.com/documentation/security/shared-web-credentials)

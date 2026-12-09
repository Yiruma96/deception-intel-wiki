# [事件] Apple Platform Security《App access to saved passwords》：ASAuthorizationPasswordProvider域关联硬核验与假登录弹窗识别基准

* **攻击类型**：高危权限诱导 · 跨应用已保存密码授权边界绕过与仿冒自绘登录弹窗凭据窃取基准分析
* **活跃时间与地区**：2024 年 12 月 19 日（Apple 官方安全指南发布日期） · 全球范围（覆盖 iOS、iPadOS、macOS 与 visionOS 生态；原文为平台安全规范文档，未披露具体发案数或涉案金额）
* **涉事软件与样本**：对照基准为 Apple 原生密码自动填充与授权系统组件（`ASAuthorizationPasswordProvider`、`SecAddSharedWebCredential`、`Sign in with Apple`、Safari 已保存密码钥匙串、关联域授权 `com.apple.developer.associated-domains`、服务端验证文件 `apple-app-site-association` 与 `.well-known/apple-app-site-association`）；对抗对象为缺失合法网站域关联却自绘仿冒系统或第三方服务登录窗的窃密与钓鱼应用（原文未披露具体恶意样本包名、签名证书或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：域关联双向声明缺失导致无法建立受信任关系

* **行为序列与强迫交互**：
  1. 根据 Apple 官方《App access to saved passwords》规范，应用只能在应用开发者、网站管理员与用户三方均明确同意的前提下访问 Safari 已保存密码。应用开发者必须在应用中声明 `com.apple.developer.associated-domains` 授权（entitlement），在其中列出关联网站的完整限定域名（fully qualified domain names）；同时网站管理员必须在对应网站服务器上托管 `apple-app-site-association` 或 `.well-known/apple-app-site-association` 文件，列明经 Apple 批准的应用唯一标识符（app identifiers）。
  2. 当携带 `com.apple.developer.associated-domains` 授权的应用被安装时，iOS、iPadOS 与 visionOS 会向清单中列出的每一个网站发起 TLS 请求以核验上述关联文件；仅当服务器返回的 `apple-app-site-association` 文件中明确包含正在安装的应用标识符时，操作系统才会将网站与应用标记为具有受信任关系（trusted relationship）。
  3. 恶意或钓鱼应用在伪装银行、云盘、企业邮箱或 Apple 账户客户端时，由于无法控制目标合法网站的 HTTPS 服务器，无法在目标域名的 `.well-known/apple-app-site-association` 中写入自身应用标识符，因而在安装核验阶段即无法与目标服务建立系统认可的受信任关系。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统级密码自动填充授权弹窗被阻断

* **行为序列与强迫交互**：
  1. 合规应用通过 `ASAuthorizationPasswordProvider` 与 `SecAddSharedWebCredential` 请求 Password AutoFill 钥匙串协助用户登录（并可与 Sign in with Apple 统一编排，使无论用户账号是基于密码还是通过 Apple 登录创建，均由同一套 API 协同完成登录流程）。
  2. Apple 平台安全机制严格限定：只有当应用与网站之间已经建立受信任关系时，调用 `ASAuthorizationPasswordProvider` 与 `SecAddSharedWebCredential` 才会向用户触发系统级的同意提示弹窗；用户必须明确点击同意，系统才会向应用释放、更新或删除对应的已保存密码。
  3. 由于恶意应用未通过域关联校验，即便尝试调用相关凭据接口，也无法触发系统代为填充目标站点的已保存钥匙串凭据，从而阻断了攻击者直接调用系统接口静默读取 Safari 已存密码的路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：转而渲染仿冒登录界面诱导手动输入明文凭据

* **行为序列与强迫交互**：
  1. 在无法通过系统 `ASAuthorizationPasswordProvider` 与合法域关联机制调取已保存密码的约束下，窃密与钓鱼应用放弃调用原生自动填充授权流，转而在自身窗口或网页视图中渲染仿冒系统账号、云服务或金融站点的自定义登录界面。
  2. 此类自绘或独立输入窗口刻意脱离系统 Password AutoFill 关联校验，迫使受害者无法使用已保存密码的一键自动填充功能，只能手动在假冒输入框中逐字键入明文账号与密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：明文凭据窃取与基于域关联硬核验的识别基准

* **行为序列与强迫交互**：
  1. 一旦受害者在仿冒登录界面中手动提交账号与密码，恶意进程即可直接截获内存中的明文输入并外传至攻击者控制端。
  2. 依据 Apple 官方安全边界可确立清晰的端侧识别基准：任何在界面中宣称代表特定外部网站、云服务或系统账号进行登录验证，但进程本身既未携带对应域名的 `com.apple.developer.associated-domains` 授权并完成服务端 AASA 双向验证、又未通过 `ASAuthorizationPasswordProvider` 原生授权提示流转的密码输入界面，均违背原生可信登录协议，应判定为高危仿冒登录诱骗特征。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [App access to saved passwords - Apple Support](https://support.apple.com/guide/security/app-access-to-saved-passwords-sec8762eb992/web)

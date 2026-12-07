# [事件] Apple官方Authentication Services认证服务框架规范：ASWebAuthenticationSession、自动填充凭据提供者与Platform SSO对抗仿冒登录框

- **追踪批次**：`Hop-159B`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Apple开发者官方文档Authentication Services体系化界定了ASWebAuthenticationSession隔离网页认证、ASCredentialProviderViewController自动填充、ASCredentialExportManager凭据迁移与macOS Platform SSO扩展的安全边界，为端侧甄别恶意应用绕过原生认证框架改用嵌入式WebView或假系统框窃取账号密码提供权威对照。

## 1. 机制与诱骗面综述

依据Apple Developer官方《Authentication Services》规范：macOS上的安全身份认证由系统原生托管——Web OAuth/单点登录应通过隔离的`ASWebAuthenticationSession`完成（使宿主应用无法窥探用户输入密码），第三方密码管理器需经用户显式授权`AutoFill Credential Provider Entitlement`与`ASCredentialProviderViewController`方能参与自动填充，凭据导入导出受`ASCredentialExportManager`/`ASCredentialImportManager`规范约束，企业身份则由macOS `Platform Single Sign-on (Platform SSO)`系统扩展统一承载。在野M4凭证钓鱼与窃密软件常故意避开`ASWebAuthenticationSession`与Platform SSO，转而在应用内嵌不受保护的WebView或高仿真自绘弹窗中伪造Apple ID、iCloud或企业SSO登录界面，直接截取用户明文口令与一次性验证码。

## 2. 端侧四阶段交互链

1. 恶意macOS应用（如假办公插件或盗版软件）以“需验证Apple ID/企业单点登录以激活授权”为由拉起登录页面 → 2. 应用刻意不调用受系统地址栏与Cookie隔离保护的`ASWebAuthenticationSession`，而是展示去边框自绘窗口或隐藏真实URL的嵌入式WebView → 3. 受害者误以为是正规系统SSO或iCloud登录框，顺手输入主账号密码及二次验证码 → 4. 恶意进程直接拦截键盘输入与表单提交，完成账号接管并尝试触发进一步凭据导出

## 3. 核心要点提炼

> 正规macOS第三方登录与企业SSO均应经由`ASWebAuthenticationSession`或Platform SSO系统托管界面完成，任何陌生应用在无地址栏自绘窗口内索要Apple ID/企业SSO明文密码均属高危M4钓鱼。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧page-tagger与3B Agent应对非Apple原生进程绘制的仿Apple ID/iCloud/企业SSO登录界面（缺乏`ASWebAuthenticationSession`系统托管特征）直接判定钓鱼拦截；HSDR需监控未获可信签名的应用调用凭据导出流程或诱导用户开启陌生AutoFill Credential Provider扩展。

## 5. 一手验证来源

- [Authentication Services | Apple Developer Documentation](https://developer.apple.com/documentation/authenticationservices)

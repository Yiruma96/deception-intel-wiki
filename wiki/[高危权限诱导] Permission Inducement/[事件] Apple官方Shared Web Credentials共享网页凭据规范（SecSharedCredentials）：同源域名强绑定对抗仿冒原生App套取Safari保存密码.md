# [事件] Apple官方Shared Web Credentials共享网页凭据规范（SecSharedCredentials）：同源域名强绑定对抗仿冒原生App套取Safari保存密码

- **追踪批次**：`Hop-159B`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Apple开发者官方文档Shared Web Credentials明确了SecSharedCredentials通过同开发者签名与网站Associated Domains强绑定实现Safari与原生App间的安全凭据共享，反衬出仿冒App因无法通过域名绑定验证而不得不弹出高仿真“重新登录同步密码”钓鱼框（M4）的必然破绽。

## 1. 机制与诱骗面综述

依据Apple Developer官方《Shared Web Credentials》规范：通过`Security.SecSharedCredentials`接口，同一开发者旗下的原生应用只有在通过服务端`apple-app-site-association`（Associated Domains）密码学双向验证后，才能与Safari及iCloud钥匙串无缝共享对应网站已保存的用户名与密码。这意味着任何仿冒金融、交易所或云服务的钓鱼App绝无可能通过合法API自动读取受害者在Safari中保存的真实凭据；因此攻击者必然在假App启动时制造“检测到Safari登录态失效/安全升级需手动重新输入账号密码”的界面借口，诱骗受害者亲手把本受钥匙串保护的敏感密码键入钓鱼输入框。

## 2. 端侧四阶段交互链

1. 受害者被钓鱼广告或假客服引导安装仿冒某知名交易所、银行或云服务的桌面/移动客户端 → 2. 仿冒App因无法通过`SecSharedCredentials`同源域名双向校验，无法触发系统原生自动填充与安全共享 → 3. 界面随即弹出高仿真提示框“系统升级导致自动登录失效，请手动输入您的账号、密码及2FA动态码以重新绑定” → 4. 受害者绕过系统自动填充保护，手工将密码键入假客户端并遭实时回传窃取

## 3. 核心要点提炼

> `SecSharedCredentials`的同源域名强绑定让仿冒App永远无法触发正版自动填充，凡知名服务客户端异常无法自动填充却强催用户手工重输账号密码，均是高置信度M4仿冒钓鱼信号。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应核验声称代表知名金融/云品牌的客户端是否具备对应的官方Team ID与合法Associated Domains绑定；page-tagger与3B Agent需对“自动填充失效，请手动输入主密码与验证码重新绑定”的异常登录话术触发仿冒告警，提醒用户核对应用来源与签名。

## 5. 一手验证来源

- [Shared Web Credentials | Apple Developer Documentation](https://developer.apple.com/documentation/security/shared-web-credentials)

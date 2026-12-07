# [事件] Apple官方TopLevel描述文件顶层属性规范：PayloadRemovalDisallowed防删锁与ConsentText社工欺骗声明机制

- **追踪批次**：`Hop-155B`
- **涉及地区**：全球
- **披露/更新时间**：2026-06
- **§0 准入自检**：Apple开发者官方文档TopLevel明确.mobileconfig顶层键包含PayloadRemovalDisallowed（macOS 10.15+可锁死手动安装的描述文件禁止用户删除，除非输入移除密码）与ConsentText（多语言弹窗同意文案），构成恶意描述文件“安装前用高仿官方话术诱骗、安装后锁死防卸载”的双重社工利器。

## 1. 机制与诱骗面综述

Apple Developer官方《TopLevel》规范定义了每个macOS/iOS配置描述文件（.mobileconfig）最外层控制属性，其中两项字段在流氓配置与广告劫持实战中被高频武器化：一是TopLevel.ConsentText，允许攻击者按系统语言定制安装前必显的“用户同意协议”弹窗文案，常被用来冒充“Apple安全中心/运营商官方认证/企业IT合规声明”消解受害者疑虑；二是PayloadRemovalDisallowed，文档明确在macOS 10.15+上设为true且未设或隐藏移除密码时，将阻止用户手动删除该描述文件，导致受害者中招后在系统设置发现“移除(-)”按钮置灰失效而陷入持久劫持。

## 2. 端侧四阶段交互链

1. 广告劫持软件或流氓MDM在构造恶意.mobileconfig时，在TopLevel中写入伪装官方口吻的多语言ConsentText（如“点击安装以完成macOS网络证书官方校验”），并将PayloadRemovalDisallowed设为true → 2. 受害者双击文件时首先看到攻击者精心伪造的ConsentText权威背书，误信并输入管理员密码批准安装 → 3. 安装后受害者发现浏览器主页被锁或流量异常，前往“系统设置 > 描述文件”却因PayloadRemovalDisallowed=true无法直接点击删除 → 4. 端侧SG应在解析.mobileconfig时标红告警PayloadRemovalDisallowed=true，并向用户明确提示ConsentText内容由文件作者任意编写、不代表Apple官方

## 3. 核心要点提炼

> Apple TopLevel规范允许.mobileconfig通过ConsentText植入任意多语言伪造背书，并借PayloadRemovalDisallowed=true锁死手动安装描述文件防用户删除。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在用户打开外部.mobileconfig时直接高亮揭示PayloadRemovalDisallowed=true防删标志，并警示ConsentText为第三方自定义文本而非Apple官方声明。

## 5. 一手验证来源

- [TopLevel | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/toplevel)

# [事件] Apple官方Security框架与Authorization Services/Authorization Plug-ins规范：正规系统提权鉴权vs假密码窗与恶意AuthPlugin持久化

- **追踪批次**：`Hop-156B`
- **涉及地区**：全球
- **披露/更新时间**：2026-06
- **§0 准入自检**：Apple开发者官方文档Security总览明确系统原生提权须经Authorization Services交由系统SecurityAgent鉴权，同时规范可扩展认证决策的Authorization Plug-ins，划清原生安全提权弹窗与恶意osascript假密码窗及恶意AuthPlugin窃密后门的界线。

## 1. 机制与诱骗面综述

Apple Developer官方《Security Framework Overview》系统勾勒了macOS身份认证、代码签名验证与权限控制的官方接口体系：正规非沙盒应用需要访问系统受限区域时，应调用Authorization Services由系统级SecurityAgent进程独立绘制并校验管理员密码，应用本身绝不应直接接触用户的明文开机密码；同时系统提供Authorization Plug-ins用于企业扩展登录与授权决策。在攻防对抗中，窃密木马因无法从系统Authorization Services拿到明文密码，便刻意绕开官方API改用osascript或自绘假弹窗套取明文；而高阶APT在取得提权后，则可能向系统植入恶意Authorization Plug-in在每次登录瞬间静默截获明文开机口令。

## 2. 端侧四阶段交互链

1. 正规macOS安装器或系统工具经Authorization Services唤起系统SecurityAgent认证窗，应用进程全程无法读取用户输入的明文密码 → 2. 窃密木马为获取明文密码以解锁钥匙串或执行sudo，刻意绕开Authorization Services改用osascript/自绘仿系统密码框行骗 → 3. 少数高阶持久化后门在骗得root权限后，甚至注册恶意Authorization Plug-in挂钩系统真实登录认证流程持续收割改密后的新口令 → 4. 端侧防线需同时拦截“非SecurityAgent进程索要系统密码”与“异常新增第三方Authorization Plug-ins”两条战线

## 3. 核心要点提炼

> macOS正规提权经Authorization Services由SecurityAgent隔离收密，绕开该API自绘弹窗索密或向系统植入未知Authorization Plug-in均为高危窃密信号。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应阻断非SecurityAgent进程弹出的系统密码输入框，并定期审计/Library/Security/SecurityAgentPlugins目录防恶意Authorization Plug-in驻留。

## 5. 一手验证来源

- [Security | Apple Developer Documentation](https://developer.apple.com/documentation/security/)

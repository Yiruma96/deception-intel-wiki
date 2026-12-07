# [事件] MITRE ATT&CK企业端GUI输入捕获规范（T1056.002 v1.3，2026-05更新）：AppleScript配合窗口活动监控在敏感时机精准伪造安装器与系统鉴权弹窗

- **追踪批次**：`Hop-164B`
- **涉及地区**：全球
- **披露/更新时间**：2026-05
- **§0 准入自检**：MITRE ATT&CK 2026-05-12更新企业子技术规范T1056.002 v1.3（GUI Input Capture）系统归档macOS攻击者利用AppleScript伪造安装器、杀软清理或浏览器/邮件认证框套取凭据，并重点指出其常与窗口活动发现（Application Window Discovery）联动，在用户刚访问敏感站点瞬间精准弹出假框（M4）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Input Capture: GUI Input Capture (T1056.002, v1.3)》（2026年5月12日更新）：在macOS与桌面端，用户习惯在安装软件、运行安全工具或访问敏感企业系统时输入密码。攻击者借AppleScript（`osascript`）等脚本语言精确模仿操作系统鉴权框、假安装器提权提示、假恶意软件清理工具或浏览器/邮件客户端登录窗，更常将假密码框触发与“用户活动监控（Browser Information Discovery / Application Window Discovery）”串联——仅当检测到用户正打开网银、云控制台、密码管理器或邮件客户端瞬间才弹出高仿真密码框，从而借助高度契合的上下文情境大幅提升明文密码骗取成功率。

## 2. 端侧四阶段交互链

1. 恶意载荷落地macOS后先静默执行前台应用窗口与浏览器活动发现，等待受害者打开敏感业务站点、邮件客户端或系统偏好设置 → 2. 在受害者进入高敏感操作窗口的瞬间，恶意进程调用AppleScript弹出外观与系统或当前应用高度一致的伪造认证对话框 → 3. 受害者因弹窗时机与当前操作高度吻合而放松警惕，顺手输入系统登录密码或主账号口令 → 4. 明文凭据被恶意脚本直接截获并回传C2用于后续横向渗透或资产窃取

## 3. 核心要点提炼

> “敏感窗口/浏览器活动监听 + 毫秒级精准触发AppleScript仿冒密码框”将M4静态假弹窗升级为情境自适应的高转化凭证陷阱。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR需将“非交互脚本/陌生后台进程监听前台窗口切换 → 紧随调用`osascript display dialog`含隐藏输入（`with hidden answer`）”作为高置信度M4阻断规则；3B Agent需核验弹出密码框的真实进程签名与宿主归属并拦截仿冒框。

## 5. 一手验证来源

- [GUI Input Capture, Sub-technique T1056.002 - Enterprise | MITRE ATT&CK](https://attack.mitre.org/techniques/T1056/002/)

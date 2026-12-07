# [事件] Group-IB披露ClickLock Stealer macOS窃密木马（2026-07）：ClickFix粘贴触发osascript高仿Apple图标假系统密码框并用dscl实时验密

- **追踪批次**：`Hop-161B`
- **涉及地区**：全球
- **披露/更新时间**：2026-07
- **§0 准入自检**：Group-IB 2026-07-16深度报告剖析新型macOS窃密木马ClickLock Stealer：经ClickFix一次粘贴触发后，调用osascript结合预下载的Apple官方风格图标与受害者真实$USER用户名渲染几可乱真的假macOS系统密码框，并通过dscl /Local/Default -authonly "$USER"实时核验输入密码真伪（M3+M4）。

## 1. 机制与诱骗面综述

依据Group-IB 2026年7月16日发布的《ClickLock Stealer: Paste Once, Lose Everything》技术分析：ClickLock Stealer将ClickFix社工粘贴入口与精细化视觉仿冒的M4假系统密码框结合到极致。受害者一旦受骗在Terminal粘贴执行初始命令，木马立即拉取一枚定制Apple系统图标，动态读取当前登录用户的真实系统用户名（`$USER`），随即调用原生`osascript`构造一个外观与系统鉴权窗几乎无法肉眼分辨的密码对话框。用户输入密码后，ClickLock立即在后台执行`dscl /Local/Default -authonly "$USER"`向本地目录服务核验密码正确性——若输错则循环逼问直至验证通过，从而确保100%拿到真实明文开机密码用于后续解密钥匙串、浏览器凭据与敏感数据。

## 2. 端侧四阶段交互链

1. macOS用户被ClickFix钓鱼页面诱导复制并向Terminal粘贴运行一行混淆命令 → 2. 落地脚本静默下载仿官方Apple图标并获取受害者真实系统用户名`$USER` → 3. 恶意进程调用`osascript`弹出带Apple图标与真实用户名的假系统密码框，诱导用户键入macOS登录密码 → 4. 后台立即调用`dscl /Local/Default -authonly "$USER"`实时核验明文密码，校验失败则反复弹窗逼输，成功后即刻展开钥匙串与全盘敏感资产窃取

## 3. 核心要点提炼

> `osascript`加载外部下载Apple图标+嵌入真实`$USER`用户名+`dscl /Local/Default -authonly`循环验密，构成ClickLock Stealer等2026年macOS M4假系统密码框的黄金行为指纹。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR应在Endpoint Security中强阻断“非白名单脚本子进程调用`osascript display dialog ... with hidden answer` + 紧随`dscl /Local/Default -authonly`密码验证”的黄金组合链；SG与3B Agent需对ClickFix终端粘贴动作与动态下载图标文件至`/tmp`用于`osascript`弹窗的行为实时拦截。

## 5. 一手验证来源

- [ClickLock Stealer: Paste Once, Lose Everything - Group-IB](https://www.group-ib.com/blog/clicklock-stealer-macos-malware/)

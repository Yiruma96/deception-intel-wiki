# [事件] WithSecure 深度解析 Phexia macOS ClickFix 木马（2026-11）：假系统偏好密码框 `dscl` 验真与 Polygon 链上 C2 链

- **追踪批次**：`Hop-179B`
- **涉及地区**：全球（macOS 桌面终端与企业用户）
- **披露/更新时间**：2026-11-04
- **§0 准入自检**：符合 §0：完整还原 ClickFix 终端粘贴执行入口、仿冒“System Preferences”假系统密码弹窗、调用 `dscl . authonly` 循环校验直至落盘 `~/.passphrase` 及钥匙串/浏览器凭据窃取全链。

## 1. 机制与诱骗面综述

2026 年 11 月 4 日，WithSecure W-Labs 发布深度威胁报告，全面拆解通过 ClickFix 攻击投递的模块化 macOS 后门与窃密木马 Phexia。自 2026 年 6 月至 10 月，Phexia 演进出伪装苹果系统组件的 LaunchAgent 命名（`com.Apple.<16位小写字母>`）及混淆 AppleScript 加载器，并借助 Polygon 区块链智能合约（`getServerURL()` 选择器 `0x2686ecea`）动态解析 C2 域名抗封禁。其核心交互诱骗在于反复弹出假“System Preferences”密码框，调用 `dscl . authonly` 先探测空密码再逐次验证用户输入，直至拿到真实登录密码写入 `~/.passphrase`，随后用 `security find-generic-password` 掠夺 Chrome/Edge/Brave/Opera/Vivaldi 的 `Safe Storage` 密钥、登录钥匙串、密码管理器扩展与加密钱包，并可下发 XMRig 挖矿载荷。

## 2. 端侧四阶段交互链

1. **入口诱骗（ClickFix 粘贴执行）**：攻击网页诱导 macOS 用户复制混淆命令并粘贴至 Terminal 运行，绕过浏览器下载隔离检查直接拉起第一阶段加载器。
2. **持久化伪装（`com.Apple.*` LaunchAgent）**：自 2026 年 10 月起，载荷植入形如 `com.Apple.<16位小写字母>` 的 LaunchAgent 冒充苹果原生服务，并将高度混淆的 AppleScript 逻辑隐藏于持久化配置中。
3. **循环假密码弹窗挟持（`dscl . authonly` 实时验真）**：后门弹出伪造的“System Preferences”授权框诱导输入 macOS 登录密码，并直接通过命令行 `dscl . authonly <user> <password>` 实时校验；若验证失败则持续重弹，甚至在感染后仍反复触发，直至真实口令被写入 `~/.passphrase`。
4. **全量凭据窃密与链上 C2 轮换**：利用窃得的登录密码配合 `security find-generic-password -w -s '<Browser> Safe Storage'` 提取五大浏览器解密密钥，复制 Cookies/History/Login Data/Web Data、登录钥匙串与密码管理器扩展至 `/tmp/<hex>/Browsers/` 打包外传至 Polygon 合约解析出的 C2 域名。

## 3. 核心要点提炼

- **明文口令命令行参数反成高置信检测锚点**：Phexia 直接将用户输入的密码作为参数传给 `dscl . authonly`，使 EDR/SIEM 进程命令行日志可直接捕获这一典型假弹窗验真行为。
- **Polygon 智能合约死信箱抗域名封禁**：2026 年 6 月至 10 月持续通过链上合约 `0xA3a603F8a454a9c905b4c579Bb72628F7C15C2A0` 与新合约查询 `getServerURL()`，传统静态域名黑名单迅速失效。
- **持久化后仍持续追讨真实口令**：密码捕获不仅发生在首次安装瞬间，后门会在感染后的数小时至数天内再次弹窗套取有效凭据。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：扫描 `~/Library/LaunchAgents` 中异常仿冒 `com.Apple.<16位随机字符>` 的 plist 及残留文件 `~/.passphrase`，并将 Polygon 恶意合约地址与 `0x2686ecea` 选择器调用纳入网络规则。
- **HSDR（高危行为动态审计）**：通过 macOS ESF 高优先级告警任何非系统认证进程调用 `dscl . authonly` 进行口令测试，以及随后紧跟 `security find-generic-password -w -s '... Safe Storage'` 读取多款浏览器钥匙串条目的进程树。
- **page-tagger（端侧界面意图分类）**：在浏览器侧拦截 ClickFix 终端粘贴诱骗页；在桌面侧识别非 `SecurityAgent` 进程绘制的仿冒“System Preferences”密码输入框。
- **3B Agent（端侧多模态语义研判）**：关联“终端粘贴启动 → `osascript` 假系统偏好弹窗 → `dscl` 验真 → 读取浏览器 Safe Storage”四段因果链，自动判定为 Phexia 窃密并阻断外传。

## 5. 一手验证来源

- [Inside Phexia: A macOS malware delivered through ClickFix - WithSecure](https://www.withsecure.com/en/resources-hub/w-labs/phexia-macos-malware/)

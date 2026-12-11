# [事件] OSX Proton冒充安全检测工具与视频转码器更新骗取管理员密码提权案

* **攻击类型**：高危权限诱导 · 供应链投毒/仿冒安全博客分发与高仿原生样式自定义密码框（`AuthorizationWindow`）钓鱼提权窃密
* **活跃时间与地区**：2017 年 3 月首次现身（初期 `OSX/Proton.A` 以 40 BTC 兜售） → 2017 年 5 月（`OSX/Proton.B` 劫持 HandBrake 镜像站，2017-05-10 Objective-See 披露） → 2017 年 11 月（仿冒 Symantec 博客投放假专杀，2017-11-19 Malwarebytes 披露） · 全球范围（两起报告均未披露具体总感染台数与直接资金损失总额）
* **涉事软件与样本**：
  * **恶意家族**：`OSX/Proton`（含 `OSX/Proton.B` / `XProtect_OSX_Proton_B`）
  * **变体 A（视频转码器供应链投毒，2017-05）**：被篡改的开源视频转码器 `HandBrake.app`（`handbrake.fr` 镜像站投毒；内嵌加密归档 `Contents/Resources/HBPlayerHUDMainController.nib` 释放至 `/tmp/HandBrake.app`）；`OSX/Proton.B` 主载荷 SHA-1：`a8ea82ee767091098b0e275a80d25d3bc79e0cea`；持久化应用 `~/Library/RenderFiles/activity_agent.app/Contents/MacOS/activity_agent` 与 `~/Library/LaunchAgents/fr.handbrake.activity_agent.plist`；C2 域名 `handbrake.cc`、`handbrake.biz`、`ls.handbrake.biz`、`handbrake.biz:8443`、`handbrakestore.com`、`luwenxdsnhgfxckcjgxvtugj.com`、`6gmvshjdfpfbeqktpsde5xav.com`、`kjfnbfhu7ndudgzhxpwnnqkc.com`、`yaxw8dsbttpwrwlq3h6uc9eq.com`、`qrtfvfysk4bdcwwwe9pxmqe9.com`、`fyamakgtrrjt9vrwhmc76v38.com`、`kcdjzquvhsua6hlfbmjzkzsb.com`、`ypu4vwlenkpt29f95etrqllq.com`
  * **变体 B（仿冒安全专杀工具，2017-11）**：伪造应用 `Symantec Malware Detector.app`（代码签名开发者：`Sverre Huseby`，Team ID：`E224M7K47W`，后被苹果吊销；VirusTotal 关联哈希前缀 `8ec049cf1`）；钓鱼域名 `symantecblog.com`（WHOIS 盗用赛门铁克地址 `350 Ellis Street, Mountain View, CA 94043`，注册邮箱 `connelcristopher@protonmail.com`，使用 Comodo PositiveSSL 证书而非 Symantec CA）；持久化与缓存路径 `/Library/LaunchAgents/com.apple.xpcd.plist`、`/Library/.random/`、`/Library/.cachedir/`
  * **共有系统篡改文件**：`/private/etc/sudoers`（末尾追加 `Defaults !tty_tickets`）
  * **高危权限**：系统管理员明文密码与 `sudo` 免票据持久特权、系统钥匙串（Keychain）、1Password 密码库、GPG 私钥、浏览器凭据与全局键盘/截屏权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（供应链镜像劫持 / 仿冒安全博客投毒）

* **行为序列与强迫交互**：
  1. **变体 A（HandBrake 镜像站投毒，2017-05）**：攻击者入侵开源视频转码器 `HandBrake`（`handbrake.fr`）的一台官方下载镜像服务器，将正常安装包替换为捆绑 `OSX/Proton.B` 的木马化磁盘映像。
  2. **变体 B（仿冒 Symantec 安全博客，2017-11）**：攻击者注册高仿域名 `symantecblog.com` 镜像赛门铁克官方博客，编造“发现 2014 年恶意软件 `CoinThief` 新变种”的虚假安全通告，在文章中推荐不存在的专杀软件 `"Symantec Malware Detector"`；同时借助搜索引擎投毒（如构造 `lmgtfy.com/?q=cointhief+m...` 链接）以及大量虚假账号与疑似被盗的真实 Twitter 账号传播钓鱼链接。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（虚假威胁通告与假专杀推广）】**
> * 仿冒站点 `symantecblog.com` 伪造了一篇关于 `CoinThief` 新变种爆发的虚假安全博客文章，声称已发现新的 `CoinThief` 变体并推广并不存在的 `"Symantec Malware Detector"`（赛门铁克恶意软件检测器）用于查杀该威胁。

![阶段 1 实景（报告原图）：安全研究员 @noarfromspace 披露 OSX.Proton 借虚假推文与搜索投毒引流至 symantecblog.com 的证据链](../../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-49e8122bed_3ea10ebd.png)

![阶段 1 实景（报告原图）：symantecblog.com 的 WHOIS 信息盗用了 Symantec 真实地址，但注册邮箱暴露为 connelcristopher@protonmail.com](../../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-49e8122bed_2e1d451e.png)

![阶段 1 实景（报告原图）：www.symantecblog.com 所用 SSL 证书由 COMODO 签发，而非 Symantec 自有证书颁发机构](../../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-49e8122bed_c8ddb832.png)

#### 阶段 2：诱导下载并运行带签名或合法表象的恶意应用

* **行为序列与强迫交互**：
  1. **变体 A（`HandBrake.app`）**：受害者下载并打开木马化 `HandBrake.app`。应用启动后由 `HBApplication` 的 `init` 方法调用 `comrad:`（`/bin/sh -c`）检查进程列表中是否存在 `activity_agent`；若未感染，则使用硬编码密码解压 `HBPlayerHUDMainController.nib` 至 `/tmp/HandBrake.app`，执行 `xattr -c` 清除隔离属性并启动该载荷，同时主程序继续运行正常的视频转码界面掩护受害者。
  2. **变体 B（`Symantec Malware Detector.app`）**：因该恶意 dropper 持有苹果开发者证书签名（`Sverre Huseby` / `E224M7K47W`），可顺利通过默认 Gatekeeper 检查。受害者启动应用后，界面仅显示一个印有 Symantec 品牌标识与 `"Check"` 按钮的极简扫描窗口（若此时退出则尚未安装恶意载荷）。
* **真实诱骗原话 / 界面文案**：

> **【应用界面按钮文案（`Symantec Malware Detector.app`）】**
> * `"Check"`（检查 / 开始检测）

#### 阶段 3：弹出高仿系统原生样式自绘密码框骗取管理员明文密码

* **行为序列与强迫交互**：
  1. **变体 A（`HandBrake.app`）**：释放的 `/tmp/HandBrake.app` 先检测 `/Library/Extensions/` 下是否存在 `LittleSnitch.kext`、`Radio Silence.kext` 或 `HandsOff.kext`（若检测到防火墙则立即静默退出），并通过 RSA 公钥校验 `.tmpdata` 授权文件；通过后从解密的 `.hash` 任务配置中提取诱导话术，调用自绘窗口类 `AuthorizationWindow` 弹出高仿 macOS 原生样式的密码输入框，谎称需要安装额外视频编解码器。
  2. **变体 B（`Symantec Malware Detector.app`）**：受害者点击 `"Check"` 按钮后，程序同样弹出一个外观与 macOS 系统原生管理员授权框极其相似的伪造密码请求框。与真正调用系统授权框架不向应用回传密码不同，该自绘窗口会直接截获受害者输入的明文管理员密码；随后界面展示一条“正在扫描电脑”的虚假进度条麻痹用户，后台实则已开始安装 Proton。
  3. 获得输入后，变体 A 立即执行 `echo '<password>' | sudo -S echo success;` 验证密码有效性，并借临时脚本 `~/Library/sco.command` 向 `/etc/sudoers` 写入 `Defaults !tty_tickets`（随后执行 `killall Terminal` 清理终端痕迹），彻底解除后续 `sudo` 终端会话票据隔离限制。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统密码弹窗话术（变体 A 解密自 `.hash` 配置文件）】**
> * `"HandBrake needs to install additional codecs. Enter your password to allow this."`（HandBrake 需要安装额外编解码器。请输入您的密码以允许此操作。）
>
> **【原文转述话术（变体 B 假安全扫描授权流程）】**
> * 点击 `"Check"` 按钮后，应用弹出高仿 macOS 原生请求样式的假管理员密码框诱导输入凭据；一旦用户输入密码，界面随即呈现“正在扫描计算机”的进度条，实则在后台静默完成 `OSX.Proton` 植入。

#### 阶段 4：持久化驻留、解密钥匙串与全量凭据窃密

* **行为序列与强迫交互**：
  1. **隐蔽持久化**：变体 A 将主体安装至 `~/Library/RenderFiles/activity_agent.app/Contents/MacOS/activity_agent` 并写入 `~/Library/LaunchAgents/fr.handbrake.activity_agent.plist`（配置 `RunAtLoad=true` 与 `KeepAlive=true`）；变体 B 则在 `/Library/.random/` 部署载荷、在 `/Library/.cachedir/` 暂存待外传数据，并通过 `/Library/LaunchAgents/com.apple.xpcd.plist` 维持自启。
  2. **窃密与解密钥匙串**：恶意程序将窃取的管理员明文密码（如日志记录中的 `testpw`）、系统版本（`10.12.6`）、区域语言（`en_US`）等 PII 写入隐藏文件（`.crd` / `.bcrd`）；随后打包收集系统与用户钥匙串（`~/Library/Keychains/`、`/Library/Keychains/` -> `KC.zip`）——**由于已骗取用户登录密码，攻击者可直接离线或在线解密钥匙串中的全部敏感条目**。
  3. **全平台浏览器、密码管理器与隐私收割**：指令集同时覆盖打包 Chrome（`Login Data`、`Cookies`、`Bookmarks`、`History`、`Web Data`）、Firefox（`cookies.sqlite`、`formhistory.sqlite`、`logins.json`）、Safari（`Cookies`、`Form Values`）、Opera 登录与表单数据，以及 `~/.gnupg` GPG 密钥、1Password 3.9/4 密码金库（`GNU_PW.zip`），并具备 `screencapture` 静默截屏、键盘记录（`_STROKES`）、强杀 `Console` / `Wireshark` 及清空 `/var/log/*` 与 `/Library/Logs/*` 日志的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方界面文案（变体 B 仅以伪造扫描进度条掩护后台窃密）。

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽载荷解包与合法功能掩护（变体 A）**：木马化 `HandBrake.app` 在 `Info.plist` 将 `NSPrincipalClass` 设为 `HBApplication`，并在 `-[HBApplication init]` 中通过字符串解码函数 `_DWOI` 与 `-[HBAppDelegate comrad:]`（封装 `NSTask` 执行 `/bin/sh -c`）以口令解压伪装为界面资源的 `HBPlayerHUDMainController.nib`，随后 `xattr -c` 剥离 Quarantine 标记拉起 `/tmp/HandBrake.app`，同时保留完整转码功能。
* **防火墙检测、RSA 授权校验与加密任务表**：`OSX/Proton.B` 启动后调用 `dlopen`/`dlsym` 动态解析 `ptrace` 执行 `PT_DENY_ATTACH`（`0x1f`）反调试；随后检查 `LittleSnitch.kext`、`Radio Silence.kext`、`HandsOff.kext` 存在即直接 `exit(0)`；继而用内置 RSA 公钥验证 `.tmpdata` 的 `checksum` 与有效期（`chameleo`），最终使用 `[RNDecryptor decryptData:withPassword:error:]`（密钥 `9fe4a0c3b63203f096ef65dc98754243979d6bd58fe835482b969aabaaec57e`）解密 `Contents/Resources/.hash` 中的全量 Shell 指令与 C2 列表。
* **伪造原生认证窗口与 `sudoers` 降盾**：样本实现专门的 `AuthorizationWindow` Objective-C 类在用户态直接收集明文密码，再经 `sudo -S` 验证并向 `/etc/sudoers`（或 `/private/etc/sudoers`）追加 `Defaults !tty_tickets`，使恶意进程跨终端/会话免密复用 `sudo` 权限；变体 B 同时利用有效苹果开发者签名（Team ID `E224M7K47W`）绕过早期 Gatekeeper 拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proton spreading through fake Symantec blog - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2017/11/osx-proton-spreading-through-fake-symantec-blog)
  * [Proton B: A brief analysis, at 6 miles up - Objective-See](https://objective-see.org/blog/blog_0x1F.html)

# [事件] OSX.Proton克隆赛门铁克官方安全博客谎报木马疫情诱导下载签名假专杀工具骗取明文root密码案

* **攻击类型**：高危权限诱导 / 仿冒安全厂商博客与虚假专杀工具凭证钓鱼（macOS 木马）
* **活跃时间与地区**：2017 年 11 月（`OSX.Proton` 家族最早于 2017 年 3 月出现，此前曾通过 Handbrake 及 Eltima Software 供应链投毒传播） · 全球 macOS 用户 · 感染量与损失金额原文未披露
* **涉事软件与样本**：恶意家族 `OSX.Proton`；伪装应用 `Symantec Malware Detector.app`（完全虚构的专杀工具名称，实际为木马释放器 dropper）；仿冒安全博客域名 `symantecblog[dot]com`（注册邮箱 `connelcristopher@protonmail.com`，使用 Comodo 签发的 `PositiveSSL` 证书）；代码签名信息为 `Sverre Huseby`，Team Identifier `E224M7K47W`（后被 Apple 吊销）；持久化与隐藏路径 `/Library/LaunchAgents/com.apple.xpcd.plist`、`/Library/.random/`、`/Library/.cachedir/`；系统配置篡改 `/private/etc/sudoers`；原文未披露完整 SHA-256（推文截图中曾提及 VirusTotal 样本链接 `8ec049cf1...`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒赛门铁克官方安全博客并借社交账号与搜索投毒引流

* **行为序列与强迫交互**：
  1. 2017 年 11 月中旬，安全研究员 `@noarfromspace` 在 Twitter 率先披露一起针对 macOS 的新型 `OSX.Proton` 传播行动：攻击者注册仿冒域名 `symantecblog[dot]com`，高仿复刻安全厂商赛门铁克（Symantec）官方安全博客的页面外观并镜像真实博客内容。
  2. 攻击者还在域名 WHOIS 注册信息中盗用赛门铁克真实公司地址（`350 Ellis Street, Mountain View, CA 94043, US`、`+1.6505278000`），仅注册邮箱暴露为 `connelcristopher@protonmail.com`；站点同时部署了由 Comodo（`COMODO RSA Domain Validation Secure Server CA`）签发而非赛门铁克自有 CA 签发的合法 SSL 证书，以混淆普通访客的浏览器地址栏判断。
  3. 攻击者在仿冒博客中发布虚构的突发威胁预警文章，谎称 2014 年曾出现过的 Mac 木马 `CoinThief` 爆发了全新变种，并借由 Twitter 虚假账号与疑似在前期 Proton 感染中被盗号的真实账号矩阵转发该文章链接，同时结合搜索投毒（如 `lmgtfy.com/?q=cointhief+m...`）将恐慌用户引流至仿冒博客。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（仿冒博客疫情预警）】**
> * 仿冒赛门铁克安全博客文章宣称市场上发现了老牌恶意软件 `CoinThief` 的全新变种（经安全研究人员核实，该“新变种”完全系攻击者捏造）。

![阶段 1 实景（报告原图）：安全研究员 @noarfromspace 在 Twitter 披露仿冒赛门铁克博客链接扩散及搜索投毒的调查推文](../../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-49e8122bed_3ea10ebd.png)

![阶段 1 实景（报告原图）：假冒域名 symantecblog.com 伪造赛门铁克地址但暴露 ProtonMail 注册邮箱的 WHOIS 记录](../../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-49e8122bed_2e1d451e.png)

![阶段 1 实景（报告原图）：www.symantecblog.com 使用由 Comodo CA 签发而非赛门铁克自有 CA 签发的 PositiveSSL 证书详情](../../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-49e8122bed_c8ddb832.png)

#### 阶段 2：诱导下载并运行携带有效 Apple 开发者签名的虚构“专杀工具”

* **行为序列与强迫交互**：
  1. 仿冒博客文章在渲染木马威胁后，向读者强力推荐下载并运行一款名为 `Symantec Malware Detector` 的检测清除工具以排查自身 Mac 是否中招（实际上赛门铁克从未推出过该软件）。
  2. 攻击者使用登记在 `Sverre Huseby` 名下、Team Identifier 为 `E224M7K47W` 的 Apple 开发者证书对该恶意释放器 `Symantec Malware Detector.app` 进行代码签名，使其能够顺利绕过 macOS 的 Gatekeeper 未签名拦截。
  3. 受害者从假网站下载该应用（通常位于 `Downloads` 或 `Applications` 目录）并双击启动后，程序展示一个带有赛门铁克 Logo 的极简窗口，窗口内提供 `"Check"` 按钮诱导点击自查（若用户在此步骤直接退出程序，木马尚未完成落地安装）。
* **真实诱骗原话 / 界面文案**：

> **【虚构专杀工具界面按钮文案】**
> * `"Symantec Malware Detector"`（仿冒博客所推荐的虚构赛门铁克恶意软件检测程序名称）
> * `"Check"`（假专杀工具主窗口中诱导用户点击启动查杀的按钮）

#### 阶段 3：伪造系统级管理员密码框直接套取明文密码并展示虚假扫描进度

* **行为序列与强迫交互**：
  1. 受害者点击 `"Check"` 按钮后，应用立即弹出一个高度仿真的管理员密码认证请求框，诱使受害者误以为这是 macOS 常见的系统授权弹窗并输入本机开机/管理员密码。
  2. 与合法的 macOS 系统授权弹窗不同，该高仿伪造弹窗会直接将用户输入的管理员密码以明文形式交给恶意软件本身捕获。
  3. 受害者输入密码提交后，应用界面会显示一个看似正在扫描电脑的进度条稳住用户，而在后台已静默完成 `OSX.Proton` 主体木马的植入。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（虚假扫描状态）】**
> * 受害者输入管理员密码后，程序界面展示进度条并声称正在对计算机进行安全扫描。

#### 阶段 4：篡改 sudoers 降级提权并全量窃取钥匙串、1Password 与 GPG 凭据

* **行为序列与强迫交互**：
  1. 安装完成后，`OSX.Proton` 将受害者明文管理员密码及多类个人身份信息（PII，包括时间戳、用户名、主机名、系统版本、语言区域等）记录至隐藏文件并准备外传。
  2. 木马将恶意可执行文件落盘于 `/Library/.random/`，创建启动代理 `/Library/LaunchAgents/com.apple.xpcd.plist` 确保持久化常驻，并在 `/Library/.cachedir/` 中缓存待外传的窃密数据。
  3. 木马向 `/private/etc/sudoers` 文件末尾追加 `Defaults !tty_tickets` 配置规则以削弱终端 `sudo` 凭证隔离。
  4. 随后木马打包窃取并外传系统钥匙串（Keychain）文件、浏览器自动填充数据、1Password 密码库（vaults）以及 GPG 密码；由于攻击者已在阶段 3 骗取用户明文开机密码，即使钥匙串文件本身受密码保护，攻击者也可直接解密提取其中存储的所有网站密码与信用卡等敏感数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **代码签名核验与证书吊销特征**：
  * 恶意释放器签名为 `Sverre Huseby`，Team Identifier 为 `E224M7K47W`（随后已被 Apple 吊销以阻断后续新感染，但对已感染主机无效）。报告给出核验命令：
```bash
codesign -dvvv "path/to/Symantec Malware Detector.app"
```
* **持久化与隐藏目录落盘路径**：
```text
/Library/LaunchAgents/com.apple.xpcd.plist
/Library/.cachedir/
/Library/.random/
```
  * 其中 `.random` 存放 `OSX.Proton` 恶意可执行文件，`com.apple.xpcd.plist` 负责维持其持续运行，`.cachedir` 存放已收集或待外传的敏感数据。
* **Sudoers 提权配置篡改**：在 `/private/etc/sudoers` 末尾写入以下规则：
```text
Defaults !tty_tickets
```
* **明文凭证窃取日志格式样本**（Malwarebytes 实测捕获的隐藏文件记录片段）：
```text
[...]

2017-11-19T20:29:19.801Z

*********

test

test

test%E2%80%99s Mac

testpw

10.12.6

en_US

 [...]
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [OSX.Proton Spreading Through Fake Symantec Blog Promoting Fake Malware Detector](https://www.malwarebytes.com/blog/news/2017/11/osx-proton-spreading-through-fake-symantec-blog)

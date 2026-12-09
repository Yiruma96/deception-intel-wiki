# [事件] Storm-2561搜索投毒伪造Fortinet FortiClient下载站与伪装登录框窃取凭据案

* **攻击类型**：搜索引擎投毒（SEO Poisoning）+ 假冒企业 VPN 客户端木马（Trojanized VPN Client）+ 高仿图形登录框凭据窃取（Credential Phishing）与 DLL 侧载（DLL Side-Loading / Hyrax 窃密木马）
* **活跃时间与地区**：Storm-2561 自 2025 年 5 月起持续活跃；本轮针对企业 VPN 客户端的凭证窃取活动由 Microsoft Defender Experts 于 2026 年 1 月中旬发现，微软于 2026 年 3 月 12 日正式披露 · 全球范围（仿冒域名涵盖美国、加拿大、英国、德国、法国、意大利、西班牙、荷兰、挪威等多国顶级域） · 目标为主动搜索企业 VPN 软件的办公与运维人员（原文未披露具体受损机构数量或经济损失金额）
* **涉事软件与样本**：伪装品牌涵盖 Fortinet FortiClient（含 macOS 版仿冒）、Ivanti / Pulse Secure（`Pulse.exe`、`PulseSecureService.exe`）、Cisco Secure Client、Palo Alto GlobalProtect（`GlobalProtect-VPN.exe`）、Sophos Connect（`Sophos-Connect-Client.exe`）、SonicWall NetExtender、Check Point VPN、WatchGuard VPN；恶意家族为 `Trojan:Win32/Malgent` 与 `TrojanSpy:Win64/Hyrax`（由 `dwmapi.dll` 内存加载 `inspector.dll`）；滥用数字签名证书 `"Taiyuan Lihua Near Information Technology Co., Ltd."`（微软报告称已被吊销）；初始访问仿冒域名包括 `vpn-fortinet[.]com`、`ivanti-vpn[.]org`（直接关联 GitHub ZIP 分发）、`checkpoint-vpn[.]com`、`cisco-secure-client[.]es`、`forticlient-for-mac[.]com`、`forticlient-vpn[.]de`、`forticlient-vpn[.]fr`、`forticlient-vpn[.]it`、`forticlient[.]ca`、`forticlient.co[.]uk`、`forticlient[.]no`、`fortinet-vpn[.]com`、`ivanti-secure-access[.]de`、`ivanti-pulsesecure[.]com`、`sonicwall-netextender[.]nl`、`sophos-connect[.]org`、`watchguard-vpn[.]com`；分发链接 `hxxps://github[.]com/latestver/vpn/releases/download/vpn-client2/VPN-CLIENT.zip`（已下线）；C2 基础设施为 `194.76.226[.]93:8080`（HTTP POST 路径 `/iost/income_shit`）、`vpn-connection[.]pro`、`myconnection[.]pro`；关键样本 SHA-256：`VPN-Client.zip`（`57a50a1c04254df3db638e75a64d5dd3b0d6a460829192277e252dc0c157a62f`）、`VPN-Client.msi`（`862f004679d3b142d9d2c729e78df716aeeda0c7a87a11324742a5a8eda9b557`）、`dwmapi.dll`（`6c9ab17a4aff2cdf408815ec120718f19f1a31c13fc5889167065d448a40dfe6`）、`inspector.dll`（`6129d717e4e3a6fb4681463e421a5603b640bc6173fb7ba45a41a881c79415ca`）、`Pulse.exe`（`44906752f500b61d436411a121cab8d88edf614e1140a2d01474bd587a8d7ba8`）、`Sophos-Connect-Client.exe`（`85c4837e3337165d24c6690ca63a3274dfaaa03b2ddaca7f1d18b3b169c6aac1`）、`GlobalProtect-VPN.exe`（`98f21b8fa426fc79aa82e28669faac9a9c7fce9b49d75bbec7b60167e21963c9`）、`VPN-Client.exe`（`cfa4781ebfa5a8d68b233efb723dbde434ca70b2f76ff28127ecf13753bfe011`）、`vpn.exe`（`26db3fd959f12a61d19d102c1a0fb5ee7ae3661fa2b301135cdb686298989179`）、`WiredAccessMethod.dll`（`eb8b81277c80eeb3c094d0a168533b07366e759a8671af8bfbe12d8bc87650c9`）、`PulseSecureService.exe`（`8ebe082a4b52ad737f7ed33ccc61024c9f020fd085c7985e9c90dc2008a15adc`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：SEO 排名投毒与高仿 VPN 官方下载站引流

* **行为序列与强迫交互**：
  1. **劫持企业软件检索词**：Storm-2561 针对企业办公与运维人员常用的搜索词（如 `"Pulse VPN download"` 或 `"Pulse Secure client"`）实施搜索引擎优化（SEO）投毒，将攻击者控制的仿冒站点推升至搜索结果前列，利用用户安装远程办公接入软件的紧迫感以及对搜索引擎排名的隐性信任完成引流。
  2. **多品牌、多国别高仿站矩阵**：用户点击搜索结果后，被引导至像素级模仿正版厂商官网的钓鱼下载站（如高仿 Fortinet 的 `vpn-fortinet[.]com` 与高仿 Ivanti 的 `ivanti-vpn[.]org`，关联域名还覆盖 Cisco、Sophos、SonicWall、Check Point、WatchGuard 等多家企业 VPN 厂商）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒网站高度复制了 Fortinet、Ivanti/Pulse Secure 等可信 VPN 厂商的官方视觉设计与品牌元素，引导正在寻找企业 VPN 客户端的用户点击页面上的 `"Download"`（下载）按钮。

#### 阶段 2：借 GitHub 托管与有效代码签名诱导运行侧载安装包

* **行为序列与强迫交互**：
  1. **跳转高信誉代码托管平台下载 ZIP**：用户在 `vpn-fortinet[.]com` 或 `ivanti-vpn[.]org` 点击下载按钮后，页面脚本将请求跳转至托管在 GitHub 仓库的恶意压缩包链接 `hxxps://github[.]com/latestver/vpn/releases/download/vpn-client2/VPN-CLIENT.zip`，借助 GitHub 的正常平台声誉绕过网关与终端安全拦截。
  2. **滥用合法数字签名运行 MSI**：用户解压并双击运行伪装为正版 Pulse Secure 安装包的 `VPN-Client.msi`。该 MSI 安装包及所释放的恶意组件均使用 `"Taiyuan Lihua Near Information Technology Co., Ltd."` 的有效数字证书签名，从而绕过 Windows 对未签名可执行文件的默认警示，并在一定程度上规避依赖签名信任的应用白名单策略。
  3. **伪装目录释放与持久化写入**：MSI 安装程序将恶意可执行文件 `Pulse.exe` 与恶意动态链接库 `dwmapi.dll`、`inspector.dll` 写入高度贴近正版软件的目录 `%CommonFiles%\Pulse Secure`（即 `Program Files (x86)\Common Files\Pulse Secure` 及其 `\JUNS\`、`\JAMUI\` 子目录），同时在 Windows 注册表 `RunOnce` / `Run` 键值中添加 `Pulse.exe` 自启动项以维持系统重启后的持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装向导界面中的具体提示文字，欺骗性主要来自正版厂商界面外观与有效代码签名背书。

#### 阶段 3：弹出高仿 VPN 图形登录框诱导输入接入凭据

* **行为序列与强迫交互**：
  1. **展示仿冒图形登录界面**：安装完成后恶意程序 `Pulse.exe` 启动运行，在用户桌面弹出一个高度模仿正版 Pulse Secure 客户端的图形用户界面（GUI）登录窗口，诱导受害者输入企业 VPN 连接 URI、账号与口令。
  2. **后台侧载触发内存木马**：与此同时，`Pulse.exe` 侧载同目录下的恶意 `dwmapi.dll`；`dwmapi.dll` 作为内存加载器释放并执行内嵌 Shellcode，进而加载启动 `inspector.dll`（即 `Hyrax` 窃密木马变体）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 伪装的 VPN 客户端向受害者呈现与正版客户端高度一致的图形化登录对话框，提示并诱导其输入 VPN 接入认证凭据以建立连接。

#### 阶段 4：窃取凭据与本地配置外传，并弹假报错跳转官网掩盖异常

* **行为序列与强迫交互**：
  1. **截获输入凭据并读取本地历史配置**：用户在伪造登录框中提交账号口令后，假客户端并不真正建立 VPN 连接，而是立即截取用户输入；同时 `inspector.dll`（Hyrax）主动读取受害者主机上已存储的本地 VPN 配置档案 `C:\ProgramData\Pulse Secure\ConnectionStore\connectionstore.dat`（亦记作 `connstore.dat`）。
  2. **HTTP POST 外传至 C2**：收集到的 VPN 连接 URI、用户输入的账号密码及本地配置文件内容被打包，通过 HTTP POST 请求发送至攻击者控制的 C2 服务器 `194.76.226[.]93:8080` 的 `/iost/income_shit` 路径（另有关联 C2 域名 `vpn-connection[.]pro` 与 `myconnection[.]pro`）。
  3. **弹假安装失败提示并导流官网（防怀疑掩护）**：为避免受害者因连不上 VPN 而起疑或报修，恶意程序在窃密完成后向用户弹出一条逼真的“安装失败”错误消息，给出指引要求其前往官方渠道下载安装正版 Pulse VPN 客户端，部分实例甚至直接自动打开浏览器跳转至合法 VPN 厂商官网。当受害者随后安装正版软件并顺利连通内网后，往往会将最初的失败归咎于偶发技术问题，从而完全掩盖凭据已失窃的事实。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 窃取凭据后，恶意客户端向用户弹出具有高度说服力的安装失败错误提示，并指引用户前往官方来源下载合法的 Pulse VPN 客户端（部分实例中直接代为在浏览器打开正版网站）。

![阶段 4 实景（报告原图）：Microsoft Security Blog 披露的 Storm-2561 全链路攻击流程示意图（SEO 投毒跳转→下载恶意文件并写入 Pulse Secure 伪装目录→写入自启动键→Pulse.exe 侧载 inspector.dll 读取 connectionstore.dat→通过 HTTP POST 向 C2 路径 /iost/income_shit 回传凭据）](../../assets/report_screenshots/p2_cred/www-microsoft-com-c9e38894ba_d041ba3b.png)

---

### 真实样本静态逆向与代码对抗特征

* **伪装下载链路与载荷托管**：
  * 仿冒网站 `vpn-fortinet[.]com` 的前端下载脚本将用户下载点击直接指向 GitHub Releases 托管的 `VPN-CLIENT.zip`（`hxxps://github[.]com/latestver/vpn/releases/download/vpn-client2/VPN-CLIENT.zip`），压缩包内嵌 `VPN-Client.msi`。
* **代码签名滥用与白名单规避**：
  * `VPN-Client.msi`、`dwmapi.dll`、`Pulse.exe`、`Sophos-Connect-Client.exe`、`GlobalProtect-VPN.exe`、`VPN-Client.exe`、`vpn.exe`、`WiredAccessMethod.dll` 及 `PulseSecureService.exe` 等恶意组件均携带由 `"Taiyuan Lihua Near Information Technology Co., Ltd."` 签发的有效数字签名（现已吊销），借此绕过系统对未签名二进制文件的拦截。
* **DLL 侧载链与持久化机制**：
  * 安装目录高度仿冒正版路径 `%CommonFiles%\Pulse Secure`（`Program Files (x86)\Common Files\Pulse Secure`，涉及 `\JUNS\` 与 `\JAMUI\` 子路径），通过注册表 `RunOnce` / `Run` 键实现 `Pulse.exe` 开机自启。
  * `Pulse.exe` 加载恶意 `dwmapi.dll`，后者经由内嵌 Shellcode 在内存中解包并拉起 Hyrax 窃密组件 `inspector.dll`。
* **目标凭据读取与 C2 通信路径**：
  * `inspector.dll` 定向读取本地配置 `C:\ProgramData\Pulse Secure\ConnectionStore\connectionstore.dat`（`connstore.dat`），连同伪造 GUI 登录框采集的 URI 与账密，通过 HTTP POST 发往 `194.76.226[.]93:8080/iost/income_shit`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Storm-2561 uses SEO poisoning to distribute fake VPN clients for credential theft - Microsoft Security](https://www.microsoft.com/en-us/security/blog/2026/03/12/storm-2561-uses-seo-poisoning-to-distribute-fake-vpn-clients-for-credential-theft)

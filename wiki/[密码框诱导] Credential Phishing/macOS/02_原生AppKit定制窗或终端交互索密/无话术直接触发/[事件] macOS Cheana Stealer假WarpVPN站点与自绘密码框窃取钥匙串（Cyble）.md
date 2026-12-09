# [事件] macOS Cheana Stealer假WarpVPN站点与自绘密码框窃取钥匙串（Cyble）

* **攻击类型**：品牌仿冒钓鱼下载与命令行诱导执行（社工频道引流 + 仿冒系统密码框凭据窃取 + 跨平台信息窃密）
* **活跃时间与地区**：关联 Telegram 频道自 2018-06-01 活跃 · 2021-03-08 起简介嵌入钓鱼域名（疑于 2021 年易主运营） · 2024-08-21 钓鱼域名最近一次更换注册商 · 2024-08-22 Cyble 公开披露 · 关联频道拥有逾 54,000 名订阅者（实拍截图显示 54,233 名），波及全球 Windows、Linux（Ubuntu）与 macOS 的 VPN 用户
* **涉事软件与样本**：恶意家族 `Cheana Stealer`；仿冒目标 `WarpVPN` / Cloudflare Warp；钓鱼域名 `warpvpn[.]net`；引流 Telegram 频道 `DrProxy.me | WarpVPN.net | DR Proxy Channel`（`@DigitalResistanceProxyChannel`、`@DigitalResistanceProxyBot`）；C2 服务器 `ganache[.]live`（数据上传接口 `hxxps://ganache[.]live/api/v1/attachment`）；伪装 Python 模块 `hclockify-win`（仿冒 `clockify`）；已披露样本 SHA-256：
  * `install.sh`（macOS 恶意脚本）：`48964c11fcbefd6508164239866c94b55ca2798e9745671c37447ad0a6f3e1c4`
  * `install-linux.sh`（Linux 恶意脚本）：`70f08497d7a9e6a8e5f2dd3683a20563d20668e1c78df636ff1e36a014c9d493`
  * `install.bat`（Windows 批处理脚本）：`acf807def82c4b56752a9fa9b081dbb37ba9cc9f6e1c522568ff502b6b49b6db`
  * `Warpvpn.zip`：`ba8058b704a55e50c24383a765fd74b38d7dbbf8546c4f179266c265403174b8`
  * `main.zip`：`d3ece8616d0dd8244666af574cc2475d947180ed240f49b1a6e61443a896f65d`
  * `main.py`：`3ef838502663c167f5c502585e810ffae3e03152b3f82544b813389c19a33dce`
  * `fflg.py`：`ac4aeab3952f6ca960cbd48c3123f09a68f50818f9bdf35c9d811570893fa102`
  * `helperwd.py`：`6a68e95ae67aa8c61bd74ecf5f57f98fbdc0bbe0489ae71b7c8732edf49ac3a9`
  * `utils.py`：`c044b1a36249f6fe7219e6c48270d9927bf359110ff3583129dcbdff809f2d2d`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：长期养号积累信任与 Telegram 频道引流

* **行为序列与强迫交互**：
  1. 涉案 Telegram 频道 `Digital Resistance Proxy Platform` 自 2018 年 6 月起运营，早期提供免费代理与 VPN 服务并积累超过 5.4 万名订阅者。
  2. 2021 年 3 月起频道疑更换运营者（发帖风格由俄语母语变为机翻文本，且头像改为盗用俄语博主照片），并在频道简介中植入仿冒域名 `WarpVPN.net`，借既有的社群信任将寻求免费 VPN 的用户引流至钓鱼站点。
* **真实诱骗原话 / 界面文案**：

> **【Telegram 频道标题与简介引流文案】**
> * `"DrProxy.me | WarpVPN.net | DR Proxy Channel"`
> * `"Digital Resistance Proxy Platform"`（数字抵抗代理平台）
> * `"DR Proxy for all."`（面向所有人的 DR 代理。）

![阶段 1 实景（报告原图）：拥有 54,233 名订阅者的 Telegram 频道简介中嵌入 WarpVPN.net 引流链接](../../../../assets/report_screenshots/p1_perm/cyble-com-c6e11b728d_4388e7f9.png)

![阶段 1 实景（报告原图）：Telegram 频道自 2018 年创建至 2021 年 3 月简介变更并嵌入 WarpVPN.net 的时间线](../../../../assets/report_screenshots/p1_perm/cyble-com-c6e11b728d_90495ed5.png)

#### 阶段 2：仿冒 WarpVPN 落地页诱导复制执行安装命令

* **行为序列与强迫交互**：
  1. 受害者访问仿冒网站 `warpvpn[.]net`，页面提供 `Windows 10/11`、`MacOS` 与 `Ubuntu` 三个操作系统选项卡，并标榜免费且更安全的上网服务。
  2. 落地页不提供常规签名安装包，而是引导用户点击复制按钮、将平台专属命令行粘贴到本地终端执行（macOS 端拉取并运行 `install.sh`，Linux 端运行 `install-linux.sh`，Windows 端通过 PowerShell 拉取运行 `install.bat`）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 WarpVPN 钓鱼官网核心宣传与安装引导文案】**
> * `"WARPVPN"` / `"The free app that makes your Internet safer."`（免费应用，让你的互联网更安全。）
> * `"Quick install by copy the command for your Windows, paste it in your Command Prompt, and start using WarpVPN!"`（快速安装：复制适用于 Windows 的命令并粘贴到命令提示符中，即可开始使用 WarpVPN！）

![阶段 2 实景（报告原图）：仿冒 WarpVPN.net 钓鱼站点展示多平台选项卡与一键复制命令安装引导界面](../../../../assets/report_screenshots/p1_perm/cyble-com-c6e11b728d_915a20cf.png)

#### 阶段 3：macOS 端仿冒系统密码框循环套取登录凭据

* **行为序列与强迫交互**：
  1. 受害者在 macOS 终端运行下载的 `install.sh` 后，脚本弹出仿冒新应用安装场景的标准系统凭据对话框，诱导用户输入 macOS 登录密码。
  2. 脚本调用系统目录服务认证命令（`dscl`）校验输入密码是否有效；若校验失败则循环反复弹窗要求重输，直至获取正确的系统登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意脚本模仿 macOS 安装新软件时常见的系统授权提示要求输入登录密码，并在后台窃密期间展示伪造的“正在安装/处理中（in-progress）”进度提示以稳住用户。

#### 阶段 4：批量窃取钥匙串、钱包与密钥并安装正版应用障眼

* **行为序列与强迫交互**：
  1. 校验通过后，macOS 端脚本集中打包 `/Library/Keychains` 钥匙串数据、已获系统密码、`~/.ssh` 私钥、浏览器登录数据与 Cookie，以及多款独立加密货币钱包（Bitcoin、Monero、Electrum、Exodus、DashCore、Guarda 等）与浏览器钱包扩展数据。
  2. 窃得文件按数据类型分类压缩为 ZIP 归档，经 HTTPS 443 端口上传至 C2 服务器 `ganache[.]live/api/v1/attachment`，供攻击者通过 Django REST Framework 后台检索利用。
  3. 窃密与回传完成后，脚本主动下载并安装正版 Cloudflare Warp 客户端作为诱饵掩饰，降低受害者察觉异常的概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨平台差异化载荷架构**：
  * **macOS (`install.sh`)**：通过仿冒安装密码弹窗结合 `dscl` 本地校验循环套取正确密码，定向打包系统钥匙串、SSH 私钥、浏览器凭据与 6 类以上加密货币钱包，完成后静默安装正版 Cloudflare Warp 掩人耳目。
  * **Linux (`install-linux.sh`)**：通过 `~/.config/warpvpn` 维护受害者唯一标识（缺失时向 C2 注册获取），采集浏览器 `Login Data`、Cookie、加密钱包及 `~/.ssh` 密钥。
  * **Windows (`install.bat` + `hclockify-win`)**：自动检查并拉取嵌入式 Python 环境与虚拟环境，下载伪装成 `clockify` 的恶意包 `hclockify-win`；其中 `ganache.helperwd` 扫描 Chrome/Brave/Opera/Edge 与 Firefox 钱包扩展及本地加密钱包并解密 Chromium 凭据，`ganache.fflg` 调用 Firefox NSS 库提取历史登录数据，末尾同样跳转至安装正版 Cloudflare 客户端的诱饵分支。
* **隐蔽外传与后台管理**：全平台均按数据类型分包压缩为 ZIP，统一经标准 HTTPS（TCP 443）上传至 `ganache[.]live` 的 REST 接口，后端采用 Django REST Framework 实现窃密数据的结构化管理。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cyble (2024-08-22) — New Cheana Stealer Targets VPN Users Across Multiple Operating Systems](https://cyble.com/blog/new-cheana-stealer-targets-vpn-user)

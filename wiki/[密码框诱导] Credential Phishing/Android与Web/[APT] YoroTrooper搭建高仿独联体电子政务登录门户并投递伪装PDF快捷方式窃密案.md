# [APT] YoroTrooper搭建高仿独联体电子政务登录门户并投递伪装PDF快捷方式窃密案

* **攻击类型**：APT 鱼叉式网络钓鱼（高仿电子政务与企业邮箱登录门户凭证收割 + 伪装公文/压缩包内 LNK 快捷方式、VHDX 镜像与独立下载器木马双轨窃密）
* **活跃时间与地区**：2022 年 6 月 – 2023 年 9 月（分别于 2023 年 3 月与 10 月由 Cisco Talos 披露演进细节） · 重点打击独联体（CIS）国家（阿塞拜疆、塔吉克斯坦、吉尔吉斯斯坦、乌兹别克斯坦、白俄罗斯、俄罗斯及哈萨克斯坦反腐败局），并波及土耳其政府部门、欧洲多国使领馆（含阿塞拜疆与土库曼斯坦驻欧使馆）、欧盟关键医疗卫生机构与世界知识产权组织（WIPO）；Talos 高置信度评估操作员位于**哈萨克斯坦**，但刻意借助阿塞拜疆 VPN 出口节点与语种伪装将攻击溯源导向**阿塞拜疆** · 至少获取 **1 个欧盟关键医疗卫生机构**暴露系统账号与 **1 个 WIPO** 账号凭据；2023 年 6 月从一名塔吉克斯坦政府人事福利相关人员处窃取 **165 MB** 政府证书与宣誓书文件；2023 年 5–7 月侵入并控制 **3 个**塔吉克斯坦和吉尔吉斯斯坦国有网站（`tpp[.]tj`、`akn[.]tj`、`kyrgyzkomur[.]gov[.]kg`）托管载荷；2023 年 8 月成功入侵**乌兹别克斯坦能源部高级官员**并窃取吉尔吉斯斯坦交通与道路部用户浏览器凭据
* **涉事软件与样本**：
  * **高仿登录门户与欺骗域名**：
    * 吉尔吉斯斯坦：`mail[.]mfa[.]gov[.]kg[.]openingfile[.]net`（仿外交部 `mfa[.]gov[.]kg`）、`akipress[.]news`（仿 `akipress[.]com`）
    * 欧盟与土耳其：`maileecommission[.]inro[.]link`（仿欧盟委员会 `commission[.]europa[.]eu`）、`sts[.]mfa[.]gov[.]tr[.]mypolicy[.]top`（仿土耳其外交部 `mfa[.]gov[.]tr`）
    * 塔吉克斯坦与哈萨克斯坦：`industry[.]tj[.]mypolicy[.]top`（仿塔工业与新技术部 `industry[.]tj`）、`mail[.]antikor[.]gov[.]kz[.]openingfile[.]net`（仿哈反腐败局 `antikor[.]gov[.]kz`）
    * 阿塞拜疆及 Mail.ru 仿冒系：`mail[.]mfa[.]az-link[.]email`、`mail[.]asco[.]az-link[.]email`、`mail[.]economy[.]qov[.]az-link[.]email`、`mail[.]gov[.]az-link[.]email`、`true[.]az-link[.]email`、`e[.]mail[.]az-link[.]email`、`redirect[.]az-link[.]email`、`auth[.]mail-ru[.]link`
    * 白俄罗斯与俄罗斯：`belaes[.]by[.]authentication[.]becloud[.]cc` / `mail[.]belaes[.]by[.]authentication[.]becloud[.]cc`（Astravets 核电站）、`belstat[.]gov[.]by[.]attachment-posts[.]cc`、`minsk[.]gov[.]by[.]attachment-posts[.]cc`、`mail[.]hse[.]ru[.]attachment-posts[.]cc`、`rnail[.]mintrans[.]gov[.]ru[.]inro[.]link`、`rnail[.]iterrf[.]ru[.]inro[.]link`、`account[.]nail[.]ru[.]inro[.]link`、`rnail[.]rnid[.]ru[.]inro[.]link`
    * 攻击者 VPS 本地留存克隆登录模板：`mail[.]ady[.]az[.]logiin[.]email/index[.]html`、`remote[.]mfa[.]gov[.]az/logon[.]html`、`ru[.]auth[.]logiin[.]email/public/security/index[.]html`、`sample_mailru_trap.html`、`AZ mail box - Copy.html`、`mail[.]socar[.]az[.]logiin[.]email/owa/auth/logon[.]html`、`mfa send box/mfaRC[.]html`、`beeline_send1 - Copy.html`、`mincom-caa[.]html`、`RoundtoMail[.]ru[.]html`、`mail[.]mincom[.]gov-az[.]site/owa/auth/logon[.]html`
  * **被入侵合法托管站点**：`tpp[.]tj`（塔吉克斯坦工商会）、`akn[.]tj`（塔吉克斯坦总统府禁毒署）、`kyrgyzkomur[.]gov[.]kg`（吉尔吉斯斯坦国有煤炭企业）
  * **恶意家族**：商用/公开家族 AveMaria / Warzone RAT、LodaRAT、Meterpreter、Stink Stealer（v2.1.1，Nuitka 打包）；自研家族 Python 定制 RAT、Lazagne 拼接定制 Chrome 窃密脚本、PowerShell 移植版 RAT（2023 年 2 月起）、GoLang 移植版 RAT（2023 年 9 月）、Rust 反向 Shell（2023 年 9 月）、C 语言定制键盘记录器、13 行代码 6 MB PyInstaller 独立下载器（2023 年 7 月）
  * **运维资产与 C2 基础设施**：运维邮箱 `anadozz[at]tuta[.]io`（经 `darkstore[.]su` 购买 2022–2025 年 NordVPN 订阅）、`n.ayyubov[at]mail[.]ru`、`danyjackson120293[at]proton[.]me`；VPS 提供商 `netx[.]hosting`（\$16/月）；加密货币兑换 `alfachange[.]com`（KZT 兑换 BTC）；C2 IP `168[.]100[.]8[.]21`、`168[.]100[.]8[.]36`、`168[.]100[.]8[.]242`、`206[.]166[.]251[.]146`、`46[.]161[.]27[.]151`、`46[.]161[.]40[.]164` 及 Telegram Bot API 通道
  * **SHA-256 样本哈希（2023 年 10 月报告披露）**：
    * Archives：`8131bd594aff4f4e233ac802799df3422f423dc28e96646a09a2656563c4ad7c`、`a3b1c3faa287f6ba2f307af954bb2503b787ae2cd59ec65e0bdd7a0595ea8c7e`
    * LNKs：`ed8c04a3e2d95d5ad8e2327a56d221715f06ed84eb9dc44ff86acff4076629d7`
    * HTAs：`9b81c5811ef3742cd4f45b6c3ba1ace70a0ce661acc42d974beaeddf307dd53d`、`b6a5d6696cbb1690f75b0d9a42df8cefd444cfd3749be474535948a70ff2efd2`、`f55b41ca475f411af10eaf082754c6e8b7a648da4fa72c23cbfea9fa13a91d88`、`e0c7479e36b20cd7c3ca85966968b258b1148eb645a544230062ec5dff563258`
    * JS：`ab6a8718dffbe48fd8b3a74f4bcb241cde281acf9e378b0c2370a040e4d827da`、`a5d8924f7f285f907e7e394635f31564a371dd58fad8fc621bacd5a55ca5929b`、`e95e64e7ba4ef18df0282df15fc97cc76ba57ea250a0df51469337f561cc67d3`、`832d58d9e067730a5705c8c307fd51c044d9697911043be9564593e05216e82a`、`da75326cfebcca12c01e4a51ef77547465e03316c5f6fbce901ddcfe6425b753`、`1e350b316cbc42917f10f6f12fa2a0b8ed2fa6b0159c36141bce18edb6ea7aa0`、`57d0336c0dbaf455229d2689bf82f9678eb519e017d40ba60a6d6b90f87321f8`、`30a969fa0492479b1c6ef6d23f8fcccf3d7af35b235d74cab2c0c2fc8c212ad4`
    * PS1：`5a6b089b1d2dd66948f24ed2d9464ce61942c19e98922dd77d36427f6cded634`、`a25db1457cf6b52be481929755dd9699ed8d009aa30295b2bf54710cb07a2f22`、`56fc680799999e38ce84c80e27788839f35ee817816de15b90aa39332fcc5aee`
    * EXE：`37c369f9a9cac898af2668b1287dea34c753119071a1c447b0bfecd171709340`、`93829ee93688a31f90572316ecb21702eab04886c8899c0a59deda3b2f96c4be`、`0a9908d8c4de050149883ca17625bbe97830ba61c3fe6b0ef704c65361027add`、`1828e2df0ad76ea503af7206447e40482669bb25624a60b0f77743cd70f819f6`、`941be28004afc2c7c8248a86b5857a35ab303beb33c704640852741b925558a1`、`8921c20539fc019a9127285ca43b35610f8ecb0151872cdd50acdaa12c23722d`、`b4eac90e866f5ad8af37b43f5e9459e59ee1e7e2cbb284703c0ef7b1a13ee723`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标基础设施测绘、伪装溯源与高仿门户部署

* **行为序列与强迫交互**：
  1. YoroTrooper 利用 Google、Shodan、Censys 与 Acunetix 漏洞扫描器搜寻独联体目标暴露的脆弱 PHP 服务及 CMS 开放目录，并在 2023 年 5 月至 7 月相继攻陷塔吉克斯坦工商会（`tpp[.]tj`）、塔吉克斯坦总统府禁毒署（`akn[.]tj`）与吉尔吉斯斯坦国有煤炭企业（`kyrgyzkomur[.]gov[.]kg`）官网用于托管恶意载荷。
  2. 攻击者使用坚戈（KZT）经在线交易所兑换比特币租用匿名 VPS（如 `netx[.]hosting`）与购买 NordVPN，同时刻意通过阿塞拜疆 VPN 出口节点发起操作、收集随机阿塞拜疆人联系信息，并利用 Google 翻译将俄语钓鱼文案转为阿塞拜疆语以伪造攻击起源地；同时按目标机构注册大量带真实政务域名前缀的超长子域或视觉混淆域名（如 `rnail[.]mintrans[.]gov[.]ru[.]inro[.]link` 中以 `rn` 冒充 `m`），并事先在攻击服务器桌面目录备妥各国部委、国企与邮箱服务的高仿登录页 HTML 模板。

![阶段 1 实景（报告原图）：Cisco Talos 绘制的 YoroTrooper 威胁组织画像，汇总活跃起始时间（2022 年）、目标域与载荷家族](../../assets/report_screenshots/p2_cred/blog-talosintelligence-c-f984315dea_7b58a58a.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：鱼叉式钓鱼邮件投递（克隆门户链接与双文件公文压缩包）

* **行为序列与强迫交互**：
  1. **凭证钓鱼分支**：向阿塞拜疆、吉尔吉斯斯坦、塔吉克斯坦、白俄罗斯、俄罗斯、土耳其及欧盟目标发送带有高仿 Webmail 或账号安全核验链接的鱼叉式钓鱼邮件，引导点击跳转至攻击者 VPS 上的对应国家专属登录页（如 `hxxps[://]e[.]mail[.]az-link[.]email/public/security/files/login[.]php?email=1`、`hxxps[://]mail[.]asco[.]az-link[.]email/Login[.]aspx`、`hxxps[://]auth[.]mail-ru[.]link/public_html/home/files/login[.]php?email=1`）。
  2. **恶意公文载荷分支**：向能源、外交及政府人员发送附带压缩包（`.rar` / `.zip`）、虚拟磁盘镜像（`.vhdx`）或独立可执行文件（2023 年 7 月起）的邮件，紧贴独联体地区外交与能源热点命名附件（如 `National_Development_Strategy.rar`、`Presidents_Strategy_2023.rar`、`Nota.rar`、`вложение.rar`），压缩包内通常捆绑“1 个恶意 `.lnk` 快捷方式 + 1 份真实或损坏的掩护 PDF 文档”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（钓鱼邮件与账号核验诱导）】**
> * Cisco Talos 披露：`"YoroTrooper regularly sends spearphishing messages to victims that direct to attacker-controlled pages designed to harvest the target's credentials."`（YoroTrooper 定期向受害者发送鱼叉式钓鱼消息，将其引导至由攻击者控制、专门用于收割目标凭据的页面。）
> * Talos 取证还发现操作员使用谷歌翻译将俄语起草的钓鱼文本转换为阿塞拜疆语，用于构造“账号核验（account verification）”诱饵消息，并针对乌兹别克斯坦、塔吉克斯坦与吉尔吉斯斯坦使用以下真实公文主题作诱饵：
>   * `"UZBEKHYDROENERGO"` 能源公司备忘录（乌兹别克斯坦，2023 年 1–2 月）
>   * `"Report from Government of Tajikistan"` 塔吉克斯坦政府报告（2023 年 1 月）
>   * IAEA 与 OECD NEA 联合出版物《铀：资源、生产与需求》（`"Uranium: Resources, Production and Demand"`，2023 年 6 月投向塔吉克斯坦外交部）
>   * 保加利亚与塔吉克斯坦运输协议备忘录（2023 年 7、9 月）
>   * 吉尔吉斯斯坦交通部通函（2023 年 8 月）
> * 通用/俄语诱饵压缩包文件名：`"National_Development_Strategy.rar"`、`"Presidents_Strategy_2023.rar"`、`"Nota.rar"`、`"вложение.rar"`（俄语：附件.rar）。

#### 阶段 3：端内克隆登录框输入凭据或资源管理器双击伪装快捷方式

* **行为序列与强迫交互**：
  1. **高仿电子政务登录框输入凭据**：受害者打开伪造的 OWA / Webmail / Mail.ru 克隆页面（如 `remote[.]mfa[.]gov[.]az/logon[.]html`、`mail[.]socar[.]az[.]logiin[.]email/owa/auth/logon[.]html`、`mail[.]mincom[.]gov-az[.]site/owa/auth/logon[.]html`），在“安全核验”语境下于表单密码框中输入公务邮箱用户名与密码。
  2. **资源管理器内诱使双击 LNK 或下载器**：受害者打开压缩包或挂载 VHDX 镜像后，在文件列表中看到伪装成 PDF 文档的 `.lnk` 快捷方式以及配对的掩护公文；一旦受害者双击执行，LNK 或独立 PyInstaller 包装程序立即通过 `mshta.exe` 拉取远程 HTA（或直接用 `curl` 下载载荷），同时从正规网站（如直接从 `kyrgyzkomur` 官网）下载并打开展示一份真实的 PDF 政务公文（早期曾使用损坏的 PDF 掩护），让受害者误以为文档已正常打开。
* **真实诱骗原话 / 界面文案**：原文未披露克隆登录界面逐字文案（其界面直接复刻目标部委 OWA/Webmail 原站登录表单）。

#### 阶段 4：跨语言恶意植入持久化、凭据/Cookie 盗取与 Telegram 通道回传

* **行为序列与强迫交互**：
  1. **凭据与浏览器数据收割**：在感染终端上部署定制 Chrome 窃密脚本（借鉴开源 Lazagne）或 Nuitka 打包的 **Stink Stealer 2.1.1**，多线程并发提取所有 Chromium 浏览器保存的密码、Cookie 与浏览历史、FileZilla 凭据、Discord 与 Telegram 认证会话 Cookie，同时截取屏幕画面、采集外网 IP、硬件型号与进程列表，并在启动文件夹创建名为 `"Windows Runner"` 的自启快捷方式。
  2. **远控驻留与机密外传**：早期部署 AveMaria/Warzone RAT、LodaRAT 与 Meterpreter；随后转为自主开发的 Python RAT（后依次移植至 PowerShell、GoLang 与 Rust）及 C 语言键盘记录器，通过硬编码的 **Telegram Bot** 频道实时接收操作员指令（如 `/run`）并将政务文件打包回传（如从塔吉克斯坦目标一次窃取 165 MB 政府人事证书与宣誓书文档）。收集的凭据与浏览器历史随后被用于横向移动或定制下一轮更精准的鱼叉诱饵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **多阶段脚本执行链演进（LNK → HTA → PowerShell / 独立 PyInstaller）**：
   * 2022 年 8–9 月通过 LNK 或 VHDX 直接调用 `curl` 下载 Python 反向 Shell 或 .NET 载荷；2023 年 1 月起演进为“压缩包内 LNK 调用 `mshta.exe` 执行远程 `.hta` → `.hta` 通过 PowerShell 并行拉取恶意 `.exe` 释放器与掩护 PDF 公文并展示”。
   * 2023 年 7 月出现替代整条 LNK/HTA 链的极简单文件下载器：仅 **13 行 Python 代码**经 PyInstaller 打包为约 6 MB 可执行文件，同步从攻击者服务器拉取 Python RAT 并从合法政府网站 `kyrgyzkomur` 下载显示真实公文掩护。
2. **自定义 Python / PowerShell / GoLang / Rust 远控特征**：
   * **Python RAT（PyInstaller / Nuitka 打包）**：因 Nuitka 异常打包方式反而在部分样本中直接泄露原始 Python 源码。内置俄语 Telegram 回传提示字符串 `"Сохраняю в {save_dir}"`（正在保存至 `{save_dir}`）与 `"Файл загружен!\nИмя"`（文件已上传！\n名称），并调用西里尔字符代码页 **CP866** 解码系统命令行输出，直接印证攻击者对俄语及西里尔终端环境的高度熟悉。
   * **多语言移植减容与规避**：2023 年 2 月起将数 MB 大小的打包 Python RAT 移植为仅数 KB 的原生 **PowerShell** 脚本直接由中央 HTA 调用；2023 年 9 月进一步出现监听 Telegram `/run` 指令的 **GoLang** 版本，以及通过 `cmd.exe /d /c <command_from_C2>` 执行交互式命令的 **Rust** 反向 Shell 样本。
3. **开源窃密组件复用与持久化配置**：
   * 部署的 **Stink Stealer 2.1.1** 为各浏览器/应用模块启用独立进程与多线程并发采集，暂存临时目录压缩后经 Telegram Bot 回传，且在用户启动项写入 `"Windows Runner"` 快捷方式实现重启自启。
   * 配套定制 C 语言键盘记录器，将实时击键记录持久化写入本地磁盘文件等待远控上传。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Talos uncovers espionage campaigns targeting CIS countries, embassies and EU health care agency - Cisco Talos](https://blog.talosintelligence.com/yorotrooper-espionage-campaign-cis-turkey-europe)
  * [Kazakhstan-associated YoroTrooper disguises origin of attacks as Azerbaijan - Cisco Talos](https://blog.talosintelligence.com/attributing-yorotrooper)

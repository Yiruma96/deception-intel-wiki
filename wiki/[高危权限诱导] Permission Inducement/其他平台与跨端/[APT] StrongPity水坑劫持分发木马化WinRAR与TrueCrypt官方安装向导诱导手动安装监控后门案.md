# [APT] StrongPity水坑劫持分发木马化WinRAR与TrueCrypt官方安装向导诱导手动安装监控后门案

* **攻击类型**：高危权限诱导 · 水坑攻击（Watering Hole）劫持官方授权分发页与软件聚合站，投毒木马化安装程序（Poisoned Installer）诱导用户手动完成安装与权限授予
* **活跃时间与地区**：2015 年 12 月至 2016 年 9 月（2015 年 12 月与 2016 年 1 月现身土耳其零星系统，2016 年 5 月下旬至 9 月集中爆发）；波及意大利、土耳其、比利时、阿尔及利亚、法国、摩洛哥、荷兰、加拿大、科特迪瓦、突尼斯等欧洲、北非及中东多国。卡巴斯基 KSN 遥测显示：2016 年 5 月 25 日至 6 月初约一周内，`winrar[.]it` 感染超 600 台系统，`winrar[.]be` 向 `ralrab[.]com` 重定向超 60 名访客；2016 年 7 月中旬至 9 月初，数十名访客从 `tamindir[.]com` 被重定向至 `true-crypt[.]com`；2016 年全年累计感染超 1,000 台系统（前五大受灾国依次为意大利、土耳其、比利时、阿尔及利亚、法国）。
* **涉事软件与样本**：
  * **攻击组织**：StrongPity APT
  * **伪装软件与涉事站点**：WinRAR（伪装官方分发与仿冒域名 `ralrab[.]com`，被篡改/劫持的欧洲本地认证分发站 `winrar[.]be`、`winrar[.]it`）；TrueCrypt（整站克隆自 SourceForge 原站的仿冒站点 `true-crypt[.]com`，引流来源聚合站 `tamindir[.]com/truecrypt/indir`、`gezginler[.]net/indir/truecrypt.html`）
  * **木马化安装程序路径/文件名**：
    * `hxxp://www.ralrab[.]com/rar/winrar-x64-531.exe`、`winrar-x64-531fr.exe`、`winrar-x64-531nl.exe`、`wrar531.exe`、`wrar531fr.exe`、`wrar531nl.exe`、`wrar53b5.exe`、`wrar531ar.exe`
    * `hxxps://www.winrar[.]it/prelievo/WinRAR-x64-531it.exe`、`WRar531it.exe`
    * `hxxp://www.true-crypt[.]com/download/TrueCrypt-Setup-7.1a.exe`、`hxxp://true-crypt[.]com/files/TrueCrypt-7.2.exe`
  * **释放组件与持久化文件**：`%temp%\procexp.exe`、`%temp%\sega\`、`nvvscv.exe`、`prst.cab`、`prst.dll`、`wndplyr.exe`、`wrlck.cab`、`wrlck.dll`
  * **数字签名特征**：释放器（Dropper）常使用异常伪造数字证书签名（且 `winrar[.]be`/`ralrab[.]com` 的 6 个观测样本未复用同一伪造证书）
  * **关联样本哈希**：原始报告未披露具体 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：水坑布防与分发入口劫持

* **行为序列与强迫交互**：
  1. StrongPity 锁定使用端到端加密与压缩工具（WinRAR AES-256 加密归档、TrueCrypt 全盘加密）的目标群体。
  2. 在比利时，攻击者入侵欧洲本地“认证分发商”网站 `winrar[.]be`，在法语与荷兰语下载页面正中植入指向仿冒域名 `ralrab[.]com`（仿冒正版 `rarlab[.]com`）的显眼蓝色“推荐下载”按钮，页面其余链接仍指向正版软件；自 2016 年 5 月 28 日起开始跳转。
  3. 在意大利，攻击者直接篡改本地认证分发站 `winrar[.]it`（自 2016 年 5 月 24 日起），使其下载链接直接托管并分发木马化 WinRAR 安装包。
  4. 针对土耳其等地区用户，攻击者将本地软件聚合分享站 `tamindir[.]com` 与 `gezginler[.]net` 的 TrueCrypt 跳转流量引流至完全克隆自正版页面的攻击者站点 `true-crypt[.]com`。
* **真实诱骗原话 / 界面文案**：

> **【被篡改官方分发页（winrar[.]be）植入推荐下载按钮文案】**
> * `"Dossier recommandé"`（推荐文件/安装包）
> * `"Winrar x86 English (32 bit)"`（页面正中蓝色推荐按钮文本，引导不确定系统位数的访客优先点击）

![阶段 1 实景（报告原图）：被入侵的比利时认证分发站 winrar.be 法语下载页，红框处为攻击者植入的蓝色“Dossier recommandé”推荐下载按钮，点击即跳转至仿冒域名 ralrab.com](../../assets/report_screenshots/p1_perm/securelist-com-62709e7338_fe0cf0c5.png)

#### 阶段 2：按地区与架构精准投递木马化安装程序

* **行为序列与强迫交互**：
  1. 目标用户检索并下载加密工具时，点击水坑页面中的“推荐下载”按钮或聚合站跳转链接，进入 `ralrab[.]com/rar/`、`winrar[.]it/prelievo/` 或 `true-crypt[.]com` 下载页面。
  2. 分发站点根据访客浏览器语言环境（法语 `fr`、荷兰语 `nl`、意大利语 `it`、阿拉伯语 `ar`）及处理器位数（32 位 `wrar531` 与 64 位 `winrar-x64-531`），匹配投递对应本地化版本的木马化 `.exe` 安装器，降低用户疑虑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段除页面文件目录外的额外弹窗对话话术。

![阶段 2 实景（报告原图）：仿冒域名 www.ralrab.com/rar/ 目录列表，托管多语言与多架构的木马化 WinRAR 安装包（winrar-x64-531.exe、wrar531fr.exe、wrar531nl.exe 等）](../../assets/report_screenshots/p1_perm/securelist-com-62709e7338_9fe5857d.png)

#### 阶段 3：本地运行伪造/异常签名安装向导与手工授权安装

* **行为序列与强迫交互**：
  1. 用户出于加密压缩或磁盘加密的明确刚需，在本地双击运行下载到的 `WinRAR` 或 `TrueCrypt` 可执行安装程序。
  2. 释放器通常携带异常伪造的数字证书，引导用户在桌面安装向导中点击确认并放行本地安装权限；安装器同步在后台静默安装正版 WinRAR，以此掩盖恶意组件落地过程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体本地安装向导截图及文字话术。

#### 阶段 4：合法工具掩护下的持久化驻留与加密通信软件定向窃密

* **行为序列与强迫交互**：
  1. 安装完成后，受害者可正常使用正版 WinRAR 或 TrueCrypt，难以察觉异常。
  2. 与此同时，StrongPity 释放的多个恶意组件在后台驻留并回连 C2 获取指令，上传受害主机已安装软件列表与文件路径，并针对加密文件传输及远程连接工具定向搜集磁盘敏感数据、通信内容、联系人信息与键盘记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **双路释放与合法软件掩护**：来自 `winrar[.]be` / `ralrab[.]com` 的 6 个观测释放器样本在安装正版 WinRAR 的同时，于系统及临时目录释放一组固定组件：`%temp%\procexp.exe`、`%temp%\sega\`、`nvvscv.exe`、`prst.cab`、`prst.dll`、`wndplyr.exe`、`wrlck.cab`、`wrlck.dll`。
* **无密钥半字节异或配置编码**：配置文件 `wrlck.cab`（存储多组回连 C2 地址）与 `prst.cab`（存储目标软件清单）均采用相同的无密钥简单编码：取字节高半字节右移 4 位后与原字节异或（`x ^ ((x & 0xF0) >> 4)`）进行轻量混淆。
* **高价值加密工具定向探测列表**：`prst.cab` 解码后显式枚举以下具备加密传输与远程会话能力的客户端进程，并配合键盘记录器与数据窃取模块运行：
  * `putty.exe`（Windows SSH 客户端）
  * `filezilla.exe`（支持 FTPS 上传）
  * `winscp.exe`（Windows 安全复制应用）
  * `mstsc.exe`（Windows 远程桌面客户端）
  * `mRemoteNG.exe`（支持 SSH/RDP 的多协议远程连接管理器）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [On the StrongPity Waterhole Attacks Targeting Italian and Belgian Encryption Users - Kaspersky Securelist](https://securelist.com/on-the-strongpity-waterhole-attacks-targeting-italian-and-belgian-encryption-users/76147)

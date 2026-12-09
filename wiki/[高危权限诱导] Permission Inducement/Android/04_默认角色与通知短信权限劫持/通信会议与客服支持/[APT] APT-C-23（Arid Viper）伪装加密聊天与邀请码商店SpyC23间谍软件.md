# [APT] APT-C-23（Arid Viper）伪装加密聊天与邀请码商店SpyC23间谍软件

* **攻击类型**：APT 定向社交工程诱骗与侧载投毒（长期人设养号 + 专属邀请码仿冒应用商店 + 伪装加密聊天/系统更新应用骗取通知读取、录屏及关闭 Play Protect 权限）
* **活跃时间与地区**：2012 年起持续活跃（`Android/SpyC23.A` 野外样本可追溯至 2019 年 5 月，2020 年 4 月至 9 月由 @malwrhunterteam 与 ESET 集中披露，2023 年 10 月 Sekoia 发布新基础设施追踪） · 双向针对中东地区目标：以色列政府/军方/学术/执法/电信/媒体人员、巴林与阿尔及利亚实体、土耳其记者与人权活动者，以及加沙与约旦河西岸巴勒斯坦银行业、政治派别、NGO 与记者 · 定量指标：ESET 2020 年 6 月在以色列客户端拦截伪装 `WeMessage` 样本；初期样本在 VirusTotal 检出率仅 `1/58`（仅 ESET 检出 `Android/Spy.Agent.AWW`）
* **涉事软件与样本**：
  * **威胁组织**：APT-C-23（别名 Arid Viper / AridViper、Two-tailed Scorpion、Desert Falcon / Desert Falcons、MoleRATs、Gaza Cybergang、Mantis、Renegade Jackal）
  * **恶意家族**：`Android/SpyC23.A`（VirusTotal 早期检出名 `Android/Spy.Agent.AWW`；历史移动端代号包括 VAMP、FrozenCell、GnatSpy、Desert Scorpion）
  * **伪装应用与诱饵载体**：`Threema`、`Telegram`、`WeMessage`（图形界面完全自绘，仅借用 Google Play 正版 `weMessage` 名称）、`AndroidUpdate`、`PureTalk.apk`
  * **仿冒分发商店**：`https://digital-apps[.]store`（页面品牌名 `DigitalApps`，下载需输入 6 位邀请码 `coupon code`）
  * **C2 服务器**：`https://linda-gaytan[.]website`、`https://cecilia-gilbert[.]com`、`https://david-gardiner[.]website`、`https://javan-demsky[.]website`（均伪装为网站维护页且共用同一 Logo）
  * **高危权限与敏感能力**：安装前申请拍照录像、录音、读写联系人、读写与发送 SMS；安装后以隐私加密功能名义诱骗授予通知读取权（读取 WhatsApp/Facebook/Telegram/Instagram/Skype/Messenger/Viber/imo 消息并清除安全应用通知）、关闭 Google Play Protect、屏幕录制与截图、WhatsApp 通话录音、黑屏覆盖层静默外呼
  * **样本哈希**：
    * SHA-256（ESET 报告图 1 `PureTalk.apk`）：`2ed77be505cd246ca41bba218d8a5c59ae6049eff2c3b72ca91433ad4fe3b103`
    * SHA-1（ESET IoC 清单 9 个样本）：`9e78e0647e56374cf9f429dc3ce412171d0b999e`、`344f1a9dc7f8abd88d1c94f4323646829d80c555`、`56f321518401528278e0e79fac8c12a57d9fa545`、`9e1399fede12ce876cdb7c6fdc2742c75b1add9a`、`6f251160c9b08f56681ea9256f8ecf3c3bcc66f8`、`91c12c134d4943654af5d6c23043e9962cff83c2`、`78dd3c98a2074a8d7b5d74030a170f5a1b0b57d4`、`1c89cea8953f5f72339b14716cef2bd11c7ecf9a`、`e79849c9d3dc87ff6820c3f08ab90e6aeb9cc216`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社交平台长期养号与定向信任建立

* **行为序列与强迫交互**：
  1. 攻击者不依赖技术漏洞突破网络边界，而是在社交平台构建高度逼真的虚构人物账号（Fabricated social media personas），主动接近军事人员、政府工作人员、研究人员、记者及 NGO 成员等目标。
  2. 在投递任何恶意文件或应用之前，虚构账号与目标持续开展数周的日常普通对话，利用正常社交礼仪建立私人信任关系，并在对话中紧扣中东地区政治局势等目标高度关注的议题展开鱼叉式话术铺垫。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段对话的逐字原话（Sekoia 报告仅以第三方分析语言概述其先开展数周日常对话再建议安装应用的手法）。

![阶段 1 实景（报告原图）：ESET 披露的 APT-C-23 移动端恶意软件演进与 2020 年调查时间线](../../../../assets/report_screenshots/p1_perm/www-eset-com-13ccc8c817_8da53764.png)

#### 阶段 2：专属 6 位邀请码仿冒商店与侧载安装包诱导

* **行为序列与强迫交互**：
  1. 当信任关系建立后，攻击者诱导目标脱离官方 Google Play 商店，访问仿冒第三方应用商店 `DigitalApps`（`https://digital-apps[.]store`）或通过其他定向渠道下载安装应用。
  2. 仿冒商店采用“真假混杂”策略降低戒心：商店内的正常条目会跳转至另一非官方应用商店下载正版应用；而恶意载荷则伪装为知名加密通信应用 `Threema`、`Telegram` 或系统组件 `AndroidUpdate`（此外 ESET 遥测还捕获在以色列伪装为 `WeMessage` 的变种及 `PureTalk.apk`）。
  3. 下载恶意应用页面强制要求用户输入一个 **6 位数字/字符邀请码（six-digit coupon code）** 方可触发下载，以此限制非目标人群下载并维持行动低曝光度（ESET 研究人员发现直接在 URL 末尾拼接 `/download` 即可绕过该门槛）。
  4. 对于伪装为 `Threema`、`Telegram` 等的样本，恶意 APK 资源中内嵌了被冒充的正版应用安装包：在恶意程序完成初始化后，系统会要求受害者手动安装内置的正版应用；与此同时恶意程序在后台隐藏自身存在，使受害者最终以为自己成功安装了可正常使用的聊天软件。而 `WeMessage` 与 `AndroidUpdate` 变种则不具备任何真实功能，仅作为诱饵外壳使用。
* **真实诱骗原话 / 界面文案**：

> **【仿冒商店与诱饵应用名称】**
> * `DigitalApps`（仿冒应用商店名称）
> * `AndroidUpdate`、`Threema`、`Telegram`、`WeMessage`、`PureTalk.apk`（伪装应用与安装包名称）
>
> **【原文转述话术】**
> * 仿冒商店页面设置专属门槛，要求目标输入 6 位邀请码（"six-digit coupon code"）后才允许下载对应安装包；在引导侧载安装伪装应用后，部分变种会提示受害者手动安装资源内嵌的同名正版聊天应用。

![阶段 2 实景（报告原图）：VirusTotal 上新发现的 PureTalk.apk（SHA-256 2ed77be5...）初期仅 ESET 单引擎检出截图](../../../../assets/report_screenshots/p1_perm/www-eset-com-13ccc8c817_bfa4280f.png)

#### 阶段 3：以“隐私加密”安全话术强迫授予高危权限与关闭 Play Protect

* **行为序列与强迫交互**：
  1. 在安装前清单阶段，APK 即声明请求拍照与录像、录制音频、读取与修改联系人、读取与发送短信（SMS）等大量高危权限，并借“即时通讯应用”伪装身份合理化这些权限需求。
  2. 安装启动后，恶意程序利用社会工程学界面欺骗缺乏安全经验的用户，把高危敏感系统权限伪装成隐私保护开关，逐项引导目标在系统设置中手动放行：
     * 以开启 **“消息加密”** 为由，诱导用户授予应用读取全部系统通知的权限（`NotificationListener`）。
     * 以开启 **“私密消息”** 为由，诱导用户关闭设备内置的 **Google Play Protect** 安全防护。
     * 以开启 **“私密视频通话”** 为由，诱导用户授予屏幕录制与截屏权限。
* **真实诱骗原话 / 界面文案**：

> **【恶意应用内权限诱导功能标签】**
> * `"Messages Encryption"`（消息加密 —— 实际对应请求读取用户通知权限）
> * `"Private Messages"`（私密消息 —— 实际对应请求关闭 Google Play Protect）
> * `"Private Video Chat"`（私密视频通话 —— 实际对应请求录制用户屏幕权限）

#### 阶段 4：隐藏图标驻留、动态解包 C2 与多模态静默窃密

* **行为序列与强迫交互**：
  1. 首次启动完成权限诱导后，恶意软件通过监听 `BOOT_COMPLETED` 广播确保持久化自启，向 C2 注册受害者设备信息，并可按指令隐藏桌面图标及清除自身产生的错误/警告通知。
  2. 在静默窃密阶段，恶意软件除收集设备信息、应用列表、通话记录、全部短信、通讯录以及外部存储指定扩展名文件（`pdf`、`doc`、`docx`、`ppt`、`pptx`、`xls`、`xlsx`、`txt`、`text`、`jpg`、`jpeg`、`png`）外，还新增多项高危对抗能力：
     * **定向消息窃听**：读取 WhatsApp、Facebook、Telegram、Instagram、Skype、Messenger、Viber、imo 的通知文本，并录制 WhatsApp 呼入/呼出通话。
     * **压制系统安全告警**：主动清除主流国产及三星内置安全应用的通知，包括三星 `SecurityLogAgent`（包名含 `securitylogagent`）与 `samsung.android` 通知、小米安全中心（`com.miui.securitycenter`）通知以及华为手机管家（`huawei.systemmanager`）通知。
     * **黑屏覆盖隐藏外呼**：拨打电话查询 SIM 卡话费余额（支持 Jawwal、Wataniya、Etisalat 三家运营商）或执行外呼时，创建全黑屏覆盖层 Activity 遮挡拨号界面。
     * **远控收割与压缩回传**：支持拍照、环境录音、截屏录屏、卸载任意已安装应用、窃取已安装应用的 APK 安装包、下载或删除设备文件；所有窃取数据均打包为带密码保护的 ZIP 压缩文件，通过 HTTPS 与 Firebase Cloud Messaging（FCM）回传 C2（亦支持通过 SMS 接收 C2 指令）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新的前端诱骗文案（该阶段以隐藏图标、清除安全中心通知及黑屏覆盖层实现无感窃密）。

---

### 真实样本静态逆向与代码对抗特征

* **动态 C2 寻址与本地库混淆链路**：
  * 与 2017 年硬编码明文或简单混淆 C2 的早期版本不同，`Android/SpyC23.A` 引入包含 3 个导出函数的 Native 本地库（`.so`）：其中两个函数返回 HTML `<title>` 起始与闭合标签，第三个函数返回一段加密字符串。
  * 该加密字符串以连字符 `-` 分隔：前半部分用作加密外传窃密文件的 ZIP 压缩包密码片段；后半部分先经 Base64 解码再进行 AES 解密，得到一段仍经过混淆的 URL（表面看似指向某个 Facebook 个人主页）。
  * 样本随后依据内置替换表替换其中部分子串并替换域名部分，还原出真实跳转页 URL，访问该网页并解析其 HTML `<title>` 标签内容，最后将标题中的第一个空格替换为 `-`、第二个空格替换为 `.`，拼出最终动态 C2 域名（如 `https://linda-gaytan[.]website` 等伪装维护页的站点）。
* **多平台演进与持久化机制**：
  * ESET 指出样本通过监听 `BOOT_COMPLETED` 实现开机自启，通信通道涵盖 HTTPS、FCM 及备用 SMS；Sekoia 补充指出该组织长期同步维护 iOS 间谍软件与多语言重写的 Windows 后门（从早期植入体逐步重写为 Python、Go 与 Rust 版本），属于极少数以移动端为核心情报来源的持续性威胁组织。
* **关联行为归类**：冒充合法通讯应用并经非官方应用商店侧载投毒（Initial Access）、隐藏桌面图标并清除系统安全应用通知（Defense Evasion）、基于通知读取/录屏与黑屏覆盖层的敏感信息采集（Collection）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [APT-C-23 group evolves its Android spyware - ESET](https://www.eset.com/blog/en/research/aptc23-group-evolves-its-android-spyware)
  * [AridViper (APT-C-23) Threat Actor Profile - Sekoia](https://www.sekoia.com/glossary/aridviper)

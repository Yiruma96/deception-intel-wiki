# [APT] ScarCruft（APT37）RokRAT朝鲜语时政LNK与合法云盘C2诱骗

* **攻击类型**：APT 定向鱼叉（Living off Trusted Sites / LoTS）与多平台供应链投毒 — 利用 Dropbox 云盘链接投递伪装韩国国家安全智库学术论坛邀请与涉朝军情文档的恶意 LNK 快捷方式，触发无文件内存加载 `RokRAT` 后门并滥用 Dropbox / pCloud / Yandex 合法云盘充当 C2；同期篡改面向中国延边朝鲜族用户的 `sqgame` 传统游戏平台 Windows 更新包（`mono.dll`）与 Android 游戏 APK（`延边红十`、`新画图`），部署跨平台 `BirdCall`（内部代号 `zhuagou`）间谍后门
* **活跃时间与地区**：2024 年底（Android `BirdCall` v1.0 约 2024 年 10 月构建、Windows `mono.dll` 至少自 2024 年 11 月起投毒）至 2025 年 3 月（`Operation: ToyBox Story`：2025 年 3 月 8 日与 3 月 11 日连续发起两波鱼叉攻击）、2025 年 6 月（Android `BirdCall` v2.0 构建）及 2025 年 10 月–2026 年 5 月（ESET 披露供应链攻击细节，2025 年 12 月至 2026 年初本地仍持续捕获同源 LNK 与 OLE2 样本） · 韩国涉朝活动人士、国家安全智库学者、脱北者及中国吉林延边朝鲜族自治州用户 · Genians 追踪到 Operation ToyBox Story 关联至少 12 个 MD5 载荷、2 个俄罗斯 Yandex 邮箱注册的 Dropbox 访问令牌、11 个关联邮箱账号与 3 个 C2 IP；ESET 追踪到 7 个 Android `BirdCall` 迭代版本、12 个 Zoho WorkDrive C2 云盘账号及 7 个被攻陷的韩国/中国境内主机基础设施
* **涉事软件与样本**：
  * **威胁组织与家族**：ScarCruft / APT37 / Reaper / InkySquid / RedEyes；核心载荷 `RoKRAT`（`RokRAT`）、`BirdCall`（Windows C++ 版 & Android 移植版 `zhuagou`，检出名 `Android/Spy.Agent.EXM` / `Android/Spy.Agent.EGE`、`Win32/TrojanDownloader.Agent.ILQ`、`Win64/Agent.EGN`）
  * **鱼叉诱饵载体与文件大小（Genians 2025 年 3 月）**：
    * Case A（2025-03-08）：Dropbox 分发 `러시아 전장에 투입된 인민군 장병들에게.zip`，内嵌同名恶意快捷方式 `러시아 전장에 투입된 인민군 장병들에게.lnk`（`824,819` 字节），附件伪装使用 Naver Mail 的 HWP 图标；释放掩护文档并产生隐藏载荷 `toy03.bat`、`toy02.dat`、`toy01.dat`
    * Case B（2025-03-11）：仿冒韩国国家安全战略智库论坛（主题“Trump 2.0 Era: Prospects and South Korea’s Response”），经 Dropbox 分发 `관련 포스터.zip`（Naver Mail “其他图片”图标），内含良性海报图 `hkais_112ba70f4e2d696b6b0110218d8bcfc3.jpg`（`116,271` 字节）与恶意快捷方式 `hkais_1e9ce53a18e24ebc01b539ba7ba6bedd.lnk`（`12,145,612` 字节）
  * **供应链受污染平台与样本（ESET 2026 年 5 月）**：
    * 延边传统棋牌游戏平台官网 `https://www.sqgame[.]net` / `sqgame.com[.]cn`（`39.106.249[.]68`）
    * 特洛伊木马化 Android 游戏 APK（未上架 Google Play，入口 Activity 被篡改为 `com.example.zhuagou.SplashScreen` 或 `com.mob.util.MobSs`）：`ybht.apk`（`新画图`，SHA-1 `59A9B9D47AE36411B277544F25AD2CC955D8DD2C` v1.0、`03E3ECE9F48CF4104AAFC535790CA2FB3C6B26CF` v1.3）与 `sqybhs.apk`（`延边红十`，SHA-1 `7356D7868C81499FB4E720F7C9530E5763B4C1D0` v1.0、`2B81F78EC4C3F8D6CF8F677D141C5D13C35333AF` / `FC0C691DB7E2D2BD3B0B4C1E24D18DF72168B7D9` v1.5、`01A33066FBC6253304C92760916329ABD50C3191` v2.0）
    * Windows 客户端篡改更新包 `http://xiazai.sqgame.com[.]cn/dating/20240429.zip` 内含被植入下载器的 `mono.dll`（SHA-1 `95BDB94F6767A3CCE6D92363BBF5BC84B786BDB0`）、RokRAT 下载器（SHA-1 `409C5ACAED587F62F7E23DA47F72C4D9EC3144D9`）与 Windows 版 `BirdCall` 转储样本（SHA-1 `B06110E0FEB7592872E380B7E3B8F77D80DD1108`）
  * **云盘 C2 与被攻陷跳转站点**：
    * 合法云盘 C2：`api.dropboxapi[.]com` / `content.dropboxapi[.]com`（Dropbox 访问令牌关联账号 `rolf.gehrung@yandex.com`、`ekta.sahasi@yandex.com`）、`api.pcloud[.]com`、`cloud-api.yandex[.]net`、`Zoho WorkDrive`（12 个账号如 `tomasalfred37@zohomail[.]com`、`kalimaxim279@zohomail[.]com`、`smithbentley0617@zohomail[.]com` 等）
    * 关联 C2 IP 与被攻陷韩国站：`89.147.101[.]65`、`89.147.101[.]71`、`37.120.210[.]2`；被攻陷承载配置/Shellcode/干净库网站：`1980food.co[.]kr`、`inodea[.]com`、`www.lawwell.co[.]kr`、`colorncopy.co[.]kr`、`swr.co[.]kr`、`sejonghaeun[.]com`、`cndsoft.co[.]kr`
    * Genians 关联 MD5：`81c08366ea7fc0f933f368b120104384`、`723f80d1843315717bc56e9e58e89be5`、`7822e53536c1cf86c3e44e31e77bd088`、`324688238c42d7190a2b50303cbc6a3c`、`a635bd019674b25038cd8f02e15eebd2`、`beeaca6a34fb05e73a6d8b7d2b8c2ee3`、`d5d48f044ff16ef6a4d5bde060ed5cee`、`d77c8449f1efc4bfb9ebff496442bbbc`、`2f431c4e65af9908d2182c6a093bf262`、`7cc8ce5374ff9eacd38491b75cbedf89`、`8f339a09f0d0202cfaffbd38469490ec`、`46ca088d5c052738d42bbd6231cc0ed5`
  * **本地归档实样 SHA-256**：
    * `4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04`（`2025 북한인권 청년 아카데미 강의 주제.pdf.lnk`，`38,929` 字节，已入库 `样本总库_All_Samples`）
    * `5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07`（伪标 `.xls` 实为 OLE2 复合文档，`797,696` 字节，已入库 `样本总库_All_Samples`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：时政学术论坛 / 涉朝军情伪装与游戏平台下载页投毒

* **行为序列与强迫交互**：
  1. **案例 A（2025 年 3 月 8 日——涉朝派兵俄乌战场的韩文文档鱼叉）**：攻击者冒充韩国境内的朝鲜问题专家，向涉朝活动人士发送鱼叉邮件。邮件主题为“러시아 전장에 투입된 인민군 장병들에게.hwp”（致派往俄罗斯战场的人民军官兵），并在正文内嵌仿冒 Naver Mail 附件栏样式的 HWP 图标超链接。受害者点击该看似普通邮件附件的链接后，实际被导向 Dropbox 下载链接，获取名为 `러시아 전장에 투입된 인민군 장병들에게.zip` 的压缩包（内含唯一文件：同名 `.lnk` 快捷方式，`824,819` 字节）。
  2. **案例 B（2025 年 3 月 11 日——韩国国家安全智库论坛假邀请）**：攻击者紧接着仿冒韩国国家安全战略智库学术会议邀请发送邮件，直接借用真实存在的学术研讨会名称 `“Trump 2.0 Era: Prospects and South Korea’s Response”` 作为会议海报主题，声称附件为会议宣传海报 `관련 포스터.zip`（同样借用 Naver Mail 附件图片图标并指向 Dropbox）。解压后包含一张无害海报图片 `hkais_112ba70f4e2d696b6b0110218d8bcfc3.jpg`（`116,271` 字节）和体积达 `12,145,612` 字节的恶意快捷方式 `hkais_1e9ce53a18e24ebc01b539ba7ba6bedd.lnk`。
  3. **案例 C（本地实样 `4f2617a9` 与 `5c2f0ca1` 诱饵变体）**：2025 年 12 月样本以 `2025 북한인권 청년 아카데미 강의 주제.pdf.lnk`（“2025 朝鲜人权青年学院讲课主题”）定向投递人权与智库人群；2026 年 2 月样本 `5c2f0ca1` 则采用 OLE2 复合办公文档投递。
  4. **案例 D（2024 年底–2026 年 5 月——延边传统游戏平台多端供应链投毒）**：ScarCruft 入侵中国延边地区朝鲜族常用的传统棋牌平台 `sqgame`（`https://www.sqgame[.]net` / `sqgame.com[.]cn`）。在其官网下载页 `https://www.sqgame[.]net/games/gamedownload.aspx` 上，原本合法的 Android 游戏安装包 `延边红十`（`sqybhs.apk`）与 `新画图`（`ybht.apk`）被替换为重打包木马版本；同时 Windows 客户端更新包 `http://xiazai.sqgame.com[.]cn/dating/20240429.zip` 中的 `mono.dll` 也被植入恶意下载代码。
* **真实诱骗原话 / 界面文案**：

> **【真实时政鱼叉邮件标题与诱饵名称（Genians 披露）】**
> * `"러시아 전장에 투입된 인민군 장병들에게.hwp"`（直译：“致被派往俄罗斯战场的人民军官兵.hwp”）
> * `"Trump 2.0 Era: Prospects and South Korea’s Response"`（直译：“特朗普 2.0 时代：前景与韩国的应对” — 直接借用真实学术论坛议题名称伪造会议海报压缩包 `관련 포스터.zip`）
> * `2025 북한인권 청년 아카데미 강의 주제.pdf.lnk`（直译：“2025 朝鲜人权青年学院讲课主题.pdf.lnk”）
>
> **【原文转述话术】**
> * Genians 报告指出，攻击者在邮件正文中复用 Naver Mail 官方的 HWP 文件图标与“其他图片”附件图标样式制造“邮件内原生附件”的视觉假象，诱使收件人点击并从 Dropbox 下载压缩包。

#### 阶段 2：解压点击 LNK / 更新运行触发隐藏脚本与正常文档掩护

* **行为序列与强迫交互**：
  1. **LNK 字符串拼接绕过与正常 HWP/JPG 掩护（Operation ToyBox Story）**：用户在本地解压并双击 `.lnk` 后，内嵌隐藏 PowerShell 参数执行两项动作：一方面弹出正常的诱饵文件（如 Case A 中打开“致派往俄罗斯战场的人民军官兵”正文 HWP 信件；Case B 中配合海报图片）稳住受害者；另一方面在 `%Temp%` 目录释放 3 个隐藏文件，并通过用 `+` 号逐字符拼接 `.bat` 扩展名的混淆手法规避静态拦截，随后执行 `toy03.bat`。
  2. **延边游戏平台 Windows 更新沙箱检测与自我擦除替换（ESET 披露）**：当延边游戏平台的 Windows 桌面端下载更新包 `20240429.zip` 并加载被篡改的 `mono.dll` 后，恶意代码首先枚举当前运行进程以排查分析工具与虚拟机环境（一旦发现即中止）；确认安全环境后定位游戏客户端安装路径，从被攻陷的韩国合法网站拉取并执行 `RokRAT` Shellcode，随后主动结束游戏客户端进程并下载**原版干净的 `mono.dll`** 覆盖自身，抹除客户端磁盘上的篡改痕迹。
  3. **Android 特洛伊木马化游戏运行接管**：用户从 `sqgame` 网页主动下载并安装 `延边红十` 或 `新画图` APK 后（该后门不会开机自启），每次用户点击图标启动棋牌游戏时，被篡改的 `AndroidManifest.xml` 入口 Activity（`com.example.zhuagou.SplashScreen` 或 `com.mob.util.MobSs`）先在后台唤醒 `BirdCall` 服务，再立刻拉起原始游戏界面让玩家正常进入“延边红十-500金币场”对局，全程无异常卡顿或报错。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面话术（Windows 端呈现正常 HWP 信件或会议海报，Android 端呈现正常棋牌对局界面）。

![阶段 2 实景（报告原图）：ESET 披露的被 ScarCruft 重打包植入 Android BirdCall 后门的传统棋牌游戏“延边红十”实际运行界面](../assets/report_screenshots/p5_apt/www-eset-com-80bb95e0f5_2124091f.png)

#### 阶段 3：多阶段无文件内存加载与云盘配置动态覆盖

* **行为序列与强迫交互**：
  1. **Windows 端多级无文件内存注入链（Operation ToyBox Story）**：`toy03.bat` 内嵌 PowerShell 调用同目录下的 `toy02.dat` 加载器，`toy02.dat` 再读取 `toy01.dat` 并进行 XOR 转换还原出可执行 Shellcode；PowerShell 申请可执行内存页并创建新线程直接运行 Shellcode，Shellcode 再次通过 XOR 逻辑在内存中解密内嵌 PE 文件，最终以纯无文件（Fileless）驻留形态启动 `RoKRAT` 主体。
  2. **Windows 端 RokRAT 二级投递 BirdCall**：在延边游戏供应链案中，先落地的 `RokRAT` 随后负责在目标主机上下载并安装更复杂、支持全套代理与多平台指令的 Windows 版 `BirdCall` 后门。
  3. **Android 端 JSON 初始化与 JPG 隐写配置热更新**：Android 版 `BirdCall`（`zhuagou`）首次运行时在应用数据目录生成设备专属 JSON 配置文件（`bd_version` 以 `MAJOR << 5 | MINOR` 编码，如 `37` 对应 `1.5` 版），并支持从被攻陷的韩国网站（如 `1980food.co[.]kr`、`inodea[.]com`）下载在文件尾部（overlay）隐写加密云盘配置的 JPG 图片，动态覆盖硬编码的云盘凭据；此外还可响应 `MP_SEND_FILE` 指令拉取新版 APK 自我升级。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（全程后台静默执行）。

#### 阶段 4：合法云盘 LoTS 隐蔽 C2 通信、定时窃听与全维度情报收割

* **行为序列与强迫交互**：
  1. **Windows `RoKRAT` 主机画像、双层加密与 Dropbox/pCloud/Yandex 回传**：
     - 进入主循环前先调用 `sub_40F0E7()` 采集 Windows 版本、设备名、用户名、当前进程路径、系统厂商/型号与 BIOS 版本，存入内存 `rokrat_4CFCC8`；
     - 在 `%Temp%` 下按 `%s%04X%04X.tmp` 格式临时存放实时 JPEG 屏幕截图；
     - 将采集信息与截图封装并前置固定 4 字节魔数 `0xFA 0xDE 0xAD 0xBA`，先以伪随机数生成器（PRNG）生成的 4 字节随机密钥进行 XOR 混淆，再使用 AES-CBC-128 加密（AES 密钥本身用 RSA 公钥加密并置于头部），最后借硬编码的 Dropbox 访问令牌经 `api.dropboxapi[.]com` / `content.dropboxapi[.]com`（或 pCloud、Yandex Disk API）上传回传，并支持在 `sub_40F569()` 中下载执行 `KB400928_doc.exe`、运行 `cmd.exe`、枚举可移动驱动器与清理脚本痕迹。
  2. **Windows & Android `BirdCall` 协同收割与夜间定时录音**：
     - **Android 版 `BirdCall`**：使用 `okhttp3` 对接 Zoho WorkDrive（12 个预设云盘账号）接收以魔数 `0x2A7B4C33` 开头的指令（如 `0x48`–`0x59`）。首次运行即上报设备品牌、型号、OS、内核、Root 状态、IMEI、IP、MAC、应用权限及 `ipinfo[.]io/json` 地理位置，完整枚举外部存储目录树并窃取通讯录、通话记录与 SMS 短信；在后台截屏（`scr` 标志）期间循环播放无声 MP3 防止被系统挂起冻结；启用麦克风录音（`rec` 标志）时则严格限定在当地时间 **19:00 至 22:00** 的 3 小时晚间窗口窃听周围对话；同时持续扫描外存中的 `.jpg`、`.doc`、`.docx`、`.xls`、`.xlsx`、`.ppt`、`.pptx`、`.txt`、`.hwp`、`.pdf`、`.m4a`、`.p12`（加密私钥）。
     - **Windows 版 `BirdCall`**：除覆盖上述能力外，还支持记录键盘敲击、窃取剪贴板与浏览器凭据、直接采集 **KakaoTalk / WeChat / Signal** 即时通讯客户端文件、拍摄摄像头照片、修改注册表以开启 Microsoft / Hancom Office 宏（`MP_ACTIONS_MORE`）、HTTP 端口扫描（`MP_ACTION_WEBSCAN`）及作为内网流量代理转发（`MP_SET_PROXY`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的界面文案。

---

### 真实样本静态逆向与代码对抗特征

1. **RoKRAT 云盘 C2 API 接口与加密载荷特征（Genians 披露）**
   * **多云盘 C2 接口端点**：
     - Dropbox：`https://api.dropboxapi[.]com/2/files/list_folder`、`https://content.dropboxapi[.]com/2/files/upload`、`https://content.dropboxapi[.]com/2/files/download`、`https://api.dropboxapi[.]com/2/files/delete`
     - pCloud：`https://api.pcloud[.]com/listfolder?path=%s`、`uploadfile`、`getfilelink`、`deletefile`
     - Yandex Disk：`https://cloud-api.yandex[.]net/v1/disk/resources?path=%s&limit=500`、`upload`、`download`、`permanently`
   * **加密包裹结构**：固定 4 字节头部标识 `0xFA 0xDE 0xAD 0xBA` + 4 字节 PRNG 随机密钥 XOR + AES-CBC-128 密文（前置 RSA 加密的 AES 会话密钥）。
2. **Android BirdCall Manifest 劫持与 JSON 配置（ESET 披露）**
   * **Manifest 劫持与保活技巧**：篡改游戏 `AndroidManifest.xml` 启动入口至 `com.example.zhuagou.SplashScreen` 或 `com.mob.util.MobSs`，新增后台服务与敏感权限；使用 `startForeground` 配合循环播放无声 MP3 在后台持续截屏。
   * **核心配置结构与指令魔数**：配置文件以明文 JSON 持久化存储（含 `bi`、`skey`、`rft`、`ctm`、`scr`、`rec`、`bd_version`、`extentions` 及 `cloud` 数组中包含 `cid`/`cst`/`rt`/`fid` 等 OAuth 云盘凭据）；下发指令解包后统一以 DWORD `0x2A7B4C33` 开头。
3. **本地归档实样静态核验特征**
   * **本地实样 `4f2617a9`（`2025 북한인권 청년 아카데미 강의 주제.pdf.lnk`，`38,929` 字节）**：SHA-256 `4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04`；快捷方式命令行指向 `%windir%\system32\cmd.exe`，内部以高熵编码载荷块（如 `S[7IACAFBBAEAAAEFJXCJTCCTZy`）封装实际执行逻辑。
   * **本地实样 `5c2f0ca1`（`f13a4834e3e1613857b84a1203e2e182.xls`，`797,696` 字节）**：SHA-256 `5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07`；虽在样本归档中标记为 `.xls`，但字节文件头魔数为 `d0cf11e0`（标准 OLE2 复合文档容器，`printable_ratio=0.143`），呈不透明复合文档结构，静态层仅显露容器特征，需结合办公软件进程派生行为进行动态阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [A rigged game: ScarCruft compromises gaming platform in a supply-chain attack - ESET](https://www.eset.com/blog/en/research/rigged-game-scarcruft-compromises-gaming-platform-supply-chain-attack)
  * [Analysis of APT37 Attack Case: Operation ToyBox Story - Genians](https://www.genians.co.kr/en/blog/threat_intelligence/toybox-story)
* **真实下载样本**：
  * **样本 1（涉朝人权讲题诱饵 LNK）**：SHA-256 `4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04`（MalwareBazaar 实样） | 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT37_(ScarCruft_ROKRAT)_4f2617a971b9_4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT37_(ScarCruft_ROKRAT)_4f2617a971b9c78c.lnk`
  * **样本 2（OLE2 复合文档诱饵载体）**：SHA-256 `5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07`（MalwareBazaar 实样） | 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT37-ROKRAT-HWP-OLE_5c2f0ca1465c_5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT37-ROKRAT-HWP-OLE_5c2f0ca1465c486d.xls`

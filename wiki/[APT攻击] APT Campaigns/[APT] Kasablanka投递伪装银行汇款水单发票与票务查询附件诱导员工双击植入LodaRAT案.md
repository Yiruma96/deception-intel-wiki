# [APT] Kasablanka投递伪装银行汇款水单发票与票务查询附件诱导员工双击植入LodaRAT案

* **攻击类型**：跨平台定向鱼叉钓鱼与恶意诱饵投递（Windows + Android 双端间谍行动）· 仿冒当地银行/警务/安全域名投递伪装汇款发票、票据查看器、安全清理软件与漏洞利用文档（CVE-2017-11882）
* **活跃时间与地区**：2020 年 7 月起搭建基础设施（主控域名 `info.v-pn[.]co` 注册于 2020 年 7 月 2 日），针对孟加拉国的跨平台定向行动始于 2020 年 10 月并持续活跃至 2021 年 2 月报告发布时 · 孟加拉国（目标聚焦商业银行与运营商级 VoIP 语音软件供应商；开发者样本与早期托管 IP 地理线索指向摩洛哥）· 原文披露指标：未披露具体感染人数，共披露 14 枚关联样本 SHA-256 哈希与多组跨平台同源信标指标
* **涉事软件与样本**：
  * **仿冒域名与诱饵载体 URL**：
    * 仿冒孟加拉国银行与商业银行：`hxxps://bangladesh-bank[.]com/invoice.zip`、`hxxps://bangladesh-bank[.]com/PBVANA.doc`、`hxxps://isiamibankbd[.]com/tv/TPTUMC.exe`（仿冒 Islami Bank Bangladesh）、`hxxp://bracbank[.]info/munafa[.]php`（仿冒 BRAC Bank）
    * 仿冒票务、警务及安全清理工具：`hxxp://zep0de.com/viewticket.exe`、`hxxp://bdpolice[.]co/answer-paper-demo.zip`、`hxxps://av24[.]co/Virus_Cleaner_Setup.msi`、`hxxps://lap-top[.]xyz/mobile/Lap-top%20Security_Setup.apk`
    * 载荷投放站：`hxxp://107[.]172[.]30[.]213/5[.]sct`、`hxxp://107[.]172[.]30[.]213/Flash.exe`
  * **恶意家族与伪装包信息**：
    * Windows 端：`LodaRAT`（v1.1.8，默认受害者标识 `"munafa"`，在乌尔都语与孟加拉语中意为“利润”），附带 BASS 音频录制库（伪装命名 `bacb.dll`）及未明 RDP 辅助工具 `nx.exe`
    * Android 端：`Loda4Android`（此前曾被称为 `"Gaza007"` RAT），基于 Google Play 埃及学院合法应用 `AL-Furqan.Academy_v1.0` 的基础包构建，所有分析样本由同一证书签名并共享清单与预置配置；当 `bindx=1` 时从资源 `sss` 释放 `//sdcard/.app.apk` 并通过系统 Intent 诱导安装掩护应用；内置硬编码 Facebook 钓鱼套件；主动规避无障碍服务（Accessibility API）以区别于常规银行木马
  * **C2 基础设施**：`info.v-pn[.]co`（Windows 与 Android 双端共用主控域名及端口）、`107.172.30[.]213`、`160.178.220[.]194`、`194.5.98[.]55`（开发测试版曾硬编码 `192.168.1.169`）
  * **SHA-256 哈希（14 枚）**：`91b6ea9fccb4eae21335588bc83dea09780a5b7e145721f7098baafa2072286a`、`52b6db0fec7f587505aabfe091d8e0751acd8d4f4d120eeba5519c25a6dd8673`、`977a9d25972b999ae3b12d12e12978f4d116b5fb713c76c57998be15b4172def`、`68b221360edf4802b470fbc86493025707cf4913cc15729f4bc6ec149a4dc7ba`、`59f29819d223e47099ca0f00fd6bc4335d7b95188d623bf0c78c8e594c0c69c7`、`fbb8a86f399491ea5633df62f66bec1e4d4d5531f1dff976da1a3091b8ea4f34`、`4fa5525008128f77562fbb64af82b2fbcbc6c0afe71d567470380dc4476184a9`、`c3afaf555eabe5e40dcb87d2c292491e561b2dadcb1998f508088ba3bcac6836`、`677db7d296e4bea770f99f34e70be72b8a2b910b661804592202f3a4834ef102`、`4f319b2518d855803e678713cf4b6cae975ebdd60cc1174f1609bbb9ea76f007`、`01f44cdc139eca65f02bfe1a8918a0d073e89bc19350262dc9d10a564863fdfd`、`7a55844f86b49e103564750a37604954590d27686f7f7bc8e5ae6101e8e18424`、`ce2276bbb6423015a4f2e80f320e068b8f53f7c19a43fb0a6f9aa5784e716d6e`、`bf6f5a2730ced754907e277b590959d9c734681a07a466112c392e92d008fea3`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（注册仿冒本地银行与机构近似域名）

* **行为序列与强迫交互**：
  1. 攻击团伙针对孟加拉国商业银行与电信级 VoIP 软件企业员工，提前注册一批与当地知名金融机构、警务机构高度形似或近似拼写的钓鱼域名（如 `isiamibankbd[.]com` 仿冒孟加拉伊斯兰银行、`bangladesh-bank[.]com` 仿冒孟加拉央行、`bracbank[.]info` 仿冒 BRAC 银行、`bdpolice[.]co` 仿冒孟加拉警方）。
  2. 攻击者通过邮件或短信通道向目标员工发送业务往来链接或附件，引诱其关注银行发票、单据、工单票务查看、试题范本或桌面/移动端安全清理工具下载。
* **真实诱骗原话 / 界面文案**：

> **【仿冒机构域名与诱饵文件命名原话】**
> * 银行汇款/单据类：`"bangladesh-bank[.]com/invoice.zip"`（发票.zip）、`"bangladesh-bank[.]com/PBVANA.doc"`、`"isiamibankbd[.]com/tv/TPTUMC.exe"`
> * 票务与办公类：`"zep0de.com/viewticket.exe"`（查看票据.exe）、`"bdpolice[.]co/answer-paper-demo.zip"`（答卷示例.zip）
> * 安全工具类：`"av24[.]co/Virus_Cleaner_Setup.msi"`（病毒清理安装程序.msi）、`"lap-top[.]xyz/mobile/Lap-top%20Security_Setup.apk"`（笔记本安全安装程序.apk）

#### 阶段 2：诱导打开与白名单绕过（双击执行与 `regsvr32` 拉取脚本）

* **行为序列与强迫交互**：
  1. 在 Windows 场景下，员工点击下载并双击打开伪装成商业发票、银行单据或票据查看器的可执行文件（`.exe` / `.msi`），或打开内嵌公式编辑器漏洞（CVE-2017-11882）的恶意 RTF 文档（如 `PBVANA.doc`）。
  2. 漏洞文档或第一阶段释放器利用系统合法组件 `regsvr32` 配合 `scrobj.dll` 从 `107[.]172[.]30[.]213/5[.]sct` 拉取并执行远程 XML/JavaScript 脚本文件（直接抄录 GitHub 公开模板并保留原注释），借此绕过 Windows AppLocker 应用白名单限制，随后下载并执行最终 `LodaRAT`（如 `Flash.exe`）。
  3. 在 Android 场景下，受害者点击短信或网页诱导链接下载安装伪装为安全应用或宗教教育软件（`AL-Furqan.Academy_v1.0`）的 APK；若构建开关 `bindx=1` 启用，恶意软件在后台启动 C2 服务的同时从内部资源释放 `.app.apk` 并弹出系统安装界面，通过同步安装合法应用掩盖自身植入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段钓鱼邮件正文或安装向导弹窗的额外对话文字（依赖上述高度拟态的银行/机构域名与文档/安装器文件名实施欺骗）。

#### 阶段 3：双端远控驻留、系统防御削弱与钓鱼套件加载

* **行为序列与强迫交互**：
  1. Windows 版 `LodaRAT` v1.1.8 建立连接后，向同源主控 `info.v-pn[.]co` 发送包含版本号与默认标识 `"munafa"` 的初始信标，并可按远控指令削弱本地防御：允许远程桌面接入、关闭 Windows 防火墙、创建名为 `"-Guest"` 的隐藏后门账户、允许无密码网络登录，并按需拉取远程组件 `nx.exe` 监听 `3389` 端口维持隐蔽远程桌面控制。
  2. Android 版 `Loda4Android` 启动后先以 5 秒间隔等待网络就绪，连通同一 `info.v-pn[.]co` 主控后切换为每 0.5 秒轮询一次指令，同时在端内预置硬编码的 Facebook 凭据钓鱼页面（可诱导受害者输入社交账号密码），并在需要高权限或新载荷时弹窗诱导用户手工交互安装额外 APK。
* **真实诱骗原话 / 界面文案**：原文未披露 Facebook 内置钓鱼页面的具体页面提示文本。

#### 阶段 4：长期环境窃听与跨平台情报收割

* **行为序列与强迫交互**：
  1. Windows 版 `LodaRAT` 弃用了原先最长仅限 60 秒的 Windows 自带录音机方案，改为通过 `"Sound|"` 指令调用伪装为 `bacb.dll` 的第三方 BASS 音频库，实现对终端麦克风的无时长上限持续环境录音。
  2. Android 版 `Loda4Android` 则执行全方位移动端监控：持续上传设备地理位置、环境录音与通话本端语音、拍照与截屏、读取普通存储中的短信记录、通话详单与通讯录联系人、枚举并启动应用，以及按指令代发短信或拨打电话。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的交互话术。

---

### 真实样本静态逆向与代码对抗特征

* **Windows 端漏洞利用与 AppLocker 绕过链**：
  * 初始 RTF 文档未采用复杂混淆，直接以明文形式嵌入 CVE-2017-11882 内存破坏载荷，触发后调用系统自带的 `regsvr32` 与 `scrobj.dll` 加载远程 `.sct` XML 脚本对象（内含基于 GitHub 公开模板的 `GET` 请求下载逻辑），在无文件落盘脚本阶段即完成白名单规避并拉起 `Flash.exe`。
* **Windows 版（v1.1.8）功能升级特征**：
  * 远程桌面持久化通道：通过修改 `Terminal Server\fDenyTSConnections` 与 `Control\Lsa` 注册表策略、关闭系统防火墙及新增本地账户实现无口令网络登录，并配合 `nx.exe` 复用 `3389` 端口。
  * 无时长限制音频窃听：引入 BASS 音频引擎动态库（重命名为 `bacb.dll`），依次封装 `BASS_RecordGetDeviceInfo`、`BASS_RecordInit`、`BASS_RecordSetDevice`、`BASS_Encode_Start` 与 `BASS_Encode_Stop` 接口以替代受 60 秒上限约束的系统录音工具。
* **Android 端构建器同源与规避特征**：
  * 所有分析样本均基于合法应用 `AL-Furqan.Academy_v1.0` 重打包，共用同一签名证书、清单配置及双端一致的 C2 信标结构（含相同的 `"x"` 协议字段布局与硬编码主控 `info.v-pn[.]co`）。
  * 与常规移动银行木马不同，`Loda4Android` 刻意不申请或滥用 Android 无障碍服务（Accessibility API）且不具备拦截短信或通话流的能力，转而依赖标准存储读取、命令/脚本执行及内置 Facebook 钓鱼界面获取凭据；构建期可通过 `bindx` 标志控制是否释放资源 `sss`（`//sdcard/.app.apk`）发起双包捆绑安装伪装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kasablanka Group's LodaRAT improves espionage capabilities on Android and Windows - Cisco Talos](https://blog.talosintelligence.com/kasablanka-lodarat)

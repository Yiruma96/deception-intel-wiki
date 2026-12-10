# [APT] Dark Caracal组织Pallas行动分发木马化Signal与WhatsApp保留正常聊天界面骗授全套隐私权限全球监控案

* **攻击类型**：跨平台 APT 移动监控与高危权限诱导（水坑钓鱼与社交工程诱导侧载木马化加密通讯/隐私安全应用，保留原版正常功能界面骗取用户自主授予全套敏感运行时权限，辅以应用内钓鱼弹窗窃密）
* **活跃时间与地区**：2012 年 1 月起观测到相关桌面/移动端窃密活动（首个移动端行动 `oldb` 于 2012 年 11 月启动，2016–2017 年集中运行 `wp7`、`wp8`、`wp9`、`wp10`、`wp10s` 六大平行行动；Lookout 于 2017 年 5 月发现定制家族 Pallas，2018 年 1 月与 EFF 联合披露） · 全球 21 个以上国家（包括中国、法国、德国、印度、意大利、约旦、黎巴嫩、尼泊尔、荷兰、巴基斯坦、菲律宾、卡塔尔、俄罗斯、沙特阿拉伯、韩国、瑞士、叙利亚、泰国、美国、委内瑞拉、越南；受害语种覆盖阿拉伯语、英语、印地语、土耳其语、泰语、葡萄牙语、西班牙语） · 合计从数千名受害者设备窃取数百 GB 数据（含政府、军方、企业高管、医疗人员、活动人士、记者、律师及教育机构）；仅单一 C2 服务器 `adobeair[.]net` 上即发现 **81 GB** 被窃数据，其中 Android 行动占 **48 GB（59.3%）**（仅 `oldb` 单行动即含 454 台潜在受害设备与 28 台测试设备、`wp7` 含 117 台受害设备），累计窃取 486,766 条短信、264,535 份文件、252,982 条联系人、206,461 个 Wi-Fi SSID、150,266 条通话记录、45,264 条应用清单及 1,547 组认证账号
* **涉事软件与样本**：
  * **恶意家族**：`Pallas`（Dark Caracal 自研 Android 定制监控木马，均未上架 Google Play 官方商店）；历史还曾出现 `FinFisher` Android 样本（伪装名 `Android Update`，包名 `com.esn.wal`，SHA-1 `835befd9376f90a12892876b482c1dcc39643a09`，MD5 `d965c3736e530bfdbfde2cc6a264f2aa`，内嵌 `Exynos Abuse` 提权模块，C2 `180.235.133.57` 端口 `21/53/443/4111`，TrojanID `nana`）
  * **木马化伪装应用（11 个官方报告 IOC 样本）**：
    * Signal (`org.thoughtcrime.securesms`)：SHA-1 `bfbe5218a1b4f8c55eadf2583a2655a49bf6a884`
    * WhatsApp / GBWhatsApp (`com.gbwhatsapp`)：SHA-1 `ed4754effda466b8babf87bcba2717760f112455`
    * Threema (`ch.threema.app`)：SHA-1 `35b70d89af691ac244a547842b7c8dfd9a7233fe`
    * Primo (`com.primo.mobile.android.app`)：SHA-1 `b0151434815f8b3796ab83848bf6969a2b2ad721`
    * Plus Messenger (`org.telegram.plus`)：SHA-1 `309038fceb9a5eb6af83bd9c3ed28bf4487dc27d`、`edf037efc400ccb9f843500103a208fe1f254453`
    * Psiphon VPN (`com.psiphon3`)：SHA-1 `47243997992d253f7c4ea20f846191697999cd57`
    * Orbot: TOR Proxy (`org.torproject.android`)：SHA-1 `eaed6ce848e68d5ec42837640eb21d3bfd9ae692`
    * Flash Player / Google Play Push (`com.flashplayer.player`)：SHA-1 `7d47da505f8d3ee153629b373f6792c8858f76e8`、`4896b0c957b6a985b2b6efe2ffe517dceaa6ce01`、`6a2d5c0a4cc5b5053f5c8f15c447316fae66b57b`
  * **高危权限（安装与运行时直接依赖用户授权，无零日漏洞利用）**：相机（前后摄静默拍照）、麦克风录音、短信读取与发送、通话记录与通讯录、精确 GPS 定位、Wi-Fi 扫描、设备账号信息、外部存储与文件访问及安装其他应用包权限
  * **水坑、钓鱼与 C2 基础设施**：
    * 黑市应用商店水坑服务器：`secureandroid[.]info`（由 Shinjiru 防弹主机托管）
    * 主 C2 与窃密数据服务器：`adobeair[.]net`（XAMPP Windows + Apache 2.4.26 + PHP 5.6.31，WHOIS 关联账号 `op13@mail[.]com` 与实体/化名 `Nancy Razzouk`、`Hassan Ward`、`Hadi Mazeh`、`Rami Jabbour`，管理员登录 IP 与测试设备 Wi-Fi `Bld3F6` 定位指向黎巴嫩贝鲁特安全总局 GDGS 大楼周边）
    * 社交凭据钓鱼与引流域名：`tweetsfb[.]com`、`fbarticles[.]com`、`fbtweets[.]net`、`facebookservices[.]org`、`gmailservices[.]org`、`twiterservices[.]org`、`arablivenews[.]com`、`arabpublisherslb[.]com`，短链 `http://bit[.]ly/2j3r285` 与 `http://bit[.]ly/2iByHcu`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：虚假社交账号搭讪与多渠道钓鱼引流

* **行为序列与强迫交互**：
  1. 攻击者使用 4 个主题相似的虚假 Facebook 个人资料账号批量点赞并运营名称中带有 `"Nanys"` 的多个 Facebook 群组，主动与军人、记者、活动人士、律师、医生、高校学者及企业人员建立联系并培养信任（rapport）。
  2. 在群组帖子、WhatsApp 消息及手机短信中，攻击者投递三大类钓鱼诱饵：政治主题新闻链接、高仿 Facebook / Twitter / Google(Gmail) 登录页（托管于 `tweetsfb[.]com` 与 `fbarticles[.]com`，如 `http://www.tweetsfb[.]com/services/100001472583690/twitter/articles/100001/`，用于先期盗取社交账号以扩大鱼叉转发池），以及直接指向伪造「安全应用商店」水坑站点的下载短链。
  3. 针对部分特定高价值目标，攻击者还曾利用对目标手机的物理接触机会直接手动安装恶意软件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Lookout 与 EFF 报告披露，Dark Caracal 在 Facebook 群组与 WhatsApp/短信中发送政治新闻报道、虚假 Gmail 服务链接及伪装版 WhatsApp 下载链接，并通过 4 个虚假社交账号与目标建立信任后，将其定向引流至水坑站点 `secureandroid[.]info` 或高仿 Facebook/Twitter 登录页（2015 年页面克隆版）。

#### 阶段 2：诱导进入伪造「Android 安全应用商店」并侧载重打包 APK

* **行为序列与强迫交互**：
  1. 目标点击链接后进入攻击者控制的黑市水坑站点 `secureandroid[.]info`（伪装为提供隐私保护与安全通讯工具的第三方 Android 应用商店）。
  2. 页面重点陈列注重隐私与加密通信人士常用的热门工具安装包——包括 **Signal**、**WhatsApp (GBWhatsApp)**、**Threema**、**Primo**、**Plus Messenger**、**Psiphon VPN**、**Orbot: TOR Proxy**，以及 **Adobe Flash Player** / **Google Play Push**。
  3. 受害者绕过 Google Play 官方商店，在系统侧载提示下从该站点下载并安装木马化的 APK 安装包（Lookout 与 Google Android 安全团队确认上述涉事样本均从未上架 Google Play Store）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `secureandroid[.]info` 伪装为「安全 Android 应用商店（Blackmarket "Android App Store"）」，向寻求隐私防护与加密通信的受害者提供看似正版的 Signal、WhatsApp、Threema、Psiphon VPN 及 Orbot 等 APK 下载。

#### 阶段 3：完整保留正版聊天 UI 骗授全套敏感权限，辅以应用内弹窗套取凭据

* **行为序列与强迫交互**：
  1. 受害者启动木马化后的 Signal、WhatsApp、Threema 或 Psiphon 等客户端时，应用完整保留原版加密聊天、语音通话或翻墙代理的全部正常交互界面与功能，目标在日常使用过程中完全无法察觉异常。
  2. 由于正版通讯软件本身就需要调用相机拍摄照片/视频、调用麦克风语音通话、读取联系人与短信验证码以及获取位置信息，受害者在毫无戒心的情况下，于安装阶段或运行时主动点击「允许」授予全部高危权限（样本甚至无需消耗任何昂贵的系统零日提权漏洞或 Root 套件；若设备为 Android API 23 以下则直接上报权限标识 `pr="111111111111"`）。
  3. 潜伏期间，攻击者还可通过 C2 指令 `PWS1` 在被控手机屏幕强行弹出钓鱼主题输入框，欺骗受害者输入账号密码凭据。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * EFF 技术专家 Cooper Quintin 指出，该攻击不依赖任何复杂或昂贵的漏洞利用（exploit），仅靠受害者下载安装常用通讯应用时亲手点击批准的应用权限即可生效；在端侧受控后，`PWS1` 指令还会在手机屏幕弹出钓鱼主题提示框（"alert with a phishing theme"），诱导受害者输入密码并回传 `PS=<victim's credentials>`。

#### 阶段 4：后台广播唤醒、全量数据回传与远控二次扩展

* **行为序列与强迫交互**：
  1. Pallas 通过多个 Android 广播接收器（具体 C2 通信逻辑位于 `com.receive.MySe`）及应用创建事件触发上线：首次通过 `ac=iu` 上报设备 IMEI、系统版本、厂商型号、运营商、Wi-Fi 连接状态、前后摄像头数量、应用版本、权限授权状态（`pr`）与是否存在通话录音功能（`ecr`）。
  2. 此后设备每 120 分钟向 `https://adobeair[.]net/<campaign_identifier>/add.php` 定时上报一次 GPS 经纬度（`ac=chkcm1`），并轮询 C2 返回以 `"~!"` 分隔的任务指令集。
  3. 根据指令，木马静默执行全维度窃密与监控：
     * **音视频暗中录制（`CAMG1` / `REC1` / `REC2`）**：静默调起前/后置摄像头拍照并上传；静默开启麦克风录制指定时长的 `.mp4` 环境录音（若麦克风正被占用则上报 `Microphone Already in use by another app`），或开关通话录音。
     * **加密通讯库与 OTP 窃取（`GALL1` / `WT1`）**：打包回传全部短信（含有效期内的 2FA/OTP 验证码与航班消费凭据）、通讯录（含受害者备注的银行卡 PIN 码与 Visa 卡号）、通话记录、Wi-Fi BSSID/SSID、浏览历史、账号列表，以及针对木马化 Telegram/WhatsApp/Threema/Primo 提取其聊天数据库与解密密钥（`WT1`）。
     * **主动短信发送与二次投毒（`SMS1` / `UPD1` / `DWN1`）**：向攻击者指定号码发送短信，或从攻击者服务器下载安装并执行额外应用更新或漏洞利用模块（`UPD1`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程后台静默执行）。

---

### 真实样本静态逆向与代码对抗特征

* **硬编码 AES 加密 C2 地址与公开示例代码密钥复用**：
  * 分析样本 `com.gbwhatsapp`（SHA-1 `ed4754effda466b8babf87bcba2717760f112455`）发现，所有 Pallas 样本将 C2 域名与路径硬编码为 AES 加密后的 Base64 字符串，密钥与 IV 直接沿用 StackOverflow Java AES 示例教程中的硬编码字符串：
    * AES Key：`Bar12345Bar12345`
    * AES IV：`RandomInitVector`
  * 密文与解密结果示例（行动标识 `wp9`）：
    * `krgbAdOUCGKEnuCRp5s+eE2eMWUktZQR64RBdkNoH/O0NFo9ByRTFhjqa2UX2Y9k` → `https://adobeair[.]net/wp9/add.php`
    * `krgbAdOUCGKEnuCRp5s+eA/hX2erfMp+49exa+8zoZgMlBICjGuOSqrvGRCjgrZ4` → `https://adobeair[.]net/wp9/upload.php`
* **C2 上线与心跳协议参数（`add.php`，`Content-Type: application/x-www-form-urlencoded`）**：
  * **初始设备信息上报（`ac=iu`）**：携带 `uid=<DeviceID>`、`imei=<DeviceID>`、`os=<ReleaseBuildVersion>`、`man=<ManufacturerModel>`、`op=<NetworkOperatorName>`、`wifi=<IsConnectedToNetwork>`、`cam=<NumberOfCameras>`、`ver=<versionOftheApp>`、`pr=<permisionsGranted>`、`idt=<CurrentDate>`、`ecr=<ExistAcall_record>`。
  * **权限校验与定位轮询（`ac=chkcm1`）**：携带 `uid` 与 `pr`（权限充足为 `"1"`，不足为 `"0"`，Android API < 23 为 `"111111111111"`），每 120 分钟附带 `alt=<Latitude>&long=<Longtitude>`。
* **Pallas 支持的完整 C2 指令表（响应由 `"~!"` 分隔）**：

| 指令 | 功能描述 | 回传状态接口参数 |
| :--- | :--- | :--- |
| `GALL1` | 全量收集短信、通话记录、联系人、Wi-Fi、账号等并打包 ZIP 或 `.db` 上传 | `upload.php` |
| `REC1` | 静默调用麦克风录制指定时长 `.mp4` 音频并上传（占用时回报冲突状态） | `ac=REPX&uid=<Device_ID>&RP=Microphone Already in use by another app` |
| `REC2` | 开启或关闭通话录音功能 | — |
| `CAMG1` | 使用前置或后置摄像头拍照并上传至 C2 | `upload.php` |
| `WT1` | 若为木马化 Telegram、WhatsApp、Threema 或 Primo，提取其聊天数据库与解密密钥 | `upload.php` |
| `PWS1` | 弹出钓鱼主题弹窗窃取受害者账号密码并外传 | `ac=PPWS&uid=<Device_ID>&PS=<victim's credentials>` |
| `SMS1` | 向攻击者指定号码发送短信（报告亦指出该表内曾误将本地外存 `.Temp/srec` 录音分支并列标为 `SMS1`） | `ac=REPX&uid=<Device_ID>&RP=SMS sent to<destinationAddress>` |
| `UPD1` | 从攻击者服务器下载应用更新包并尝试执行 | `ac=REPX&uid=<Device_ID>&RP=Update Procedure Executed` |
| `DWN1` / `UPF1` / `DELF1` | 向设备下发文件、上传指定文件、删除指定文件 | `RP=File Uploaded To Target` / `File Deleted` |
| `GFILE1` | 上传被木马应用访问过的文件与目录访问日志（首行标记 `MIAMO`） | `upload.php` |
| `PRM1` / `SHPR` | 检查 Android 版本与当前权限；打包上传应用 `shared_pref` 目录 | `ac=GTMBF&TFX=<string>` |
| `SILF` / `SIFO` | 将单张 Bitmap 或整个目录图片转换为 JPG 上传 | `ac=GTMBF&TFX=<string>` |
| `SPLT1` / `ZDIR1` | 拆分大文件至 `.Temp/spd/`；将指定目录打包 ZIP 上传 | `RP=<fileName> Splitted` |

* **窃密数据结构化编码格式（`upload.php`）**：
  * 通过 `multipart/form-data`（`boundary=*****`）上传至 `upload.php?test=<app_id>&op=<op_id>&rn=<>&extra=<>&extra2=<>[&FLS=<>&RLD=<>]`。
  * `.db` 文件每行以 `"*#@"` 开头后接 Base64 编码内容，解码后遵循 `<DataType><separator>[<field>...]`，包含 10 类标准数据类型标识：`A0X01`（SMS）、`A0X02`（Contacts）、`A0X03`（Calls）、`A0X04`（Installed package）、`A0X05`（Browsing History）、`A0X06`（Bookmarks）、`A0X07`（WiFi）、`A0X08`（Accounts），以及文件目录访问日志 `MIAMO` / `D` / `F`。
  * 值得注意的是，Pallas 与 Dark Caracal 使用的 Windows 木马 Bandook RAT 同样采用 `"~!"` 作为指令分隔符（CrossRAT 则使用 `$#@` 与 `&&&`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Dark Caracal: Global Cyber-Espionage Campaign and Pallas Android Implant Report - Lookout & EFF](https://info.lookout.com/rs/051-ESQ-475/images/Lookout_Dark-Caracal_srr_20180118_us_v.1.0.pdf)
  * [Dark Caracal Targets Android Smartphones via Trojanized Signal and WhatsApp Permissions](https://www.csoonline.com/article/564323/dark-caracal-hacking-group-targets-android-smartphones.html)

# [APT] HenBox间谍木马伪装安卓系统设置与小米插件及免费VPN并装入真应用掩护窃取通话录音案

* **攻击类型**：APT 定向移动间谍软件 / 第三方应用商店投毒与真应用捆绑掩护（Masquerading & Embedded Decoy APK）× 高危设备与通讯权限滥用
* **活跃时间与地区**：2015 年至少起持续活跃至 2018 年（2016 年 4–5 月捕获早期嵌包样本，2017 年下半年样本量显著上升，2018 年 1 月 3 日捕获新版变体，2018 年 3 月 13 日由 Palo Alto Networks Unit 42 公开披露）；主要针对中国西北新疆维吾尔自治区维吾尔族用户及小米（Xiaomi / MIUI）设备，其底层基础设施与至少 2015 年起针对东南亚政治主题（含缅甸、中国台湾等地）的 Windows 定向攻击活动高度重合；AutoFocus 累计识别近 **200** 个 HenBox 样本（报告完整披露 **50** 个核心 APK SHA-256 哈希，且半数以上共享 C2 IP `47.90.81[.]23`）。
* **涉事软件与样本**：
  * **恶意家族与关联工具**：`HenBox`（Android 间谍木马），关联同伙使用的 Windows 家族 `PlugX`、`Zupdax`、`9002`、`Poison Ivy`；内置自定义提权工具 `sux`（复用 `com.koushikdutta.superuser` 代码）、`BusyBox` ELF、百度定位 ELF 及本地库 `libloc4d.so`。
  * **伪装包名与显示名称**：
    * 系统/备份类伪装：`com.android.henbox`（`DroidVPN`、`Backup`、`备份`、`WJ VPN`、`Uyghurche Kirguzguch`）、`cn.android.setting` / `cn.android.seting`（仿冒官方 `com.android.settings`，显示为 `设置` / `Backup` / `Setup`、`islamawazi`、`爱奇艺` / `IQIYI`、`无秘` / `No secret`、`探探` / `Explore`、`uyhl`）、`com.android.vivibox`（`备份` / `备份服务`）、`com.android.cicibox`（`备份服务`）、`com.android.webbox`（`备份服务`）、`com.jrzheng.supervpn.view`（`SuperVPN`）。
  * **内嵌释放的诱饵正版/关联应用**：`DroidVPN`（官方 VPN 客户端）、`com.ziipin.software`（`Emojicon` 维吾尔语输入法键盘）、`com.apps.amaq`（`Amaq Agency`）、`com.example.ourplayer`（`islamawazi` 媒体播放器）；另有约三分之一样本内嵌无效或损坏载荷（如仅 3 字节字符串 `"ddd"`、`"333"`）。
  * **分发站点与 C2 基础设施**：第三方应用商店 `uyghurapps[.]net`（搭载老旧 Windows 32 位 Apache Web Server，疑遭未修补漏洞替换合法 APK）；核心 C2 包括 `47.90.81[.]23`、`222.139.212[.]16`、`lala513.gicp[.]net`、`59.188.196[.]172`、`60.191.57[.]35`、`222.239.91[.]30`、`cdncool[.]com`（及 `dns.cdncool[.]com`）、`www3.mefound[.]com`、`www5.zyns[.]com`、`w3.changeip[.]org`、`work.andphocen[.]com` / `andphocen[.]com`、`w3.ezua[.]com`、`logitechwkgame[.]com`、`admin.nslookupdns[.]com`、`tcpdo[.]net` / `3w.tcpdo[.]net`、`md5c[.]net` / `jackhex.md5c[.]net`、`up.outhmail[.]com` / `outhmail[.]com`、`queryurl[.]com`（`update.` / `re.` / `mail.`）、`adminsysteminfo[.]com` / `info.adminsysteminfo[.]com`（另有未见公开恶意活动但同注册人关联域名 `linkdatax[.]com`、`csip6[.]biz`、`adminloader[.]com`、`gooledriveservice[.]com`、`appupdatemoremagic[.]com`）。
  * **高危权限与监听能力**：定位、网络状态、短信读取/拦截（注册为传入短信处理器）、通话记录与外呼号码监听（专门捕获 `+86` 前缀号码）、通讯录、摄像头（含关闭拍照快门音能力）、麦克风与传感器录音/采集、跨应用数据库提权读取（`su`）。
  * **核心样本 SHA-256 哈希**：
    * DroidVPN 伪装样本（2016-05，`uyghurapps[.]net`，`com.android.henbox`）：`0589bed1e3b3d6234c30061be3be1cc6685d786ab3a892a8d4dae8e2d7ed92f7`（2,740,860 字节）
    * 维吾尔语输入法嵌包样本（2016-04，`com.android.henbox` -> 内嵌 `com.ziipin.software`）：`fa5a76e86abb26e48af0b312f056d24000bc969835c40b3f98e5ca7e301b5bee`
    * 系统设置伪装 + Amaq 嵌包样本（2017-05，`cn.android.setting` -> 内嵌 `com.apps.amaq`）：`1749df47cf37c09a92b6a56b64b136f15ec59c4f55ec835b1e569c88e1c6e684`
    * 系统设置伪装 + Islamawazi 嵌包样本（2017-06，`cn.android.setting` -> 内嵌 `com.example.ourplayer`）：`4d437d1ac29b1762cc47f8094a05ab73141d03f9ce0256d200fc691c41d1b6e7`
    * 报告重点剖析样本（`com.android.henbox` / `备份 (Backup)`，C2 `mefound[.]com`）：`a6c7351b09a733a1b3ff8a0901c5bdefdc3b566bfcedcdf5a338c3a97c9f249b`
    * 2018-01-03 新版变体（`com.android.henbox` / `备份 (Backup)`，支持 13 款主流通讯应用窃密）：`07994c9f2eeeede199dd6b4e760fce371f03f3cc4307e6551c18d2fbd024a24f`
    * 其余 IOC 样本（含 `com.android.vivibox` / `com.android.cicibox` / `com.android.webbox` / `com.jrzheng.supervpn.view` / `cn.android.setting` 等）：`446734590904c5c44978e4646bbbc629d98236c16e29940b32100c1400aebc88`、`ea0786bfe145d8c763684a2fdf2eb878da29c1b6ae5aacd1a428c9ffead4bad8`、`16bb6ff97999b838a40b66146ff4c39b9c95906f062c6fe1e3077e6e30171a4d`、`0fa384198ae9550e008e97fa38e8a56c4398fc91e12eddba713966bfed107130`、`e835e4907c9ff07a3a8281530552eaed97d9dea5b182d24a8db56335bad5213d`、`9192602e5a3488c322025991ca7abcbdc8f916e08f279004a94cec8eb9f220b4`、`9b57ab06650a137a5962b85ca9ae719e9c3956d68938a6a2425dffe8d152941a`、`7bf0e70fb4ffca19880fecdeb7e7e5d0fb4681064a98c71056cbb29c80ed6119`、`51cfc1a658e63624706a6bb2ed2baa63c588e7ce499bd116a3d5752743fefb54`、`3417899195780c8186356d49bc53b600b3b0e49aae83d9aeb27e518b6964be04`、`f0fd8c5f4487df7592e5b7fa02f19f23d3ad43f5aaab84257cc560bf5ea76f1e`、`a6c1da9559d72563848802ed14a7421515009c2a0ffb85aab74c6e42584c222d`、`bf0ab0362ee39191587921b75ab92bf6da12e377dbfdf4f7a053c1217841bdfc`、`f5abd5e7e325f16df3e96ff55a19ebf524f40f9ade76003355eb1d68bc084006`、`201eca94a9e8023d021a2b4a1517c4e46cd01e3be323bc46660c1c6f42aa6abf`、`7b7887d4ad7cab0c53d6f8557bbdf616985f3434ba536a5683f6fba604151d04`、`4eb768b52b687de49c7da8845bbd7671e2e076fe64bf23596a409108ef3fbbbc`、`a7cfae9b12542b293d8265770a10946d422736d6f716af17f7b963603e422c51`、`3c2109adf469bfc6c320ac824355f97a2b0f5ff01891d1affcd1a5b017c97195`、`2a7e456d2700ba13af48efdcf1f699bf51b6901a3ba5c80c009aaaca86235e5d`、`3d525435cbd88b4f1f97e32e2c6accf7855f4cc576ecbd87ad05a05ddd2d2f79`、`5a999904b2f03263a11bcc077ad179333b431fb9e6e8090f371d975ba188e55e`、`4d1e37e5840e8a4d5ae0f60cf33c593f595af200fbf998c3af809fd0c225c475`、`3cce965887d4677069cb9160d7c7c122087a5f434e095a9f0848c3e838bca9f5`、`8095cf4f6aec1983bd9f81ca85c1b27415e200b315f757613afb4f0334c99f0b`、`b098be6fd1859ee70ef123c59d5e2a1db435f990c9378b41af0c005f76ba24f2`、`56c1e23b12e83573440019084b9ce39f8f5ddd9d6de51edaf1f83e020fc648a0`、`75fef2a0f05ae2ad971b01041fd3ed5ceacce306d78930bc2eba190c39799bc7`、`a3deca8203792d4b34242e8f5d0f7e2e3d054f08d74885ab7ff6f3a6f4b2578a`、`77b6e8cd1e6de9ee22bf0e9d735089ae24134ab955f0975d4febc9ed6b60af38`、`9f8909b1615aaa0fed38ad27162ccf3437e2eaa59cb0c990261c866f075c4113`、`7ffc1afd5749e7731f4161a6348205555e5892f1bd3446b6d0c5e7bbaa5917e3`、`a1644194faac76a1d49fd96b875a3f9026993e9f21f6dbc50dc59aeb5e7dac4b`、`2e4aa7777ba449071b90c0c13b803ddf6c6f10576eb9806acde6c3d1391db463`、`af2d44e36cc28727e29b0d9aecb4b17534a195faacbf4192ce1483a9bde65edc`、`5010236b481d8d2ebc45ee95154f10ffbb317eced86401486f63276520049896`、`8de4e886b69046c2942e26d8b2f436695ca27060f6a74c797c620502f87887c9`、`fed084773542120fe77b880fc136bd20979cddc286b75b651d01aa6e32234b2d`、`43ce0c3e63de64f032ea7d4ca77c4b40b86d57e1d237f771b21c1f9c8f41eafb`、`6e1812f7bf313552bc60b6be5b46bdfd44582775e3cb19cf6a231a903aec508b`、`7774432c67f3d3688a1a1b21edc0a73d9d47990cc1f132663b0010ff4bbd6e87`、`59ca2754279d9cba40334c35907e2e1fc6fd2888b2c180e5b0b8d73accbb40f2`、`2c5934db000a2838d42cf705453e29d16f4d4bb462fa65e134ce78b4266cefee`、`e326501a0fb15bf19ac135f501b84caa2587d1fb2cad9e034f1756898686dab4`、`14f715228acff7d8bad057e4bf996635d76ab41ae25ca8a3f90196caeb241446`、`2be931f008a9ea62aa35091eb9a5629824e81499ce7a5219101ccd39a02ecdec`、`51db059a833377666f92f64ae1e926b83da8821876c66949e320b55c1a929ff8`、`dee79253deaaa57af0fddb2c8ec5d4cc0546dfe3c1d05c2916a44a37eef3d9f8`、`ec2e060ac633978b9b700aa95784255b9796f4fb51c188b1c79d5947df07bf98`、`ae5598ccb3f2f31d2ec967808988a47d6ce4d1cd5e6808d1194ee93c6400039c`、`6f5e7f6ca2f25667d5fe55d7e8ec1b816d6db8b31cb28dff43b4f2f73d70ecdb`（以及其余完整列于 IOC 表的 `cn.android.setting`/`com.android.henbox` 变体，共 50 条）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方商店投毒与精准主题选品（接触与引流）

* **行为序列与强迫交互**：
  1. **第三方应用商店替换合法安装包**：由于中国大陆缺乏官方 Google Play 生态且第三方安卓市场普及，攻击者专门盯上面向维吾尔族用户的第三方安卓应用商店 `uyghurapps[.]net`。该站运行于存在未修补漏洞隐患的 Windows 32 位老旧 Apache Web Server 上，攻击者在 2016 年 5 月前将站内原本提供下载的 `DroidVPN` 安装包替换为同外观的恶意 HenBox APK（`0589bed1...`），而页面文字、截图、二维码及界面风格保持原样。
  2. **按受众热点“应时选壳”**：除 `DroidVPN` 外，攻击者在 2016–2017 年间持续挑选目标群体高频使用或关注的本地工具及应用作为伪装壳与内嵌诱饵：
     * **2016 年 4 月**（`fa5a76e8...`）：首次出现嵌包手法，外层包名 `com.android.henbox` 显示为维吾尔语输入法名称 `Uyghurche Kirguzguch`，内部嵌入正版 `com.ziipin.software`（`Emojicon` 维吾尔语键盘）。
     * **2017 年 5 月**（`1749df47...`）：外层包名伪装为近似安卓系统设置的 `cn.android.setting`（高仿官方 `com.android.settings`），显示为 `设置 (Backup)` 并采用通用绿色 Android 机器人图标，内部却嵌入 `com.apps.amaq`（`Amaq Agency` 新闻应用）。
     * **2017 年 6 月**（`4d437d1a...`）：沿用 `cn.android.setting` 包名，内外应用名均设为 `islamawazi`，内嵌媒体播放器 `com.example.ourplayer`。
     * **其余活跃伪装主题**：还涵盖 `SuperVPN`（`com.jrzheng.supervpn.view`）、`WJ VPN`、`爱奇艺`（`IQIYI`）、`无秘`（`No secret`）、`探探`（`Explore`）、`备份`（`Backup`）及 `备份服务`（`Backup service`）。Unit 42 指出全部 HenBox 样本均未在 Google Play 上架，除第三方商店外还可能经论坛、网盘或邮件附件定向投递。
* **真实诱骗原话 / 界面文案**：

> **【uyghurapps[.]net 第三方商店 DroidVPN 下载页描述（报告引述）】**
> * `"helps bypass regional internet restrictions, web filtering and firewalls by tunneling traffic over ICMP."`（“通过 ICMP 隧道传输流量，帮助绕过地区网络限制、网页过滤与防火墙。”）
>
> **【第三方商店页面可见信息与伪装应用名称】**
> * 商店页面展示维吾尔语应用说明栏「ئىشلىتىش چۈشەندۈرۈلۈشى」（使用说明）及下载按钮「چۈشۈرۈش」（下载），标注版本 `1776`、大小 `2.1 MB`。
> * 恶意样本使用的桌面诱骗应用名：`DroidVPN`、`SuperVPN`、`WJ VPN`、`Uyghurche Kirguzguch`、`设置`（`Backup` / `Setup`）、`备份`、`备份服务`、`islamawazi`、`爱奇艺`、`无秘`、`探探`。

![阶段 1 实景（报告原图）：uyghurapps[.]net 第三方应用商店中的 DroidVPN 下载页面，包含二维码、官方界面预览图、2.1 MB 安装包下载链接与维吾尔语使用说明](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--3d78b5de57_61b18036.png)

#### 阶段 2：诱导侧载与“双包释放”正版应用掩护（诱导进入与下载/侧载）

* **行为序列与强迫交互**：
  1. **绕过官方商店审核诱导侧载**：受害者在 `uyghurapps[.]net` 等非官方渠道下载被替换的恶意 APK 后，需在 Android 系统中手动完成侧载安装，并在安装阶段授予联系人、短信、通话、定位、摄像头与麦克风等大范围清单权限。
  2. **启动即释放内嵌正版 APK 消除疑虑**：对于带有效载荷（约占样本三分之二）的 HenBox 变体，该恶意应用将完整的正版 APK（如官方 `DroidVPN` 或维吾尔语输入法 `Emojicon`）作为资源（Asset）预先打包进母体 APK 内。受害者安装并点击打开 HenBox 后，恶意母体立即在前端拉起内嵌正版应用的安装流程，使用户最终在手机上获得功能完全正常的 `DroidVPN` 或对应应用，从而彻底消除“下错假包”的怀疑；而在其余约三分之一样本中，内嵌对象则为损坏文件或仅 3 字节的占位文本（`"ddd"`、`"333"`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗诱导话术，前端直接拉起内嵌正版应用安装器以原版界面交付使用体验。

#### 阶段 3：伪装系统名称隐藏桌面入口与多维触发驻留（端内强迫交互与权限授权/隐匿）

* **行为序列与强迫交互**：
  1. **桌面名称与图标双层拟态/隐身**：根据设备系统语言环境不同，部分 HenBox 变体在 Android 应用抽屉中沿用与官方 `DroidVPN` 完全一致的蓝盾图标（或系统通用绿色 Android 机器人图标），并将名称切换为 `Backup`、`备份`、`备份服务` 或 `设置`（`Setup`），其启动 Activity `com.android.henbox.MainActivity` 在 `AndroidManifest.xml` 中配置了 `android:excludeFromRecents="true"` 与透明主题 `@android:style/Theme.Translucent`，启动后即隐去可见痕迹并从最近任务列表消失。
  2. **小米（Xiaomi / MIUI）与反模拟器校验**：用户点击图标触发 `onCreate()` 后，或系统发生特定广播事件时，代码先检测设备制造商是否为 Xiaomi 或是否运行 MIUI 系统，并校验当前是否处于分析模拟器环境。
  3. **多系统广播与小米智能家居事件唤醒**：除用户手动点击外，HenBox 静态/动态注册了多类系统广播接收器（`BootReceiver` 与 `TimeReceiver`），包括开机完成（`BOOT_COMPLETED`）、系统重启（`restart`）、SIM 卡状态变更（`SIM_STATE_CHANGED`）、新应用安装（`PACKAGE_INSTALL` / `PACKAGE_ADDED`）、时间变更（`ACTION_TIME_CHANGED`）、网络连接变化（`CONNECTIVITY_CHANGE`），以及罕见的小米智能家居 IoT 告警广播 `com.xiaomi.smarthome.receive_alarm`——可借小米智能家庭生态设备通知作为外部触发器唤醒恶意服务。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**（依据 Unit 42 对设备侧显示名称的披露）
> * 恶意程序在手机桌面启动器中分别以正版工具名（如 `DroidVPN`）或系统功能词（如 `Backup`、`备份`、`备份服务`、`设置`、`Setup`）呈现，搭配对应正版图标或 Android 默认机器人图标，使受害者误认为其是合法 VPN 或手机自带系统组件。

![阶段 3 实景（报告原图）：伪装为 DroidVPN 的 HenBox 恶意应用（com.android.henbox）安装后在 Android 应用启动器中以完全相同的图标与名称呈现](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--3d78b5de57_f428421f.png)

![阶段 3 实景（报告原图）：另一 HenBox 变体在 Android 应用启动器中以通用绿色 Android 机器人图标与「Backup（备份）」名称伪装为系统工具](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--3d78b5de57_355a1d56.png)

#### 阶段 4：静默提权与跨应用深度窃密（窃密、盗刷与收割）

* **行为序列与强迫交互**：
  1. **后台服务隐藏并加载原生 ELF 与动态 DEX**：无论是启动器点击还是广播唤醒，最终均拉起核心后台服务隐藏自身，加载原生 ELF 库解析系统日志与进程列表以收集设备软硬件及已装应用环境信息，并加载由百度生成的定位 ELF 库持续追踪设备位置。
  2. **定向外呼监听、短信拦截与无声偷拍录音**：程序专门设置监听器，捕获所有带有 `+86`（中国大陆国际区号）前缀的去电号码；同时解密并部署附加 Dalvik DEX 文件，将自身注册为传入短信处理程序以拦截 SMS，调用内置 BusyBox 工具集，并具备调用手机摄像头拍照/录像、启用麦克风录音以及**关闭相机拍照快门提示音**的能力。
  3. **借助 `sux` 提权工具跨库窃取即时通讯与社交聊天记录**：若首次运行且路径不在 `/system/app` 下，则通过 `libloc4d.so` 加载自定义提权二进制 `sux`（融合 `com.koushikdutta.superuser` 代码）执行特权命令，直接读取第三方通讯应用私有 SQLite 数据库与敏感数据并回传 C2：
     * 早期样本（如 `a6c7351b...`）重点收割 **Voxer Walkie Talkie Messenger**（`com.rebelvox.voxer`，直查 `/data/data/com.rebelvox.voxer/databases/rv.db`）与 **微信（WeChat）**（`com.tencent.mm`）。
     * 2018 年 1 月新版变体（`07994c9f...`）大幅扩充目标清单至 **13 款通讯与社交软件**：`WhatsApp Messenger`（`com.whatsapp`）、`Telegram`（`org.telegram.messenger`）、`Facebook`（`com.facebook.katana`）、`Twitter`（`com.twitter.android`）、`LINE: Free Calls & Messages`（`jp.naver.line.android`）、`Coco`（`com.instanza.cocovoice`）、`BeeTalk`（`com.beetalk`）、`TalkBox Voice Messenger - PTT`（`com.gtomato.talkbox`）、`Viber Messenger`（`com.viber.voip`）、`MOMO陌陌`（`com.immomo.momo`）、`Messenger – Text and Video Chat for Free`（`com.facebook.orca`）、第三方商店版 `Skype`（`com.skype.rover`）以及 `com.pugna.magiccall`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程在后台服务、系统广播与 `su` 提权层静默执行）。

---

### 真实样本静态逆向与代码对抗特征

* **透明隐身启动入口（`AndroidManifest.xml`）**：通过设置透明主题与排除在最近任务外，避免启动后在系统任务视图留下界面痕迹：
  ```xml
  <activity
      android:excludeFromRecents="true"
      android:label="@string/app_name"
      android:name="com.android.henbox.MainActivity"
      android:theme="@android:style/Theme.Translucent">
      <intent-filter>
          <action android:name="android.intent.action.MAIN"/>
          <category android:name="android.intent.category.LAUNCHER"/>
      </intent-filter>
  </activity>
  ```
* **多广播唤醒与小米 IoT 定向触发器**：静态声明 `BootReceiver` 与 `TimeReceiver`，覆盖系统重启、SIM 卡变动、应用安装、网络切换及小米智能家居告警事件：
  * `BootReceiver`：`android.intent.action.BOOT_COMPLETED`、`android.intent.action.restart`、`android.intent.action.SIM_STATE_CHANGED`、`android.intent.action.PACKAGE_INSTALL`、`android.intent.action.PACKAGE_ADDED`、`com.xiaomi.smarthome.receive_alarm`
  * `TimeReceiver`：`android.intent.action.ACTION_TIME_CHANGED`、`android.intent.action.CONNECTIVITY_CHANGE`
* **多层混淆与资产释放架构**：绝大多数样本包含多个通过 JNI 交互的原生 ELF 库与附加 Dalvik DEX 组件，普遍采用单字节 XOR 或 ZIP/Zlib 压缩包裹 RC4 加密混淆；其中 `libloc4d.so` 负责解包运行 `sux` 提权工具与 C2 通信；部分样本将完整正版 APK（如 DroidVPN、Emojicon、Amaq Agency、islamawazi）直接封装在 APK `assets` 中作为运行期释放诱饵。
* **Voxer 聊天库 SQLite 定向窃密查询语句（提取自样本 `a6c7351b...`）**：打开 `/data/data/com.rebelvox.voxer/databases/rv.db` 后执行如下 SQL 联合查询提取聊天时间戳、发送者、正文与用户资料：
  ```sql
  select messages.timestamp, messages.sender, messages.body, profiles.first || profiles.last, profiles.profile_username
  from messages, conversations left join profiles on messages.sender=profiles.username
  where messages.thread_id=conversations.thread_id
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [HenBox: The Chickens Come Home to Roost](https://unit42.paloaltonetworks.com/unit42-henbox-chickens-come-home-roost)

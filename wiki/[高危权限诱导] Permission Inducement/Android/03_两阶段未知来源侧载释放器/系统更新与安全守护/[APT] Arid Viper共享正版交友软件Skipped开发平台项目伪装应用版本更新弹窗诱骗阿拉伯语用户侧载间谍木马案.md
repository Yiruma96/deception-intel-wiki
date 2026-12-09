# [APT] Arid Viper共享正版交友软件Skipped开发平台项目伪装应用版本更新弹窗诱骗阿拉伯语用户侧载间谍木马案

* **攻击类型**：APT 移动间谍软件攻击（共享/滥用正版应用开发平台工程 + 伪装应用版本更新诱导侧载 + 原生库屏蔽系统安全通知窃密）
* **活跃时间与地区**：至少自 2022 年 4 月起持续活跃（Cisco Talos 报告发布于 2023 年 10 月 31 日；关联 `Skipped` 的 Firebase 数据库最早于 2021 年 8 月 9 日在被动 DNS 中被观测到，Arid Viper 恶意软件自 2022 年 11 月 11 日起接入该基础设施；关联 YouTube 教程投递账号创建于 2022 年 3 月 17 日，至报告发布时该视频约有 50 次观看；关联德国公司及应用生态跨度为 2019 年 1 月至 2023 年 7 月） · 主要面向中东与北非阿拉伯语 Android 用户（教程视频采用黎凡特方言阿拉伯语配音；Talos 指出 Arid Viper 被认为位于加沙，但尚无证据证明或反驳本活动与巴以冲突有关） · 关联正版及模拟交友生态规模：`SKIPPED - Chat, Match & Dating` 在 Google Play 下载量达 5 万+（50K），`Joostly - Dating App! Singles` 在 Google Play 下载量达 1 万+（10K）；关联发布商 `NYUTAINMENT PTE. LTD` 于 2022 年 1 月因运营使用虚构资料的网站与应用被柏林地方法院下达禁止令（Cease and Desist orders）
* **涉事软件与样本**：
  * **恶意家族与伪装应用**：`Arid Viper`（APT-C-23）定制 Android RAT / 移动间谍软件，伪装名称 `Skipped_Messenger`（应用界面标题 `Skipped Messenger`，伪造版权 `© 2022–2023 Google Inc. All rights reserved`）；二阶段伪装更新包 `.whatsapp-update.apk`（重命名为 `whatsapp-update.apk`）、`.messenger-update.apk`（`messenger-update.apk`）、`.google-play-update.apk`（`google-play-update.apk`）、`.instagram-update.apk`（`instagram-update.apk`），以及 `Update Services.apk`、`signal.apk`
  * **恶意包名**：`com[.]dem[.]aitim[.]Skipped_Messenger`、`com[.]pen[.]lime[.]Skipped_Messenger`、`com[.]apps[.]sklite`
  * **恶意样本 SHA-256（15 个）**：
    * `ee7e5bd5254fff480f2b39bfc9dc17ccdad0b208ba59c010add52aee5187ed7f`（`com[.]dem[.]aitim[.]Skipped_Messenger`）
    * `9a7b9edddc3cd450aadc7340454465bd02c8619dda25c1ce8df12a87073e4a1f`（`com[.]pen[.]lime[.]Skipped_Messenger`）
    * `8667482470edd4f7d484857fea5b560abe62553f299f25bb652f4c6baf697964`（`com[.]apps[.]sklite`）
    * `d5e59be8ad9418bebca786b3a0a681f7e97ea6374f379b0c4352fee1219b3c29`
    * `D69cf49f703409bc01ff188902d88858a6237a2b4b0124d553a9fc490e8df68a`
    * `1b6113f2faf070d078a643d77f09d4ca65410cf944a89530549fc1bebdb88c8c`
    * `57fb9daf70417c3cbe390ac44979437c33802a049f7ab2d0e9b69f53763028c5`
    * `f91e88dadc38e48215c81200920f0ac517da068ef00a75b1b67e3a0cd27a6552`
    * `a8ca778c5852ae05344ac60b01ad7f43bb21bd8aa709ea1bb03d23bde3146885`
    * `fb9306f6a0cacce21afd67d0887d7254172f61c7390fc06612c2ca9b55d28f80`
    * `682b58cad9e815196b7d7ccf04ab7383a9bbf1f74e65679e6c708f2219b8692b`
    * `e0e2a101ede6ccc266d2f7b7068b813d65afa4a3f65cb0c19eb73716f67983f7`
    * `f15a22d2bdfa42d2297bd03c43413b36849f78b55360f2ad013493912b13378a`
    * `ee98fd4db0b153832b1d64d4fea1af86aff152758fe6b19d01438bc9940f2516`
    * `33ae5c96f8589cc8bcd2f5152ba360ca61f93ef406369966e69428989583a14e`
  * **关联正版/模拟交友应用及开发者实体**：
    * `Skipped GmbH`（德国 Flensburg，2023-02-13 成立，VAT: `DE328073875`；同系德国实体 `Dateed GmbH` 2020-07-03、`Pyramids Media GmbH` 2019-01-28）：分发 `Meeted/Joostly`（iOS）、`VIVIO`（iOS）、`Joostly`（Android）、`SKIPPED - Chat, Match & Dating`
    * `Adx Consulting DSO-IFZA`（阿联酋迪拜 Silicon Oasis）：分发 `VIVIO`（Android）
    * `QUVY CORE PTE. LTD`（新加坡，2023-05-26 成立，VAT ID: `202320706D`）：分发 `Meeted`（Android）
    * `NYUTAINMENT PTE. LTD`（新加坡，2022-03-31 成立，VAT ID: `202210925E`）：分发 `Balou`（Android）、`Joula`（Android）
    * `Dream DDF FZ-LLC`（阿联酋迪拜）：分发 `Meetey`（Android）
    * 上述应用对应同模板官网域名：`skipped[.]at`、`balou[.]app`、`meeted[.]de`、`lovbedo[.]com`、`skpd[.]app`、`isingles[.]app`、`joula[.]app`、`hellovy[.]app`、`meetey[.]app`、`vivio[.]app`、`imatched[.]app`、`skipped[.]us`、`meeted[.]app`
  * **C2 与恶意下载基础设施**：`luis-dubuque[.]in`、`haroldramsey[.]icu`、`danny-cartwright[.]firm[.]in`、`conner-margie[.]com`、`junius-cassin[.]com`、`hxxps[://]orin-weimann[.]com/abc/Update%20Services[.]apk`、`hxxps[://]jack-keys[.]site/download/okOqphD`、`hxxps[://]elizabeth-steiner[.]tech/download/HwIFlqt`、`hxxps[://]orin-weimann[.]com/abc/signal[.]apk`（多采用 `ALFA TEaM Shell` 运维）；共用 Google Firebase 后端 `hxxps[://]lightroom-61eb2[.]firebaseio[.]com/` 与 `hxxps[://]skippedtestinapp[.]firebaseio[.]com/`
  * **高危权限与系统操控能力**：录音、读取通讯录、禁用锁屏（Disable Keyguard）、读取通话记录、收发及读取短信、查看与修改 Wi-Fi 设置、杀死后台应用、读取外部存储、调用相机拍照与录像、获取运行中任务列表、无通知下载文件、创建系统弹窗（Create system alerts）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：共用正版应用 Firebase 工程与交友应用矩阵铺垫

* **行为序列与强迫交互**：
  1. 自 2021 年起，攻击者在关联 Google Firebase 账号下测试并孵化多款非恶意或半商业化移动 APK；其中正版在线交友应用 `Skipped`（应用商店名为 `SKIPPED - Chat, Match & Dating`）所使用的 Firebase 数据库域名最早于 2021 年 8 月 9 日见于被动 DNS 记录。
  2. 2022 年 11 月 11 日起（已远超 Firebase 数据库创建初期仅 30 天的测试模式公开窗口期，且 Talos 未发现该 Firebase/Google Cloud 项目遭外部攻破的公开证据），Arid Viper 开发的恶意软件直接接入与正版 `Skipped` 完全相同的 Firebase 项目与后端数据库，并在控制台生成了独立的一套 API Key 与 Client Application ID 凭据。
  3. 围绕核心主体德国 `Skipped GmbH`，关联网络同时注册运营 `skipped[.]at`、`meeted[.]de`、`vivio[.]app`、`joula[.]app` 等十余个采用完全相同页面模板的约会应用站点，分别由德国、新加坡、阿联酋迪拜主体上架至 Google Play 与 Apple App Store，多数应用内置无法线下见面的虚拟对话并在聊天中断时引导用户购买“金币（coins）”。Arid Viper 沿用其一贯的“蜜罐（honey trap）”交友诱骗思路，在恶意样本名称（`Skipped_Messenger`、`sklite`）与启动界面中直接复用正版 `Skipped` 的品牌名称与情侣相拥背景图，为后续诱导降低用户防备。
* **真实诱骗原话 / 界面文案**：

> **【关联正版交友应用商店宣传与登录页文案】**
> * `"Chat. Match. Dating."`（聊天。匹配。约会。）
> * `"SKIPPED - Start the journey of your Life"`（SKIPPED——开启你的人生之旅）
> * `"Discover new people in the match game."`（在匹配游戏中发现新朋友。）
> * `"Chat with whoever you want."`（随心与任何人畅聊。）
> * `"Find interesting contacts in your area"`（发现你所在区域的有趣联系人）
>
> **【关联模拟交友官网页脚服务说明文案（`meeted[.]de`）】**
> * `"The minimum age for using Meeted is 18 Years. This website provides a chat service for virtual flirting and imaginative conversations. This website uses fictitious profiles with which face-to-face meetings are not possible. The price per message varies depending on the payment method."`（使用 Meeted 的最低年龄为 18 岁。本网站提供用于虚拟调情与想象对话的聊天服务。本网站使用无法进行线下见面的虚构个人资料。每条消息的价格因支付方式而异。）

![阶段 1 实景（报告原图）：正版交友应用 Skipped 在 Google Play 商店展示的四联宣传图与界面预览](../../../../assets/report_screenshots/p1_perm/blog-talosintelligence-c-7a7c4e0ade_29b51a08.png)

![阶段 1 实景（报告原图）：关联模拟交友网站 meeted[.]de 页脚服务性质声明与新加坡公司版权信息](../../../../assets/report_screenshots/p1_perm/blog-talosintelligence-c-7a7c4e0ade_32138253.png)

#### 阶段 2：教程视频引流与伪装“应用更新”链接投递

* **行为序列与强迫交互**：
  1. 攻击者通过定向联系向阿拉伯语 Android 目标发送一份托管在 YouTube 等视频分享平台上的“应用使用教程视频”链接（Talos 发现其中一个专项投递账号建于 2022 年 3 月 17 日，仅发布过 1 条视频，至报告发表时观看约 50 次）。
  2. 视频中由一名讲黎凡特方言（Levantine dialect）的阿拉伯语配音者出声讲解，分步展示应用的各项功能与操作方式，配合正规应用视觉建立可信度。
  3. 攻击者在视频简介（description）中嵌入下载 URL，或直接向目标发送伪装为交友应用（`Skipped`）及常用社交软件（WhatsApp、Signal、Telegram）“版本更新”的链接，引导用户跳转到完全由 Arid Viper 注册并借助 `ALFA TEaM Shell` 管理的域名（如 `orin-weimann[.]com`、`jack-keys[.]site`、`elizabeth-steiner[.]tech`），下载 `Update Services.apk`、`signal.apk` 或 `Skipped_Messenger` 等恶意安装包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者向目标发送伪装成 `Skipped` 等交友应用或 WhatsApp、Signal、Telegram 新版本更新的恶意链接，并配合在 YouTube 发布以黎凡特方言阿拉伯语逐项演示软件操作功能的教程视频，引导用户点击视频简介内的外部链接下载安装所谓“应用更新”。

#### 阶段 3：复用正版视觉启动页伪装系统设置引导并索取高危权限

* **行为序列与强迫交互**：
  1. 受害者通过浏览器或外部链接手动完成侧载安装并启动 `Skipped_Messenger` 等恶意 APK。
  2. 应用首屏直接沿用正版 `Skipped` 登录页同款男女背影相拥图片，屏幕居中叠加白色英文标题 `"Skipped Messenger"` 与大号圆角透明描边按钮 `"ENABLE SETTING"`，按钮下方刻意印有伪造版权声明 `"© 2022–2023 Google Inc. All rights reserved"`，借“谷歌官方组件/常规应用设置启用”假象降低目标戒心，诱导点击按钮进入系统授权步骤。
  3. 在随后的系统权限申请与启用交互中，恶意应用逐一获取包括麦克风录音、通讯录读取、禁用锁屏（Disable Keyguard）、通话记录读取、短信收发与读取、Wi-Fi 查看与修改、终止后台应用、外部存储读取、相机拍照录像、运行任务获取、无通知静默下载以及创建系统悬浮窗/弹窗在内的全套高危权限。
* **真实诱骗原话 / 界面文案**：

> **【恶意应用启动与诱骗授权界面文案（报告实景截图提取）】**
> * 主标题：`"Skipped Messenger"`（Skipped 即时通讯）
> * 核心诱导按钮：`"ENABLE SETTING"`（启用设置）
> * 底部伪造版权声明：`"© 2022–2023 Google Inc. All rights reserved"`（© 2022–2023 谷歌公司 版权所有）

![阶段 3 实景（报告原图）：Arid Viper 伪装为 Skipped Messenger 的恶意应用启动界面，复用正版背景图并显示 ENABLE SETTING 按钮与伪造 Google 版权声明](../../../../assets/report_screenshots/p1_perm/blog-talosintelligence-c-7a7c4e0ade_b3768703.png)

#### 阶段 4：原生库静音安全通知、全面窃密与二阶段假更新载荷投递

* **行为序列与强迫交互**：
  1. 获得权限驻留设备后，恶意程序加载原生共享库 `libuoil.so` 或 `libdalia.so`，检索设备厂商系统安全管理包名：在三星（Samsung）设备及任何包名包含 `"security"` 字样的组件上**彻底禁用系统通知**，并在华为、Google、OPPO 与小米设备上弱化安全通知显示，掩盖异常行为。
  2. 植入物通过 Google Firebase 消息通道与 C2 保持通信（并支持从当前 C2 获取并覆盖更新备用 C2 域名），随后采集并回传全量机密数据：包括设备硬件/内存状态、双卡信息（卡槽数、SIM 状态、SPN、序列号、IMEI/MEID、IMSI）、电池健康与电量、经 `https://api.ipify.org` 获取的公网 IPv4/IPv6、MAC 地址、Wi-Fi SSID、绑定邮箱、Facebook 账户凭据、通过 `MIC` 音源录制的通话音频、全量历史短信与实时拦截短信、通讯录、通话历史，以及指定目录下扩展名为 `jpg`、`jpeg`、`png`、`pdf`、`doc`、`docx`、`ppt`、`pptx`、`xls`、`mpp`、`accdb`、`xlsx`、`mdb` 的文件，并可听命发送短信或对外拨号。
  3. 此外，恶意模块还能主动向受害者推送“特定常用应用存在可用更新”的虚假系统通知，远程下载隐藏前缀 `.` 的二阶段木马安装包并在本地重命名后诱导/触发安装运行（如 `.whatsapp-update.apk` 转为 `whatsapp-update.apk`、`.messenger-update.apk` 转为 `messenger-update.apk`、`.google-play-update.apk` 转为 `google-play-update.apk`、`.instagram-update.apk` 转为 `instagram-update.apk`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意程序可在被控设备通知栏生成提示，宣称 WhatsApp、Messenger、Google Play 或 Instagram 等常用应用有新版本更新可用，诱骗受害者进一步安装二阶段木马化更新 APK。

---

### 真实样本静态逆向与代码对抗特征

* **原生代码隐藏安全通知（`libuoil.so` / `libdalia.so`）**：恶意软件通过 Android NDK 加载汇编编译的原生共享库 `libuoil.so` 或 `libdalia.so`，库内导出 4 个主要函数分别返回各主流厂商定制 AOSP（如 Huawei、Xiaomi、Vivo、Oppo）预置安全管理应用包名，用于定向屏蔽或降低安全通知可见度。相较于 Arid Viper 自 2021 年起用原生库隐藏 C2 域名的早期做法，本批样本中的原生库字符串已不做混淆，专用于使内置安全通知失效。
* **系统指纹与环境探测接口**：
  * 读取 `/proc/cpuinfo` 与 `activity` 系统服务获取设备状态，并通过封装了 Unix `statvfs()` 调用的 Android `StatFs` API 计算存储容量。
  * 调用外部接口 `https://api.ipify.org` 探测设备公网 IPv4 与 IPv6 地址，并针对双卡手机逐卡采集 IMEI/MEID、IMSI、SPN 与 SIM 序列号。
* **二阶段木马化更新重命名链路**：内建多应用更新包名构造与去点号重命名逻辑，将下载的 `.whatsapp-update.apk`、`.messenger-update.apk`、`.google-play-update.apk`、`.instagram-update.apk` 依次重命名为常规安装文件名并触发执行。
* **双轨 C2 切换与 Webshell 运维**：利用 Google Firebase 数据库作为主控指令及文件收发通道，同时支持下发新 C2 域名写入本地配置完成通道切换；其自建分发与 C2 域名广泛使用 `ALFA TEaM Shell` 进行后台文件管理。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Arid Viper Disguising Mobile Spyware as Updates for Non-Malicious Skipped Dating Android Applications - Cisco Talos](https://blog.talosintelligence.com/arid-viper-mobile-spyware)

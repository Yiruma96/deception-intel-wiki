# [事件] Medusa Reborn 精简权限假体育流媒体与全屏黑屏 VNC 银行木马

* **攻击类型**：高危权限诱导 · Android 精简 Manifest 权限隐蔽诱导 + 无障碍服务与悬浮窗滥用 + 全屏黑屏遮罩掩护实时 VNC 端侧银行欺诈（On-Device Fraud, ODF）
* **活跃时间与地区**：2020 年首次发现家族原型（2022 年扩张至北美与欧洲）；`Medusa Reborn` 精简新变种自 **2023-07** 起活跃至 **2024-06**（Cleafy 观测最早活动 `PEMBE / Guncelke` 始于 `2023-07-05`，`4K Sports` 分发活动于 `2024-05` 下旬激增，报告发布于 `2024-06-20`） · 覆盖 **土耳其（TK）、西班牙（ES）、法国（FR）、意大利（IT）、英国（UK）、美国（US）、加拿大（CA）** · 追踪到 **5 个活跃僵尸网络**（归属 2 个运营集群）、**24 条披露活动记录**、**15 个 C2 域名**、**15 个社交平台动态寻址账号**、**10 个 `4K Sports` Dropper 包名**与 **65 个样本 MD5**（受影响具体银行实体、提现偏好与单笔涉案金额原文标注为暂不可用 `Data not available`）
* **涉事软件与样本**：
  * **恶意家族**：`Medusa`（又名 `TangleBot`）新精简变种 `Medusa Reborn` / `Medusa V3`（以 MaaS 恶意软件即服务模式运营）
  * **僵尸网络与集群**：集群 1（`AFETZEDE`、`ANAKONDA`、`PEMBE`、`TONY`）；集群 2（`UNKN`）
  * **伪装应用名称（Decoys）**：`4K Sports` / `4K Sport`、`Purolator`、`İnat TV PRO` / `İnat TV PRO Video Oynatici` / `İnat TV Video Oynatici` / `lnat Tv Video Oynatici` / `lnat Tv Video Oynaticisi`、`Chrome` / `Google Chrome` / `Chrome Güncelleme` / `Actualizacion de Chrome`、`Youtube Premium`、`Avast Premium`、`Android 14 Guncellemesi`、`Aidat İadesi`、`Cimer Aidat İadesi`、`5G`、`Dilan Polat Resimleri`
  * **Dropper 包名（均投递 `4K Sports`）**：`appcodetest.stufioa.sporrrtv`、`bvxba.poiuytt.nbbvcf`、`cvxb.dhshuw.xnxbxvvxvxvxvxvxhzhs`、`hxbx.cisisis.sjsusus`、`getm.psks.sjshxh`、`gsgs.pwow.mpow`、`sportvv.iptvon.tvlock`、`vczbz.sksjs.fieoe`、`vontoner.pontoner.montoner`、`vxnxn.oeiue.dhow`
  * **动态 C2 寻址社交账号（Dead-Drop）**：ICQ（`icq[.]im/AoLH58pXY8ejJTQiWg8`、`icq[.]im/AoLH58xYS0_leBOpXFI`、`icq[.]im/AoLH5bRXfAE6eCtbw1I`）；Telegram（`t[.]me/anbsh26`、`t[.]me/anbshaa`、`t[.]me/anbshbb`、`t[.]me/bntona123`、`t[.]me/kalnbsb`、`t[.]me/pempeppepepep`、`t[.]me/unk22k2k2k2`、`t[.]me/unkppapeppappe`、`t[.]me/utabsg23`、`t[.]me/xpembeppep2p2`、`t[.]me/zedezededeed`）；Twitter（`twitter[.]com/doplghas`）
  * **C2 域名（WSS Web Secure Socket 通信，15 个）**：`a2a2a2a[.]life`、`a4a4a4a[.]life`、`a6a6a6a6a6a6a6[.]info`、`baahhhs21[.]info`、`bimtambir[.]top`、`cincincintopcin[.]info`、`pembe1303sock[.]top`、`pembemayisayininfilancazamani[.]info`、`pemmbebebebebebe[.]info`、`tony1303sock[.]top`、`tonymayisayininfilancagunu[.]info`、`tonyttnnntnn1704[.]top`、`topisbim[.]top`、`tonyyyyyyyyyy[.]info`、`unkunknunkkkkk[.]info`
  * **核心高危权限集**：`Accessibility Services`（无障碍服务）、`Broadcast SMS`（短信广播）、`Internet`（联网）、`Foreground Service`（前台服务）、`Query and Delete Packages`（查询和删除软件包），并新增运行期指令 `permdrawover` 请求悬浮窗绘制权限（Draw Over Other Apps）
  * **披露样本 MD5 哈希（65 个）**：`b9ee66c96b110622f4608581e77b0e4d`、`7031c88ea3a306c4e4d786d3b0625a20`、`432cd820424c1a9ae0abac63a4f130c7`、`ae53e2d732523c460d31e2805989e480`、`c6153acefb8d3724f7defc177cff9ca9`、`db097d837681d059a63725bc4ad93515`、`1db5ce9cbb3932ce2e11e5b3cd900ee2`、`811bcc33027f3784d800e75dea81f277`、`97abc0aa3819e161ca1f7f3e78025e15`、`8468c1cda925021ed911fd9c17915eec`、`fb3d3bdc13f445df3f4dd55f547aa92a`、`b6bbf8ed1cf8ec67b25bbcf26de483b4`、`1ed0d97491afd5c2d27f74f18e254cc3`、`469dfea6446a8bb5fada116bd28483d7`、`62faff68d6e3957973e91810a0abf166`、`e501752247d32e908e4db70f457ced42`、`bbecdd2513981eb9573b163151747e3b`、`08344a2575efed552f2688b371ebac67`、`185f8c23fd680cae560aad220e137886`、`3b7df8e68eca9a4bcc559d79a2c5a4c7`、`6b05a1e9faf5b77bad1826bacf322b24`、`4c12987ac5d56a35258b3b7cdc87f038`、`3fbe1323bdef176a6011a534e15a80f0`、`0e7c37e28871f439539b3d87242def55`、`646077aaf1ced1b32ae6519beced080f`、`8d232fd0bfc9e1e4e77b8d719f24b48f`、`d98386401edf18ddbf45a40febf80c40`、`5a807cb36fdb3eaa50004351cb83a348`、`3ccb77a10497a32efcaa42ac646ca6cf`、`da92fc812b84137cef1571fb6c0285f0`、`2fb098a1868c7162aff9aa84fcc45071`、`ac7741bca86793d28659b358f734a65e`、`e8ab402124e19af08d5ddc924d463991`、`e65f01591ae40802748b09f9964bc61e`、`8a4928ac9089adc4a153741d2f1c784a`、`cffad0170fc13756cab142d3989c26a9`、`29dd2f61f1d402ab46d963ed25c591d5`、`a6157e3e5e1aef93ae71b3cff3ec9d80`、`2ecce74a26fe3f76252d0fc29cdc3ed3`、`b9f3782c3d6034cdd12b6854e49b5fcf`、`2a94a9157e7cb3259531cfb1bf9f1f83`、`25139a3dde2d6b9ded29de97452a8774`、`9437ea7aa931bfed9e6cdd76fe27d811`、`b2ae7eb30163c8b004dc354ebb973e49`、`df29a4a16af5da6e24aa3361b204a664`、`5d3958940abab05acee4b9dbab6bc4c3`、`0f83a144483ba17f4e3154d717361381`、`59735a4123c664f1795fb7154c95af67`、`920bdb47c0c060ecc5a06461c9715e26`、`3dac7bb95b01676d24cb194c3c47029f`、`d8e8eb2714c91b9968ffd409f771e7e1`、`53970ff7dd8edaec7fc0cdd030c0b038`、`e69248a7308436d8c6dde803c22821cb`、`cb1280f6e63e4908d52b5bee6f65ec63`、`a5aeb6ccc48fea88cf6c6bcc69940f8a`、`bd7b9dd5ca8c414ff2c4744df41e7031`、`9ceef4129ea27388018c0d1bb8554bcc`、`3e0ee083fa9fce493383d75db1c69eee`、`776b5b3c18a10b7e04f238478408f057`、`4bace6e0b61f5169bb0ca7f48c38aea2`、`c9f30775469ef4ba09b1c09fdb13fd2d`、`2580f696f903b11f4ca06754fa82b5a7`、`dbf7b5f6faeacbed7adb0880d50380b4`、`f7deb4066b016df32e8cd47b7ad44225`、`02c7e63ffa0c5488dd080b64bc297852`（注：共 65 条 MD5 记录，分布于 10 个附带样本哈希的 C2 分组下，其余 5 个 C2 域名在附录表中未附 MD5）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（Smishing 短信钓鱼与非官方 Dropper 双轨分发）

* **行为序列与强迫交互**：
  1. **集群 1（`AFETZEDE`、`ANAKONDA`、`PEMBE`、`TONY`）传统短信社工引流**：主要瞄准土耳其用户（部分延伸至美国与加拿大），沿用短信钓鱼（Smishing）等传统社工方式诱导点击下载链接，诱饵涵盖会费退款（`Aidat İadesi`、`Cimer Aidat İadesi`）、浏览器与系统升级（`Chrome Güncelleme`、`Android 14 Guncellemesi`）、流媒体播放器与付费会员（`İnat TV PRO`、`Youtube Premium`、`Avast Premium`）及热点图片包（`Dilan Polat Resimleri`），且多个僵尸网络复用同类诱饵与 C2 设施。
  2. **集群 2（`UNKN`）转向欧洲与实验性 Dropper 分发**：自 2023 年 7 月起以快递追踪（`Purolator`）和浏览器更新（`Actualizacion de Chrome`、`Chrome`）面向西班牙、法国等用户投放；2024 年 5 月下旬起，该集群在意大利明显激增，改用从非受信第三方源下载的 **Dropper（安装器）** 伪装为体育流媒体应用 `"4K Sports"`（覆盖 `appcodetest.stufioa.sporrrtv` 等 10 个随机化包名），借由“假更新流程（fake update procedures）”避开直接投放高危木马主体的检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段钓鱼短信或诱导页面的逐字对话；报告仅披露施害方面向受害者呈现的伪装应用与更新诱饵名称：

> **【诱饵应用及假更新显示名称】**
> * `"4K Sports"` / `"4K Sport"`（体育流媒体诱饵）
> * `"Purolator"`（快递物流追踪诱饵）
> * `"Chrome Güncelleme"` / `"Actualizacion de Chrome"` / `"Google Chrome"`（浏览器及 Chrome 更新诱饵）
> * `"Android 14 Guncellemesi"`（Android 14 系统更新诱饵）
> * `"İnat TV PRO Video Oynatici"` / `"İnat TV PRO"`（视频播放器诱饵）
> * `"Youtube Premium"` / `"Avast Premium"`（会员及安全软件诱饵）
> * `"Cimer Aidat İadesi"` / `"Aidat İadesi"`（退费申领诱饵）
> * `"Dilan Polat Resimleri"` / `"5G"`（话题图集与 5G 概念诱饵）

#### 阶段 2：诱导进入与侧载（假更新释放精简权限载荷以降低风控警戒）

* **行为序列与强迫交互**：
  1. 受害者在非官方渠道下载并安装伪装 Dropper（如 `4K Sports`）后，Dropper 通过伪造的“应用更新”引导流程在端侧触发实际 Medusa Reborn APK 的侧载安装（Side-loading）。
  2. 为降低安装阶段被自动安全检测与人工审查发现的概率，Medusa Reborn 开发者对 `AndroidManifest.xml` 进行大幅权限重构（Lightweight Permission Set）：刻意删去早期 Medusa 样本申请的相机（Camera）、麦克风（Microphone）、GPS 定位（GPS Location）、拨打电话（Phone Call）、读写短信（Read and Send SMS）、读取通讯录（Read Contacts）、读取手机状态（Read Phone State）与修改系统设置（Write Settings）等敏感权限。
  3. 仅在安装包清单中保留维持其核心攻击所需的最小权限集：`Accessibility Services`（无障碍服务）、`Broadcast SMS`（短信广播）、`Internet`（互联网访问）、`Foreground Service`（前台服务）以及 `Query and Delete Packages`（查询并删除已安装应用），使其外观更接近普通工具软件，从而提高用户确认安装与后续授权的通过率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段假更新侧载界面的具体提示文案。

#### 阶段 3：端内权限诱导与动态社交 C2 建连

* **行为序列与强迫交互**：
  1. 恶意应用启动后，集中诱导受害者进入系统设置开启 **无障碍服务（`Accessibility Services`）** 权限，使木马获得跨应用界面读取与模拟点击能力；同时可由远端下发新增指令 `permdrawover`，弹窗诱导用户授予 **悬浮窗绘制权限（Draw Over Other Apps）**。
  2. 木马不在本地硬编码控制服务器域名，而是自动访问预设的公开社交媒体账号资料页（包括 Telegram、Twitter 与 ICQ，如 `t[.]me/unk22k2k2k2`、`twitter[.]com/doplghas`、`icq[.]im/AoLH58xYS0_leBOpXFI`），从中动态提取并解析真实 C2 地址；且每个样本配置多个社交平台备用账号以实现抗封锁冗余。
  3. 解析到真实 C2（如 `cincincintopcin[.]info`）后，受控设备（Bot）通过 **Web Secure Socket（WSS）** 协议向后台建立长连接，持续上报键盘记录（`keylog`）、剪贴板内容（`copyclip`）、屏幕状态并响应远控指令（包括新增的 `take_scr` 实时截屏指令）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段系统权限诱导界面的具体引导话术。

#### 阶段 4：全屏黑屏遮罩掩护与实时 VNC 端侧银行欺诈（ODF）

* **行为序列与强迫交互**：
  1. 攻击者发现受害者处于可操作状态或启动目标金融应用时，通过 WSS C2 下发新增指令 **`setoverlay`**，在设备屏幕上绘制一个**全屏黑色遮罩层（Black Screen Overlay）**（可配合 `mutesound` 静音与 `setbright` 调暗屏幕），彻底遮挡设备真实界面，使受害者误以为手机黑屏、锁屏或处于卡顿状态，掩盖后台正在发生的交互行为。
  2. 在全屏黑屏遮罩后方，攻击者利用 `actvnc` / `permvnc` 建立实时 VNC 屏幕回传通道，并通过已获取的无障碍服务权限直接在受害者本机执行远程触摸与文本输入（包括配合 `actinj` 动态覆盖层注入或 `fillfocus` 焦点填充），在受害者已登录的手机银行或支付应用内直接发起欺诈转账，实施**端侧欺诈（On-Device Fraud, ODF）**——由于交易均发自受害者真实设备与常用网络环境，可绕过传统基于异地登录或设备指纹的风控拦截。
  3. 攻击者还可通过新增指令 `destroyo` 远程静默卸载指定安全应用或干扰软件，并利用 `update_sec` 更新会话密钥以维持长期隐蔽控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段遮罩页或动态注入界面的具体文本（报告指出 `setoverlay` 表现为全屏黑屏遮罩，其具体诱骗组合用途处于持续研判中）。

---

### 真实样本静态逆向与代码对抗特征

* **权限清单瘦身与“代码保留、权限剥离”架构**：
  * **早期版本权限（已从近期清单移除）**：`Camera and Microphone`、`GPS Location`、`Phone Call`、`Read and Send SMS`、`Read Contacts`、`Read Phone State`、`Write Settings`。
  * **新版精简核心权限（`Medusa Reborn` 最小集合）**：`Accessibility Services`、`Broadcast SMS`、`Internet`、`Foreground Service`、`Query and Delete Packages`。
  * **休眠能力保留机制**：逆向显示新版样本的 DEX 代码中仍完整保留了 `sendsms`、`getcontacts` 等早期功能实现；当在无对应清单权限的设备上收到该指令时，执行会被 Android 系统安全机制拦截，但木马包体本身藉此维持模块化复用，仅按活动需求在编译清单中开关权限声明。
* **C2 指令集演进（`Medusa V2` vs `Medusa V3`）**：
  * Cleafy 指出新版较前代精简了约 17 条旧指令（下表对比中 `Medusa V3` 列缺省 16 项旧指令：`actallinj`、`actpro`、`blocall`、`blonot`、`blosms`、`displaypro`、`endcall`、`hb`、`permadmin`、`permnotify`、`sendpresms`、`showalert`、`shownot`、`tranot`、`trasms`、`traussd`），同时保留 `actinj`、`actvnc`、`allsms`、`bloapp`、`call`、`copyclip`、`deactinj`、`destroy`、`fillfocus`、`forcedisplaypro`、`getcontacts`、`ghost`、`ini`、`instapps`、`keylog`、`lockscr`、`log`、`mutesound`、`permbat`、`permperm`、`permvnc`、`permwrite`、`reg`、`remjob`、`remprot`、`runapp`、`sendsms`、`setbright`、`singlelock`、`unbloapp`、`updateinfo` 等 31 项核心指令，并新增以下 5 条关键指令：
    * `destroyo`：卸载指定应用程序（Uninstall Specific Application）
    * `permdrawover`：请求悬浮窗绘制权限（Request Drawing Over Permission）
    * `setoverlay`：设置全屏黑屏遮罩层（Set Black Screen Overlay）
    * `take_scr`：屏幕截图（Take Screenshot）
    * `update_sec`：更新用户密钥（Update User Secret）
* **五大僵尸网络与代表性活动映射（Cleafy 观测记录）**：
  * **`PEMBE`**（2023-07-05 起）：`Guncelke`（`Aidat İadesi`、`a2a2a2a[.]life`）、`SONVERS`（`Youtube Premium`）、`reklam`（`Cimer Aidat İadesi`）、`reklam2`（`İnat TV PRO Video Oynatici`）、`AvastV1`（`Avast Premium`）、`17 Agustos reklami`（`İnat TV Video Oynatici`）、`reklam 3`（`İnat TV PRO`）、`propeller android`（`Android 14 Guncellemesi`、`pemmbebebebebebe[.]info`）、`Mart19`（`lnat Tv Video Oynatici`）
  * **`UNKN`**（2023-07-22 起）：`PUROFR1` / `TestTag` / `PURO1` / `FR-PURO`（`Purolator`、`a4a4a4a[.]life`）、`FFPR`（`Purolator`、`unkunknunkkkkk[.]info` / `cincincintopcin[.]info`）、`99-CHR`（`Actualizacion de Chrome`）、`Lin-CHR`（`Chrome`）、`IT`（`4K Sports`，2024-05-31）
  * **`AFETZEDE`**（2024-03-14 起）：`ALEX-2`（`İnat TV PRO`、`pembe1303sock[.]top`）
  * **`ANAKONDA`**（2024-03-15 起）：`drop1` / `inat1` / `22mart`（`lnat Tv Video Oynaticisi`、`tony1303sock[.]top`）
  * **`TONY`**（2024-03-23 起）：`Chrome`（`Chrome Güncelleme`、`tony1303sock[.]top` 与 `baahhhs21[.]info`）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cleafy Labs: Medusa Reborn — A New Compact Variant Discovered (2024-06)](https://www.cleafy.com/cleafy-labs/medusa-reborn-a-new-compact-variant-discovered)

# [APT] VajraSpy伪装巴基斯坦新闻资讯与私密聊天应用诱导授权无障碍窃取通讯隐私案

* **攻击类型**：社交工程婚恋诱骗（Honey-trap Romance Scam）＋官方应用商店与第三方外链投毒＋Android 无障碍服务（Accessibility Service）与通知读取高危权限诱导、静默自动放行系统权限及跨应用通讯窃密
* **活跃时间与地区**：
  * **时间线**：2021 年 4 月 1 日（`Privee Talk` 率先上架 Google Play）→ 2021 年 11 月 3 日（独立 C2 节点 `160.20.147[.]67` 首次观测）→ 2022 年 2 月（`YohooTalk` 现身 VirusTotal）→ 2022 年 3 月（奇安信首次发现该恶意代码家族并命名为 `VajraSpy`，归因 APT-Q-43）→ 2022 年 4 月（`TikTalk` 现身 VirusTotal 并通过 `fich[.]buzz` 分发；Firebase C2 节点于 2022-04-01 首次观测）→ 2022 年 10 月（`MeetMe`、`Let's Chat`、`Quick Chat` 与 10 月 26 日上架的 `Rafaqat رفاقت` 集中登陆 Google Play）→ 2023 年 1 月（ESET 检测到伪装新闻应用 `Rafaqat رفاقت`）→ 2023 年 3 月（`Chit Chat` 上架 Google Play；`rafaqat-d131f-...` C2 节点于 2023-03-04 首次观测；Meta 发布第一季度对抗性威胁报告披露摩诃草社交诱骗与封禁行动）→ 2023 年 4 月至 9 月（`Hello Chat`、`Nidus`、`GlowChat`、`Wave Chat` 陆续现身 VirusTotal）→ 2023 年 11 月（奇虎 360 独立披露同源样本，归因 Fire Demon Snake / APT-C-52）→ 2024 年 2 月 1 日（ESET Research 发布完整调研报告，高置信度归因于摩诃草 Patchwork APT 组织）。
  * **地区与定量指标**：主要针对**巴基斯坦与印度**用户（ESET 遥测偶见马来西亚零星检出，经排查其中一款应用的运营安全配置缺陷暴露出的受害者数据，成功对 **148 台** 受陷设备进行地理定位，确认主要分布于巴基斯坦和印度；另有多款应用默认预选巴基斯坦国家区号 `+92`、使用乌尔都语应用名与巴基斯坦知名板球运动员假名）。ESET 共完整分析 **12 款** 捆绑 VajraSpy RAT 代码的伪装应用（Google Play 上架 6 款、在野/VirusTotal 捕获 6 款；Meta 与奇安信报告另提及同家族 `Click App`、`Crazy Talk` 等变体）；曾上架 Google Play 的 6 款应用累计安装量超过 **1,400 次**（其中 `Privee Talk` 约 15 次，`MeetMe`、`Let's Chat`、`Quick Chat` 与 `Rafaqat رفاقت` 合计超 1,000 次，`Rafaqat رفاقت` 单款即超 1,000 次，`Chit Chat` 超 100 次）。
* **涉事软件与样本**：
  * **归属组织与家族**：摩诃草（Patchwork APT，又称 APT-Q-43、Fire Demon Snake / APT-C-52）；恶意家族 `VajraSpy`（ESET 检出名 `Android/Spy.VajraSpy.A`、`Android/Spy.VajraSpy.B`、`Android/Spy.VajraSpy.C`、`Android/Spy.Agent.BQH`）。
  * **Google Play 上架伪装应用（6 款，后均已下架，部分仍在第三方商店流传）**：
    * `Rafaqat رفاقت`（乌尔都语意为“情谊/Fellowship”，伪装新闻应用）：`com.rafaqat.news` | SHA-1: `BCD639806A143BD52F0C3892FA58050E0EEEF401` | 开发者名：`Mohammad Rizwan`（冒用巴基斯坦知名板球运动员姓名；同一开发者数周前还提交过 2 款同名恶意应用未获批准上架）
    * `Privee Talk`（私密聊天）：`com.priv.talk` | SHA-1: `3B27A62D77C5B82E7E6902632DA3A3E5EF98E743`
    * `MeetMe`（社交聊天）：`com.meeete.org` | SHA-1: `5CFB6CF074FF729E544A65F2BCFE50814E4E1BD8`
    * `Let’s Chat`（社交聊天）：`com.letsm.chat` | SHA-1: `94DC9311B53C5D9CC5C40CD943C83B71BD75B18A`
    * `Quick Chat`（社交聊天）：`com.qqc.chat` | SHA-1: `235897BCB9C14EB159E4E74DE2BC952B3AD5B63A`
    * `Chit Chat`（社交聊天）：`com.chit.chat` | SHA-1: `846B83B7324DFE2B98264BAFAC24F15FD83C4115`（与 `Hello Chat` 共用唯一开发者签名证书 SHA-1 指纹：`881541A1104AEDC7CEE504723BD5F63E15DB6420`）
  * **在野 / VirusTotal 捕获伪装应用（6 款 + 1 关联包）**：
    * `YohooTalk`：`com.yoho.talk` | SHA-1: `8AB01840972223B314BF3C9D9ED3389B420F717F`
    * `TikTalk`：`com.tik.talk` | SHA-1: `137BA80E443610D9D733C160CCDB9870F3792FB8`（在野分发域名：`fich[.]buzz`）
    * `Hello Chat`：`com.hello.chat` | SHA-1: `BAF6583C54FC680AA6F71F3B694E71657A7A99D0`（开发者证书 SHA-1：`881541A1104AEDC7CEE504723BD5F63E15DB6420`）
    * `Nidus`：`com.nidus.no` | SHA-1: `1B61DC3C2D2C222F92B84242F6FCB917D4BC5A61`
    * `GlowChat`：`com.glow.glow` | SHA-1: `44E8F9D0CD935D0411B85409E146ACD10C80BF09`
    * `Wave Chat`：`com.wave.chat` | SHA-1: `5F860D5201F9330291F25501505EBAB18F55F8DA`
    * 关联样本 `com.nionio.org` | SHA-1: `E0D73C035966C02DF7BCE66E6CE24E016607E62E`
    * 关联报道同家族应用：`Click App`（Meta 报告）、`Crazy Talk`（Meta / 奇安信报告）
  * **C2 服务器与通信通道**：
    * Google Firebase Realtime Database（IP `34.120.160[.]131`，Google LLC）：`hello-chat-c47ad-default-rtdb.firebaseio[.]com`、`chit-chat-e9053-default-rtdb.firebaseio[.]com`、`meetme-abc03-default-rtdb.firebaseio[.]com`、`chatapp-6b96e-default-rtdb.firebaseio[.]com`、`tiktalk-2fc98-default-rtdb.firebaseio[.]com`、`wave-chat-e52fe-default-rtdb.firebaseio[.]com`、`privchat-6cc58-default-rtdb.firebaseio[.]com`、`glowchat-33103-default-rtdb.firebaseio[.]com`、`letschat-5d5e3-default-rtdb.firebaseio[.]com`、`quick-chat-1d242-default-rtdb.firebaseio[.]com`、`yooho-c3345-default-rtdb.firebaseio[.]com`
    * `Rafaqat` Firebase 节点（IP `35.186.236[.]207`，Google LLC）：`rafaqat-d131f-default-rtdb.asia-southeast1.firebasedatabase[.]app`
    * 独立数据回传 C2：`160.20.147[.]67`（aurologic GmbH，供 `Wave Chat` 等通过 Retrofit 以明文 HTTP POST 回传录音与拍照文件）
  * **高危权限与系统滥用能力**：无障碍服务（Accessibility Services）、通知访问权限（Access Notifications）、开机广播自启（`BOOT_COMPLETED`）、通讯录、短信、通话记录、设备定位、已安装应用列表、外部存储文件遍历与删除、麦克风录音、相机拍照、按键记录（Keylogging）、Wi-Fi 网络扫描。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨平台婚恋“美人计”接触与切换通讯工具引流

* **行为序列与强迫交互**：
  1. 攻击者在 Facebook Messenger、WhatsApp 等主流社交平台上建立虚假社交账号，针对巴基斯坦与印度等南亚目标（含外交与政府关联人员及普通用户）实施定向“美人计”婚恋诱骗（Honey-trap Romance Scam）。
  2. 攻击者先在主流平台上与受害者建立情感联系，假意表现恋爱兴趣或性吸引力以获取信任。
  3. 当信任建立后，攻击者声称希望转移至更加私密、小众的专属聊天软件继续交流（或邀请体验本地新闻客户端），向受害者发送应用名称或下载链接。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者在 Facebook Messenger 与 WhatsApp 等既有社交平台中假冒对受害者怀有恋爱或性吸引力的社交对象，主动搭讪建立亲密关系后，以更换沟通渠道为由劝说受害者下载其指定的专属聊天应用。

#### 阶段 2：借 Google Play 官方商店或外链下载安装伪装应用

* **行为序列与强迫交互**：
  1. 受害者按照对方指引，前往 Google Play 官方商店搜索下载 `Rafaqat رفاقت`、`MeetMe`、`Privee Talk`、`Let's Chat`、`Quick Chat`、`Chit Chat`，或点击对方发送的外部链接（如 `fich[.]buzz`）及第三方应用市场侧载安装 `TikTalk`、`Wave Chat`、`Hello Chat`、`Nidus`、`GlowChat`、`YohooTalk`。
  2. 在 `Rafaqat رفاقت` 的 Google Play 商店页面中，攻击者刻意将开发者名称设为巴基斯坦知名板球明星 `Mohammad Rizwan`，并使用乌尔都语“情谊（رفاقت）”命名应用，伪装为当地最新资讯客户端以消弭目标防备心理；其余 11 款应用则均配有可正常使用的基础即时通讯界面。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 伪装应用商店标识】**
> * 应用名称：`"Rafaqat رفاقت"`（乌尔都语“رفاقت”，直译：“情谊 / 同行”）
> * 伪装开发者名：`"Mohammad Rizwan"`（借用巴基斯坦著名板球运动员姓名）

#### 阶段 3：端内强迫注册验证手机号与诱导开启无障碍/通知权限

* **行为序列与强迫交互**：
  1. 受害者首次打开伪装聊天应用（第一组与第二组共 11 款聊天软件）时，界面均强制要求用户创建账号，填写用户名、手机号与密码并勾选同意隐私政策，同时界面默认预选巴基斯坦国家区号 `+92`。
  2. 应用声称创建账号需要接收一次性短信验证码（One-time SMS code）校验手机号——若未通过短信验证则无法完成前端账号注册，但实际上无论账号是否注册成功，后台 VajraSpy 恶意逻辑都会立即启动运行（攻击者借此顺带确认受害者所属国家区号）。而在 `Rafaqat رفاقت` 新闻应用中，启动同样弹出默认预选巴基斯坦区号的手机号登录页，但后端并未校验真实性，输入任意号码即可进入。
  3. **Wave Chat 无障碍自动提权诱导**：`Wave Chat`（`com.wave.chat`）在首次启动时会弹窗直接诱导用户开启 **无障碍服务（Accessibility Services）**。一旦受害者在系统设置中手动放行无障碍权限，`Wave Chat` 立即利用无障碍服务自动模拟点击系统弹出的各类权限审批框，在后台替受害者自动授予通讯录、短信、通话记录、相机、麦克风等全部高危权限，彻底架空用户逐项确认机制。
  4. **通知访问与无障碍跨应用监听授权**：第二组应用（`TikTalk`、`Nidus`、`YohooTalk`、`Wave Chat`）及部分第一组应用、`Rafaqat رفاقت` 还会以正常收发消息提示或应用运行所需为由，诱导用户授予通知访问权限（Access Notifications）或无障碍权限。
* **真实诱骗原话 / 界面文案**：

> **【登录与注册引导界面原话（Hello Chat / MeetMe / Chit Chat）】**
> * `"Hello Chat"` / `"Enjoy the new experience of chatting with global friends"`（体验与全球好友聊天的新方式）
> * 输入框占位符：`"Username"`（用户名）、`"Phone Number"` / `"+92xxxxxxxxxx"`（手机号码，预选巴基斯坦国家区号 `+92`）、`"Password"`（密码）
> * 勾选协议文案：`"By continuing, I agree privacy and policy"`（继续即表示我同意隐私与政策）
> * 提交按钮：`"Register"`（注册）
>
> **【原文转述话术】**
> * 各伪装聊天应用在启动后强制要求用户注册账号并输入手机号以接收一次性短信验证码完成验证；`Wave Chat` 还在首次启动时弹窗请求用户开启无障碍服务权限。

![阶段 3 实景（报告原图）：Hello Chat（左）与 MeetMe / Chit Chat（右）注册引导界面，包含预设巴基斯坦区号 +92xxxxxxxxxx 及隐私协议勾选框](../../../../assets/report_screenshots/p1_perm/www-eset-com-23390a64ef_8ea9b9aa.png)

#### 阶段 4：分级窃密、实时抓取加密聊天内容与远程音视频监控

* **行为序列与强迫交互**：
  1. **开机驻留**：应用注册监听系统 `BOOT_COMPLETED` 广播意图，确保每次设备重启后自动唤醒后台恶意服务。
  2. **第一组（基础通讯伪装：`MeetMe`、`Privee Talk`、`Let's Chat`、`Quick Chat`、`GlowChat`、`Chit Chat`、`Hello Chat`）**：窃取设备通讯录、短信、通话记录、设备地理位置、已安装应用列表，以及外部存储中的特定扩展名文件（`.pdf`、`.doc`、`.docx`、`.txt`、`.ppt`、`.pptx`、`.xls`、`.xlsx`、`.jpg`、`.jpeg`、`.png`、`.mp3`、`.Om4a`、`.aac`、`.opus`）；若获授通知权限，同步拦截所有聊天软件及短信收到的通知文本，上传至 Firebase C2（并借此存放账号与消息以伪装正常聊天后端）。
  3. **第二组（进阶监听与远程取证：`TikTalk`、`Nidus`、`YohooTalk`、`Wave Chat` 等）**：除上述能力外，依托内置无障碍功能实时监控用户在 **WhatsApp、WhatsApp Business 与 Signal** 中的全部屏幕可见对话内容，先行打印至控制台并写入本地数据库，随后上传至 Firebase C2。其中 `Wave Chat` 权限最全，还可录制普通电话通话及 **WhatsApp、WhatsApp Business、Signal、Telegram** 网络通话，实施按键记录（Keylogging）拦截全部交互输入，扫描 Wi-Fi 网络，并响应 C2 远程指令调用相机静默拍照、开启麦克风录制环境音频（默认 60 秒或按服务端响应指定时长），通过 Retrofit REST 客户端以未加密 HTTP POST 传回 `160.20.147[.]67`。
  4. **第三组（低权限伪装：`Rafaqat رفاقت` 新闻应用）**：为规避新闻类应用索要短信、通话记录等敏感权限引发怀疑，该应用仅依托有限权限配合通知访问能力，重点窃取通讯录、上述 17 类指定扩展名文档/音视频文件，以及通过通知监听拦截到的接收短信内容（如验证码）。
  5. **远程销毁痕迹**：根据 MITRE ATT&CK 映射（T1641 Data Manipulation），VajraSpy 还支持按指令删除设备上特定扩展名的文件，并清空用户全部通话记录与通讯录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨变体一致的恶意类与模块架构**：ESET 对 `Click App`、`MeetMe`、`WaveChat`、`Crazy Talk` 与 `Nidus` 反编译比对确认，无论应用是否上架 Google Play 或外壳界面如何换皮，所有 VajraSpy 样本内部均复用完全一致的恶意数据外泄工作类（Worker classes）及通知拦截核心逻辑，仅按所获系统权限动态开启对应窃密分支。
* **无障碍自提权与跨应用文本采集机制**：
  * `Wave Chat` 在首次启动诱导获取无障碍服务权限后，直接利用无障碍事件与节点点击能力自动完成其余敏感权限弹窗的授权放行，将原本分散的运行时权限审查折叠为单次无障碍授权突破。
  * 在监听 WhatsApp、WhatsApp Business 与 Signal 时，VajraSpy 通过无障碍服务遍历前台聊天界面节点捕获全部可见收发文本，写入本地数据库后再异步上行至 Firebase Realtime Database。
* **双通道 C2 与运营安全缺陷**：
  * 控制指令、受害者账号与聊天/短信/通讯录等文本类数据主要托管于 Google Firebase Realtime Database（`*.firebaseio[.]com` 及 `*.firebasedatabase[.]app`），借助合法云托管域名掩护网络流量；而 `Wave Chat` 的录音与拍照等二进制大文件则引入开源 Java REST 客户端 **Retrofit**，以明文 HTTP POST 方式回传至独立服务器 `160.20.147[.]67`。
  * 尽管注册页前端强制要求“一次性短信验证码校验手机号”，但即使受害者未完成验证，VajraSpy 后台窃密线程依然无条件激活；部分应用（如 `Rafaqat رفاقت`）甚至完全未做号码校验，任意号码均可登录。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [VajraSpy: A Patchwork of espionage apps | ESET Research](https://www.eset.com/blog/en/research/vajraspy-patchwork-espionage-apps)
* [ESET Research: VajraSpy Espionage Apps via Romance Scams](https://www.eset.com/us/about/newsroom/research/eset-research-discovers-espionage-apps-on-the-attack-in-pakistan-utilizing-romance-scams)

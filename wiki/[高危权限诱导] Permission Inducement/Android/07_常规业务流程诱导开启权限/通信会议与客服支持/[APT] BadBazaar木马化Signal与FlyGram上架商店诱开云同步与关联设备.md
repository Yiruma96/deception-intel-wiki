# [APT] BadBazaar木马化Signal与FlyGram上架商店诱开云同步与关联设备

* **攻击类型**：高危权限与账户关联诱导 · 开源即时通讯软件木马化重打包、伪装云备份开关诱导数据上传及静默劫持设备关联机制
* **活跃时间与地区**：FlyGram 战役自 2020 年 7 月起活跃（域名 `flygram[.]org` 注册于 2020 年 4 月 6 日，2020 年 6 月 4 日前后上架 Google Play，2020 年 7 月 26 日在维吾尔语 Telegram 群组引流，2021 年 1 月 6 日后从 Google Play 下架）；Signal Plus Messenger 战役自 2022 年 7 月起活跃（域名 `signalplus[.]org` 注册于 2022 年 2 月 15 日，2022 年 7 月 7 日上架 Google Play，ESET 于 2023 年 4 月 27 日向 Google Play 与三星应用商店举报，2023 年 5 月 23 日从 Google Play 下架；截至 2023 年 8 月 30 日报告发布时，两款应用仍在三星 Galaxy Store 在架）。全球遥测共在 16 个国家/地区检测到感染：澳大利亚、巴西、丹麦、刚果民主共和国、德国、中国香港、匈牙利、立陶宛、荷兰、波兰、葡萄牙、新加坡、西班牙、乌克兰、美国及也门；重点定向针对中国境外的维吾尔族及其他突厥语族少数民族群体。定量指标：FlyGram 在 Google Play 累计安装超 5,000 次，其“Cloud Sync”功能 C2 服务器按顺序分配的账户 ID 达 13,953（含 ESET 测试用的 2 个账户，至少 13,951–13,953 个用户账号启用了云同步）；Signal Plus Messenger 在 Google Play 累计安装超 100 次；引流 Telegram 群组拥有超 1,300 名成员。
* **涉事软件与样本**：
  * **归因组织与恶意家族**：中国背景 APT 组织 **GREF**（Lookout 曾因基础设施与 DoubleAgent/XSLCmd 重叠将其归因于 APT15，ESET 暂将其独立追踪为 GREF）；恶意代码家族 **BadBazaar**（ESET 检出名 `Android/Spy.BadBazaar.A`）。
  * **伪装应用与开发者**：
    * **Signal Plus Messenger**（包名 `org.thoughtcrime.securesmsplus`，商店显示开发者 `Brad Shannon`，年龄分级 `12+`，标签 `#Social media`，Google Play 评分 `4.2` / 6 条评价，三星商店评分 `5.0`）。
    * **FlyGram**（包名 `org.telegram.FlyGram`，Google Play 版本与官网/三星商店版本使用同一代码签名证书）。
  * **分发域名、C2 与代理服务器**：
    * Signal Plus：分发站 `www.signalplus[.]org`（`82.180.174[.]230`）；C2 服务器 `signalplus[.]org:4332`（`45.154.12[.]132`）；6 台代理服务器 `proxy1.signalplus[.]org`（`154.202.59[.]169`）、`proxy2.signalplus[.]org`（`92.118.189[.]164`）、`proxy3.signalplus[.]org`（`45.154.12[.]151`）、`proxy4.signalplus[.]org`（`45.154.12[.]202`）、`proxy5.signalplus[.]org`（`103.27.186[.]195`）、`proxy6.signalplus[.]org`（`103.27.186[.]156`）。
    * FlyGram：分发站 `www.flygram[.]org`（`156.67.73[.]71`）；C2 服务器 `flygram[.]org:4432`（`148.251.87[.]245`）；5 台代理服务器 `45.63.89[.]238:1011`、`45.133.238[.]92:6023`、`217.163.29[.]84:7011`、`185.239.227[.]14:3023`、`62.210.28[.]116:2011`。
  * **敏感权限与窃取数据**：通讯录（Contact list）、通话记录（Call logs）、设备位置（Device location）、Google 账户列表、已安装应用列表、IMEI/IMSI/手机号/MAC 地址/SIM 卡序列号/运营商信息、Wi-Fi 详情（IP、SSID、BSSID、网关、DNS 及局域网设备扫描）、Signal 账户保护 PIN 码、Signal 关联设备绑定（`sgnl://linkdevice`）、Telegram `shared_prefs` 配置与令牌及 Cloud Sync 备份数据（联系人、头像、群组、频道等）。
  * **样本哈希（SHA-1）**：
    * `19E5CF2E8EED73EE614B668BC1DBDDA01E058C0C`（`org.thoughtcrime.securesmsplus`）
    * `DAB2F85C5282889E678CD0901CD6DE027FD0EC44`（`org.thoughtcrime.securesmsplus`，Google Play 版）
    * `606E33614CFA4969F0BF8B0828710C9A23BDA22B`（`org.thoughtcrime.securesmsplus`，Samsung Galaxy Store 版）
    * `C6E26EAFBF6703DC19446944AF5DED65F86C9571`（`org.telegram.FlyGram`，官网与 Samsung Galaxy Store 版）
    * `B0402E3B6270DCA3DD42FFEB033F02B9BCD9228E`（`org.telegram.FlyGram`，Google Play 版）
    * `E368DB837EDF340E47E85652D6159D6E90725B0D`（Lookout 早期披露的 BadBazaar 关联样本）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店上架与社群定向引流

* **行为序列与强迫交互**：
  1. 攻击者基于开源的 Signal for Android 与 Telegram Android 客户端源码植入 BadBazaar 间谍代码，分别打包为 Signal Plus Messenger 与 FlyGram，无地区限制地上传至 Google Play 与三星 Galaxy Store 官方应用商店，并同步架设专属分发网站 `signalplus[.]org` 与 `flygram[.]org`。
  2. 在商店介绍页中，Signal Plus Messenger 将自身包装为“在原版 Signal 基础上增加了隐私、安全与聊天分类功能的增强改进版”，并配有“比 Signal 更好、更安全”的宣传横幅与伪造/刷评的 4.2～5.0 高分评价。
  3. 针对特定目标群体，2020 年 7 月 26 日，一名成员在拥有超过 1,300 人的维吾尔语 Android 应用分享 Telegram 群组中发布 Google Play 上的 FlyGram 下载链接，将其推荐为“多语言版 Telegram 应用”以诱导群成员下载。
* **真实诱骗原话 / 界面文案**：

> **【商店应用介绍与宣传横幅原话（Signal Plus Messenger）】**
> * `"Signal Plus is a modified instantaneous communication App of the original Signal with additional features that includes the privacy and security ..."`（Signal Plus 是原版 Signal 的改进版即时通讯应用，具有包括隐私和安全在内的附加功能……）
> * `"SignalPlus: Be better and more secure than Signal."`（SignalPlus：比 Signal 更好、更安全。）
> * `"Chats categorization"`（聊天分类）
> * `"Bug fixes."`（商店“更新内容”栏：修复已知问题。）
>
> **【原文转述话术（FlyGram Telegram 群组引流）】**
> * 2020 年 7 月 26 日，维吾尔语 Telegram 群组中的一名用户在发布 FlyGram 的 Google Play 链接时，附带说明诱导成员下载一款“多语言 Telegram 应用（a multilanguage Telegram app）”。

![阶段 1 实景（报告原图）：Signal Plus Messenger 在 Google Play（左）与三星 Galaxy Store（右）的上架详情页，显示开发者 Brad Shannon、4.2/5.0 评分及“比 Signal 更好、更安全”的宣传文案](../../../../assets/report_screenshots/p1_perm/www-welivesecurity-com-bc476d2fbf_ba722ada.png)

#### 阶段 2：下载安装与正常登录麻痹

* **行为序列与强迫交互**：
  1. 受害者无论从 Google Play、三星 Galaxy Store 还是 `signalplus[.]org` / `flygram[.]org` 下载安装，最终获得的均为植入了 BadBazaar 恶意代码的篡改客户端。
  2. 首次启动应用后，FlyGram 与 Signal Plus Messenger 均完整保留并运行原版 Telegram 与 Signal 的正常注册/登录流程及全部即时通讯界面，使受害者在日常使用中无法察觉异常、不会主动卸载。
  3. 在 FlyGram 中，甚至在用户尚未完成 Telegram 登录之前，后台便已开始连接 `flygram[.]org:4432` 回传基础设备信息（IMEI、MAC 地址、运营商、语言、时区），并根据服务端指令决定是否进一步窃取通讯录、通话记录、已安装应用、Google 账户、位置及 Wi-Fi 信息；此外，服务端还可下发 `flygram.apk` 更新链接诱导用户手动安装升级包。
  4. 在 Signal Plus Messenger 中，用户通过原版登录流程完成账号登录后，应用即开始向 `signalplus[.]org:4332` 回传 IMEI、手机号、MAC 地址、运营商、位置、Wi-Fi 信息、Google 账户邮箱、通讯录以及 Signal 账户保护 PIN 码（若用户已开启）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（界面完全复用原版 Signal / Telegram 登录与功能流程）。

#### 阶段 3：端内“Cloud Sync”云备份诱导与“关联设备”静默劫持

* **行为序列与强迫交互**：
  1. **FlyGram 路径（主动诱导开启云同步）**：在正常 Telegram 功能之上，攻击者在 FlyGram 端内自行开发并嵌入了名为 **Cloud Sync** 的专属功能入口，声称允许用户将 Telegram 联系人、头像、群组、频道等数据备份至云端并在需要时恢复。用户被界面引导注册并登录一个专用同步账号（直接调用攻击者 C2 `flygram[.]org:4432` 的接口），开启后即主动将全量 Telegram 备份上传至攻击者服务器。
  2. **Signal Plus Messenger 路径（免扫码静默关联攻击者设备）**：在合法 Signal 客户端中，关联 Signal Desktop 或 Signal iPad 必须由用户扫描二维码并在确认页面手动点击 `Link device`（关联设备）按钮。Signal Plus Messenger 篡改了该交互逻辑：后台先根据回传信息筛选出高价值特定目标，由 C2 服务器下发包含攻击者桌面端公钥与 UUID 的 `sgnl://linkdevice?uuid=...&pub_key=...` 链接，随后直接在代码层绕过二维码扫描与用户确认/通知机制，静默触发 `Link device` 绑定动作，将受害者手机与攻击者控制的 Signal Desktop 自动关联（ESET 通过 Frida 验证该静默绑定可在无任何交互与提示下完成；攻击者无法将其从系统的 `Settings -> Linked devices` 菜单中隐藏，但普通用户极少主动检查）。
  3. 此外，两款恶意应用均滥用客户端内置的合法代理机制，将流量路由至攻击者配置的代理服务器（Signal Plus 最多接收 6 个 `proxy*.signalplus[.]org` 代理，FlyGram 接收 5 个 IP 代理），借此记录受害者通信元数据。
* **真实诱骗原话 / 界面文案**：

> **【端内功能界面标签】**
> * `"Cloud Sync"`（FlyGram 新增功能名称：云同步，界面提供登录/注册同步账号与开启数据同步开关）
> * `"Link device"`（Signal 原版“关联设备”按钮与功能入口，被恶意代码在后台免扫码静默触发）
> * `"Settings" -> "Linked devices"`（设置 -> 已关联设备菜单）
>
> **【原文转述话术（FlyGram Cloud Sync 功能诱导说明）】**
> * FlyGram 在原版功能之外界面引导用户注册“Cloud Sync”账号，声称该功能允许用户备份并恢复 Telegram 联系人、头像、群组及频道等数据（实际备份直接上传至攻击者控制的 `flygram[.]org:4432` 服务器）。

#### 阶段 4：长期静默窃密与加密通信实时镜像

* **行为序列与强迫交互**：
  1. 对于开启了 FlyGram **Cloud Sync** 的超 13,951 名真实用户，攻击者可直接在 C2 服务器获取其完整备份（不含实际聊天消息正文，但涵盖联系人、头像、群组与频道等社交图谱），并同步接收应用压缩外传的 `/data/data/org.telegram.messenger/shared_prefs` 内部配置文件（含账户令牌、最近通话号码、应用语言等）。
  2. 对于被筛选并静默完成 **Linked devices** 绑定的 Signal Plus Messenger 受害者，攻击者控制的 Signal Desktop 端可实时接收并解密受害者后续收发的所有端到端加密 Signal 消息，实现对 Signal 通信的长期隐蔽窃听。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **BadBazaar 家族同源特征与运营商筛选**：Signal Plus Messenger 与 FlyGram 包含与 Lookout 披露的 BadBazaar 样本（SHA-1：`E368DB837EDF340E47E85652D6159D6E90725B0D`）高度一致的独有类名、设备信息/Wi-Fi 信息采集代码，以及专门检测设备移动网络运营商是否属于中国运营商的逻辑。
* **Signal 静默关联设备 URI 劫持**：正常关联协议格式为 `sgnl://linkdevice?uuid=<redacted>fV2MLK3P_FLFJ4HOpA&pub_key=<redacted>1cCVJIyt2uPJK4fWvXt0m6XEBN02qJG7pc%2BmvQa`。BadBazaar 绕过相机扫码与用户点击确认流程，直接接收 C2 返回的 URI 并触发底层 `Link device` 绑定逻辑；针对仅向特定受害者下发 URI 的服务端筛选机制，ESET 使用 Frida 插桩复现了无任何交互与通知的静默绑定过程。
* **FlyGram 内部目录打包外传**：恶意代码遍历 `/data/data/org.telegram.messenger/shared_prefs` 目录，排除 `.jpg` 与 `.png` 文件后将其余内部配置文件压缩保存至 `/data/data/org.telegram.FlyGram/cache/tgmcache/tgdata.rc`，随后上传至 `flygram[.]org:4432`。
* **FlyGram SSL Pinning 抗流量分析**：FlyGram 在 `org.telegram.Api.Utils.CertUtils` 类中实现了 SSL 证书锁定（SSL Pinning），预置证书位于 `/res/raw/telemon_client.cer`，证书通用名（CN）为 `WMSvc-WIN-50QO3EIRQVP`，以阻止安全分析人员和沙箱拦截解密其与 C2 之间的 HTTPS 通信（Signal Plus Messenger 则未部署该 SSL Pinning 机制）。
* **Cloud Sync 顺序账号 ID 泄露规模**：FlyGram C2 服务器的 Cloud Sync 注册接口为每个新注册用户返回严格递增的顺序数字 ID，借此可直接观测到当时至少已有 `13,953` 个账号激活了该云同步功能。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: BadBazaar Trojanized Signal and Telegram Apps](https://www.welivesecurity.com/en/eset-research/badbazaar-espionage-tool-targets-android-users-trojanized-signal-telegram-apps)

# [事件] MITRE ATT&CK Android短信控制规范（T1582）：默认短信处理程序接管（SMS_DELIVER）与未授权发送、拦截隐藏及篡改短信库关联检测

* **攻击类型**：未授权短信控制与短信数据库篡改（MITRE ATT&CK Mobile `T1582`：`SMS Control`，所属战术 `Impact`，战术类型 `Post-Adversary Device Access`，MTC 编号 `APP-16`、`CEL-41`）——通过申请 `RECEIVE_SMS` / `SEND_SMS` 权限及切换设备**默认短信处理程序（Default SMS Handler）**注册 `SMS_DELIVER` 广播意图，进而向系统 `SMS Content Provider` 写入权限突破隔离，实现未授权发送、拦截隐藏与任意插入/修改/删除系统短信库记录
* **活跃时间与地区**：MITRE ATT&CK `T1582` 条目创建于 2020 年 9 月 11 日，最后修订于 2026 年 5 月 12 日（版本 `1.1`） · 全球 Android 终端（参考文献涵盖针对欧洲、美国、加拿大、印度、澳大利亚、德国、巴基斯坦、中东与维吾尔语区目标的银行木马、间谍软件与蠕虫传播行动） · 共收录 **32 个在野恶意软件家族实例（Procedure Examples）**
* **涉事软件与样本**：
  * **涉权系统权限与控制机制**：`RECEIVE_SMS`、`SEND_SMS`、Android 默认短信处理程序角色（Default SMS Handler）、`SMS_DELIVER` 广播意图（Broadcast Intent）、`SMS Content Provider`（设备短信数据库直接写权限）
  * **短信删改、隐藏与转发家族**：`Anubis`（`S0422`，收发及删除）、`BusyGasper`（`S0655`，开机发送、外发日志与自定义内容并删除设备全部短信）、`Dendroid`（`S0301`，发送与阻断）、`Drinik`（`S1054`，窃取来信并发送）、`Escobar`（`S1092`，修改、发送及删除）、`Exobot`（`S0522`，转发）、`LightSpy`（`S1185`，发送与删除）、`Mandrake`（`S0485`，阻断、转发、隐藏及发送）、`Rotexy`（`S0411`，自动回复并可选删除）、`SharkBot`（`S1055`，隐藏与发送，且可主动更改设备默认短信处理程序）、`Stealth Mango`（`S0328`，删除来自特定号码或包含特定字符串的来信）、`TrickMo`（`S0427`，删除）、`WolfRAT`（`S0489`，删除与发送）
  * **未授权发送、蠕虫扩散与 USSD 控制家族**：`AhRat`（`S1095`）、`AndroRAT`（`S0292`）、`Asacub`（`S0540`）、`Cerberus`（`S0480`）、`Corona Updates`（`S0425`）、`Crocodilus`（`S9004`，向指定号码、号码列表或全部联系人发送短信，并可执行 USSD 请求）、`Desert Scorpion`（`S0505`）、`FakeSpy`（`S0509`）、`FluBot`（`S1067`，向感染设备通讯录联系人发送短信钓鱼消息）、`Ginp`（`S0423`）、`GodFather`（`S1231`，申请 `SEND_SMS` 权限）、`GoldenEagle`（`S0551`，向攻击者控制号码发送短信）、`GPlayed`（`S0536`）、`Red Alert 2.0`（`S0539`）、`S.O.V.A.`（`S1062`）、`SilkBean`（`S0549`）、`SpyC23`（`S1195`）、`TangleBot`（`S1069`）、`TERRACOTTA`（`S0545`）、`Tiktok Pro`（`S0558`）
  * **具体包名、哈希与 C2 指标**：本条目为 MITRE ATT&CK 技术规范，原文未逐一列出各样本独立包名、C2 域名或文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：索取收发短信权限并夺取默认短信处理程序控制权

* **行为序列与强迫交互**：
  1. 恶意 Android 应用根据攻击意图在安装或运行期请求 `RECEIVE_SMS` 或 `SEND_SMS` 权限（例如 `GodFather` `S1231` 明确申请 `SEND_SMS` 权限以获得发信能力）。
  2. 为突破自 Android KitKat（4.4）起对第三方应用写入系统短信数据库的限制，攻击者进一步诱导用户或利用程序化手段将恶意应用切换为设备**默认短信处理程序（Default SMS Handler）**；例如 `SharkBot`（`S1055`）即具备直接更改设备当前默认短信处理应用的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：注册 SMS_DELIVER 广播意图，独占拦截、阻断与隐藏来信

* **行为序列与强迫交互**：
  1. 一旦成为设备默认短信应用，恶意程序即可注册高优先级的 `SMS_DELIVER` 广播意图（Broadcast Intent），从而截断或屏蔽系统原生短信应用的收信流程。
  2. 多款银行木马与间谍软件借此在后台拦截、屏蔽或向受害者隐藏关键短信（如银行动账通知、C2 短信指令或安全提示）：
     * `Mandrake`（`S0485`）可阻断、转发、隐藏并发送短信；
     * `SharkBot`（`S1055`）可静默隐藏并外发短信；
     * `Dendroid`（`S0301`）可阻断特定来信；`Exobot`（`S0522`）可静默转发来信；`Drinik`（`S1054`）窃取来信并外发；
     * `Rotexy`（`S0411`）可自动回复短信；`Stealth Mango`（`S0328`）按指定发件号码与特定关键词字符串精准过滤目标来信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：后台/锁屏静默外发短信、传播钓鱼载荷与执行 USSD 请求

* **行为序列与强迫交互**：
  1. 依托已获取的 `SEND_SMS` 权限或默认短信角色，恶意程序在**后台运行甚至设备处于锁屏状态、无近期用户交互**的条件下，向外部号码发送未经用户授权的短信，用以隐藏 C2 通信、横向扩散恶意软件或产生外部计费/控制影响：
     * **通讯录蠕虫式钓鱼扩散**：`FluBot`（`S1067`）主动向受感染设备通讯录中的其他联系人发送短信钓鱼消息；`Crocodilus`（`S9004`）支持向指定单一号码、自定义号码清单或**全部通讯录联系人**批量发送短信，同时支持执行非结构化补充服务数据（`USSD`）请求。
     * **定时触发与日志/指令外传**：`BusyGasper`（`S0655`）在设备开机重启后自动发送短信、外发设备日志信息以及向攻击者指定号码发送自定义内容短信；`GoldenEagle`（`S0551`）向攻击者控制的号码发信；其余如 `AhRat`、`AndroRAT`、`Asacub`、`Cerberus`、`Corona Updates`、`Desert Scorpion`、`FakeSpy`、`Ginp`、`GPlayed`、`Red Alert 2.0`、`S.O.V.A.`、`SilkBean`、`SpyC23`、`TangleBot`、`TERRACOTTA`、`Tiktok Pro` 均具备未授权发信能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：直写 SMS Content Provider，任意插入、篡改或清空短信库抹痕

* **行为序列与强迫交互**：
  1. 拥有 `SMS_DELIVER` 注册能力的默认短信应用直接获得了向 `SMS Content Provider`（对应系统底层 `SmsProvider` 与设备消息数据库）执行**写入**操作的权限。
  2. 攻击者借此能力对本机短信数据库实施任意插入（insert）、修改（modify）或删除（delete），彻底隐匿 C2 往来、银行核验短信或恶意群发痕迹：
     * `Escobar`（`S1092`）同时支持修改、发送与删除短信；
     * `BusyGasper`（`S0655`）可一次性**删除设备上的全部短信**；
     * `Anubis`（`S0422`）、`LightSpy`（`S1185`）、`TrickMo`（`S0427`）、`WolfRAT`（`S0489`）、`Rotexy`（`S0411`）及 `Stealth Mango`（`S0328`）均会在窃密或触发指令后定向删除目标或已发短信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Android 默认短信控制权机制（MITRE ATT&CK `T1582`）**：
  * 核心权限面为 `RECEIVE_SMS` 与 `SEND_SMS`；
  * 当应用被设为设备默认短信处理程序后，可注册 `SMS_DELIVER` 广播意图并获得 `SMS Content Provider`（`SmsProvider.java`）写入权限，从而直接对设备本地消息数据库执行增、改、删操作。
* **MITRE 控制面关联检测策略（`DET0599` / `AN1645`：Detection of SMS Control）**：
  * **控制面关联模型**：防御侧需将应用持有的短信权限状态或默认短信处理程序角色，与随后在常规预期通信工作流之外发生的未授权短信发送、接收拦截、数据库修改、删除或隐藏行为进行关联分析。
  * **Android 可观测控制面核心信号**：
    1. 持有 `SEND_SMS` 或 `RECEIVE_SMS` 权限能力；
    2. 发生默认短信处理程序变更，或实际行使 `SMS_DELIVER` 广播语义；
    3. 与 `SMS Content Provider` 或底层消息数据库产生直接读写交互；
    4. 短信收发或删改活动发生在**后台状态或设备锁屏状态下，且之前缺乏近期真实用户界面交互**。
* **官方缓解措施（`M1011`：User Guidance）**：
  * 引导用户对授予短信访问权限的应用保持高度谨慎，切勿将自身不认识或不信任的第三方应用设为设备默认短信处理程序。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SMS Control, Technique T1582 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1582)

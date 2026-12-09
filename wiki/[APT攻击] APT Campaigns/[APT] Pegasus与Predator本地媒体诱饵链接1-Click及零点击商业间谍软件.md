# [APT] Pegasus与Predator本地媒体诱饵链接1-Click及零点击商业间谍软件

* **攻击类型**：商业雇佣兵间谍软件定向监控（Mercenary / Commercial Spyware）— 1-Click 本地语言新闻诱饵链接钓鱼（Viber / WhatsApp / SMS / Signal）与 Zero-Click 零点击漏洞利用投递，辅以过期/失效链接跳转真实新闻域名（`n1info.com`）掩饰与端侧隐蔽驻留
* **活跃时间与地区**：2023 年初至 2026 年持续曝光（塞尔维亚案例：2023 年 7 月首次 1-Click 企图、2023 年 11 月零点击攻击、2024 年 12 月《数字监狱》报告披露、2025 年 2 月 14 日再次定向投递两位 BIRN 调查记者；安哥拉案例：2023 年初起活跃，2024 年 4–6 月持续对知名记者实施长达数周的 WhatsApp 养号与 12 次 1-Click 链接投递；同期 2025 年巴基斯坦俾路支省人权律师亦遭 Predator 攻击） · 塞尔维亚、安哥拉、巴基斯坦及欧洲多国 · 塞尔维亚 BIRN 两名调查记者同日遭同一号码投递；安哥拉记者在 5 月 3 日至 6 月 16 日间累计收到至少 13 条恶意链接（5 月 3 日首条、5 月 4 日点击感染 1 次、5 月 4 日至 6 月 16 日间再收到 11 条后续链接）
* **涉事软件与样本**：
  * **商业间谍软件家族与开发商**：Pegasus（NSO Group 开发，面向 iOS / Android）；Predator（Intellexa 开发，面向 iOS / Android）；同属商业间谍软件对照实样：OSX.Crisis / Morcut（Hacking Team 早期 macOS 植入体）
  * **投递通道与诱饵身份**：塞尔维亚电信（Telekom Srbija）归属手机号 `+381659940263`（Viber 账号）及 `+381 65 2708215`（WhatsApp 账号）；安哥拉本地未知号码 WhatsApp 账号（冒充关注社会经济事务的本地大学生群体）；SMS、Signal
  * **诱饵跳转域名与载荷特性**：过期/失效 Pegasus 链接统一重定向至塞尔维亚独立新闻站点 `https://n1info.com` 充当掩护页；Predator 恶意域名经实验室网络取证确认归属 Intellexa 感染基础设施（具体完整 8 位随机路径 URL 由国际特赦组织打码脱敏）
  * **关联本地实样（商业间谍软件 macOS 对照）**：`OSX.Crisis (Morcut)`（`Crisis (Morcut)/install`，32 位 i386 无签名 Mach-O，`791,264` 字节，主载荷 SHA-256 `58e4e4853c6cfbb43afd49e5238046596ee5b78eca439c7d76bd95a34115a273`，归档 SHA-256 `3152702dfe63c464d83761a7410afb17ef003efd17e56f61d41b60c904f61c7f`，已入库 `样本总库_All_Samples`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：精准选标与社交破冰 / 本地新闻诱饵链接投递

* **行为序列与强迫交互**：
  1. **案例一（2025 年 2 月 14 日塞尔维亚 BIRN 调查记者遭 Pegasus 1-Click 投递）**：巴尔干调查报道网络（BIRN）两名长期调查有组织犯罪、政府腐败及战争罪行的资深记者同日收到来自塞尔维亚国有电信运营商 Telekom Srbija 同一号码 `+381659940263` 的 Viber 陌生消息。
     - **12:55 当地时间（Android 手机）**：记者 Jelena Veljković 收到该号码发来的附带链接消息（在手机屏幕上显示为待接收的模糊消息预览，她未接受请求并很快删除，但同僚交流后发现异常）；
     - **13:46 当地时间（iPhone）**：使用化名“Bogdana”的资深调查记者（前一天刚与包括接近政府人士在内的敏感信源会面，正在撰写外资与国家腐败报道）收到同一号码发来的塞尔维亚语口语化消息，内含隐晦暗示信源/人物动向的提问与一条带 8 位随机路径的塞尔维亚语域名超链接。由于她怀疑这可能是针对其信源的陷阱而保持警惕，并未点击该链接。
  2. **另一起塞尔维亚 Pegasus WhatsApp 投递变体**：国际特赦组织安全实验室亦记录了另一宗通过 `+381 65 2708215` 经 WhatsApp 发起的攻击：20:10 攻击者先发“Hej”试探，20:12 紧接发来祝贺某人名字终于登上 N1 电视台的寒暄消息，并附上伪装成 `.com` 新闻文章的 1-Click 感染链接。
  3. **案例二（2024 年 4–6 月安哥拉记者遭 Predator 长周期养号 + 连续 1-Click 投递）**：曾任安哥拉记者工会（SJA）秘书长的知名记者兼维权法学家 Teixeira Cândido，在 2024 年 4 月至 6 月期间的 iPhone WhatsApp 上持续收到来自安哥拉未知号码的消息。发送者使用常见的安哥拉人名作为资料名，伪装成“对国家社会经济事务感兴趣的大学生群体”成员，先经历一段时间的日常沟通建立信任（rapport），随后于 2024 年 5 月 3 日当地时间 16:18 发送首条 Predator 恶意链接，并在接下来数周内连续发送多条伪装成新闻文章和真实网站的链接及催促点击的话术。
* **真实诱骗原话 / 界面文案**：

> **【案例一：2025-02-14 塞尔维亚 Viber 诱骗消息原话（截图实录 & 报告正文）】**
> * `"Imaš li i ti info da je on sledeći? Ja sam nešto potpuno drugačije čula.. https://[redacted]i.net/[redacted]"`（报告英文转引：`"Do you have info that he is next? I heard something completely different,"`；直译：“你也有消息说他是下一个吗？我听到的完全是另一回事……”）
>
> **【塞尔维亚 WhatsApp 诱骗消息原话（截图实录）】**
> * `"Hej"`（20:10 发送，直译：“嗨”）
> * `"Samo sam htela da cestitam sto se Gagijevo ime najzad pominje i na N1. Bravo za postene i casne ljude. 🥰"` + `https://[redacted].com/[redacted]`（20:12 发送，直译：“我只是想祝贺 Gagi 的名字终于在 N1 上被提到了。为正直诚实的人们喝彩。🥰”）
>
> **【原文转述话术（安哥拉 Predator 案例）】**
> * 国际特赦组织报告指出，发件人在 WhatsApp 个人资料中使用常见安哥拉人名，自称是“关注该国社会和经济事务的学生群体”成员，先与 Teixeira Cândido 互动建立信任关系，再自 5 月 3 日 16:18 起接连发送伪装为新闻报道和看似真实网站的链接，并在后续消息中不断鼓励/催促其打开链接。

![阶段 1 实景（报告原图）：2025-02-14 塞尔维亚调查记者 Bogdana iPhone 端 Viber 收到的来自 +381659940263 的 Pegasus 1-Click 诱骗消息截图](../assets/report_screenshots/p5_apt/securitylab-amnesty-org-2932573fa4_27d6c257.png)

![阶段 1 实景（报告原图）：塞尔维亚 WhatsApp 端收到的来自 +381 65 2708215 假借 N1 新闻祝贺话术投递 Pegasus 感染链接的截图](../assets/report_screenshots/p5_apt/securitylab-amnesty-org-2932573fa4_dadb079e.png)

#### 阶段 2：点击触发浏览器漏洞利用链与过期链接诱饵跳转（或零点击投递）

* **行为序列与强迫交互**：
  1. **1-Click 浏览器漏洞触发与防怀疑跳转机制（Pegasus）**：一旦目标点击 Viber/WhatsApp 中的短链，恶意域名会先加载漏洞利用链（Exploit Chain）攻破移动设备浏览器并向系统植入间谍软件代理。如果设备系统版本不存在对应漏洞、一次性链接已被使用或已过期失效，塞尔维亚 Pegasus 基础设施被统一配置为自动重定向至真实当地媒体网站 `https://n1info.com`（国际特赦组织在安全环境中实测打开“Bogdana”收到的链接时即跳转至该页面，且与 2023 年 7 月针对塞尔维亚抗议领袖的 1-Click 攻击手法完全一致），令受害者误以为只是点开了一条普通新闻链接或页面跳转。
  2. **Zero-Click 零点击无交互投递（Pegasus 历史同案）**：报告同时提及 2023 年 11 月在塞尔维亚记录到的两起针对公民社会成员的 Pegasus 零点击攻击——无需受害者点击任何链接即可在后台完成漏洞触发与载荷植入。
  3. **安哥拉 Predator 点击感染（2024 年 5 月 4 日）**：Teixeira Cândido 在 5 月 3 日未中招后，于 5 月 4 日疑似打开了攻击者发来的其中一条恶意链接，导致其 iPhone 成功感染 Predator 间谍软件。当晚手机重启后，该驻留感染似乎被清除；但 5 月 4 日至 6 月 16 日间，攻击者仍不甘心地连续补发了 11 条 Predator 感染链接（因未再被打开而全部失败）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增话术（通过重定向至真实新闻页 `n1info.com` 消除受害者疑心）。

#### 阶段 3：系统特权获取与无痕驻留对抗取证

* **行为序列与强迫交互**：
  1. **Pegasus / Predator 端侧隐蔽驻留**：漏洞链攻破浏览器并提权后，商业间谍软件在设备内存或隐藏组件中驻留运行。报告指出 Predator 在设计上刻意避免在目标设备上留下持久化痕迹，从而极大增加独立数字取证与滥用审计的难度；部分 iOS 感染在设备重启后清除（如安哥拉记者 5 月 4 日晚重启手机后感染终止，国际特赦组织安全实验室系通过分析其手机 5 月 4 日当天遗留的网络通信取证痕迹及已知 Predator 感染域名完成归因）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的诱骗文案（静默执行）。

#### 阶段 4：全维度手机隐私窃密与实时监听

* **行为序列与强迫交互**：
  1. **无限制数据访问与环境窃听**：报告证实，Predator 一旦成功植入目标移动设备，即可获取对设备的无限制访问权限，完整窃取本地存储及传输中的全部敏感数据，包括加密即时通讯应用聊天记录、音频录音、电子邮件、设备实时地理位置、屏幕截图、照片、已保存密码、通讯录与通话记录，并可远程静默激活设备麦克风实施环境窃听。
  2. **长期心理威慑与社会工程延伸**：被攻击记者反映，此类商业间谍软件不仅威胁个人与家庭隐私，更直接危及曾与其通过手机联系的政府内部及调查线人安全，迫使记者放弃便捷电子通信转回线下当面联络。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方文案。

---

### 真实样本静态逆向与代码对抗特征

本案原始网页报告（Amnesty International Security Lab / Amnesty USA）聚焦于通信链路、消息截屏取证与网络通信域痕迹归因，未公开 Pegasus/Predator 二进制样本代码。本地样本库挂载了一例早期商业雇佣兵间谍软件对照实样 **`OSX.Crisis (Morcut)`**（Hacking Team）：
* **实样文件与二进制结构**：解包实体为无扩展名 `install`（体积 `791,264` 字节，SHA-256 `58e4e4853c6cfbb43afd49e5238046596ee5b78eca439c7d76bd95a34115a273`）。文件头魔数 `cefaedfe07000000` 确认为 32 位 i386 Mach-O 可执行文件（`ncmds=15`）。
* **反静态分析与签名特征**：该 Mach-O 采用无签名分发（`code_sig.signed=false`，无 Entitlements 与证书链），且符号表经过高度裁剪（`sym_count` 仅 `18` 项），二进制内部无明文 API 符号、URL、框架列表或高价值行为字符串，静态层表现为高度不透明的编译载荷，需依赖运行时行为监控（如对录屏、键盘监控、麦克风调用及 `launchd` 驻留的动态拦截）进行兜底识别。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Serbia: Journalists targeted with Pegasus spyware - Amnesty International Security Lab](https://securitylab.amnesty.org/latest/2025/03/journalists-targeted-with-pegasus-spyware)
  * [Angola: Prominent Journalist Hacked with Predator Spyware - Amnesty International USA](https://www.amnestyusa.org/press-releases/angola-prominent-journalist-hacked-with-predator-spyware)
* **真实下载样本**：
  * **商业间谍软件对照实样（Hacking Team OSX.Crisis / Morcut）**：主载荷 SHA-256 `58e4e4853c6cfbb43afd49e5238046596ee5b78eca439c7d76bd95a34115a273`（归档 SHA-256 `3152702dfe63c464d83761a7410afb17ef003efd17e56f61d41b60c904f61c7f`，来源 Objective-See 本地库） | 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.Crisis-HackingTeam_58e4e4853c6c_Crisis (Morcut).zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.Crisis-HackingTeam_58e4e4853c6cfbb4.bin`

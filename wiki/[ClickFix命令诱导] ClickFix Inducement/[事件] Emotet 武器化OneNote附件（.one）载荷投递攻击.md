# [事件] Emotet 武器化OneNote附件（.one）载荷投递攻击

* **攻击类型**：恶意附件视觉遮罩点击诱导 / 垃圾邮件线程劫持投递（OneNote `.one` 内嵌隐藏 VBScript 载荷投递）
* **活跃时间与地区**：2021 年 11 月重启至 2023 年 4 月初趋于沉静（其中 OneNote `.one` 专项战役活跃于 2023 年 3 月 13 日至 3 月 18 日，并发伴随 3 月 8 日 Word 宏发票战役与 3 月 20 日美国国税局 IRS 税务诱饵战役） · 波及全球个人与企业用户；ESET 2022 年 1 月至 2023 年 6 月检测遥测显示主要集中于日本（43%）、意大利（13%），剔除前两国后为西班牙（5%）、墨西哥（5%）、南非（4%）及全球其他地区（原文未披露具体感染台数与涉案金额）
* **涉事软件与样本**：运营组织与恶意家族：Mealybug（又称 TA542）运营的 Emotet 僵尸网络与模块化木马；诱饵载体与附件：武器化 Microsoft OneNote 文件（`.one`，内嵌隐藏 VBScript）、伪装商业发票的 Word 文档、仿冒美国国税局（IRS）的 `W-9 form.zip`；衍生功能模块：`Win64/Emotet.AL`（`Systeminfo`、`Hardwareinfo`、`Thunderbird Email Stealer`、`Thunderbird Contact Stealer`、`x64` 下载器）、`Win64/Emotet.AO`（`Google Chrome Credit Card Stealer`）、`Win64/Emotet.AQ`（Timer Queue 混淆版及带 `C:\JSmith\Loader` 调试日志版下载器）、`Win32/Emotet.DG`（`x86` 下载器），以及滥用 NirSoft `MailPassView` 与 `WebBrowserPassView` 的窃密模块、`Outlook Email/Contact Stealer` 和 `Spammer` 模块；代表性样本 SHA-1 包括：`0CEB10940CE40D1C26FC117BC2D599C491657AEB`、`8852B81566E8331ED43AB3C5648F8D13012C8A3B`、`F2E79EC201160912AB48849A5B5558343000042E`、`CECC5BBA6193D744837E689E68BC25C43EDA7235`、`D5FDE4A0DF9E416DE02AE51D07EFA8D7B99B11F2`、`1B6CFE35EF42EB9C6E19BCBD5A3829458C856DBC`、`D938849F4C9D7892CD1558C8EDA634DADFAD2F5A`、`1DF4561C73BD35E30B31EEE62554DD7157AA26F2`、`05EEB597B3A0F0C7A9E2E24867A797DF053AD860`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：邮件线程劫持与 `.one` 恶意附件投递

* **行为序列与强迫交互**：
  1. 在微软自 2022 年 7 月底默认禁用互联网来源 Office 文档的 VBA 宏后，Mealybug（TA542）于 2022 年底测试了 LNK 与 XLL 等替代载体，并于 2023 年 3 月接连发起三波不同诱饵手法的恶意垃圾邮件战役。
  2. 在 2023 年 3 月 13 日至 3 月 18 日的 OneNote 战役中，攻击者利用 `Spammer` 模块与此前窃取的邮件内容及联系人关系图谱，采用**邮件回复链劫持（Reply-chain attack）**手法，将恶意邮件伪装成受害者既有商务会话的回复，向目标邮箱投递内嵌 VBScript 的 OneNote 文件（`.one`）。
  3. 与此同时，2023 年 3 月 8 日与 3 月 20 日前后还并行投递了伪装商业发票的带宏 Word 文档，以及冒充美国联邦政府机构内国税局（IRS）催缴所得税的 `W-9 form.zip` 附件。
* **真实诱骗原话 / 界面文案**：原文未披露邮件正文具体诱骗文本，仅披露其以既有邮件会话回复或商业发票、IRS `W-9` 表格名义进行投递。

#### 阶段 2：视觉遮罩伪装受保护页面与假「表示 / 查看」按钮诱导点击

* **行为序列与强迫交互**：
  1. 受害者双击打开邮件中的 `.one` 附件后，Microsoft OneNote 客户端展示一个外观看似处于“受保护”状态的页面。
  2. 页面视觉元素（图形遮罩层）要求受害者点击页面上的「表示」（View / 查看）按钮，以解锁并浏览所谓的受保护文件内容；实际上，该图形按钮元素下方覆盖并隐藏着攻击者预先嵌入的恶意 VBScript 脚本文件。
* **真实诱骗原话 / 界面文案**：

> **【OneNote 伪装界面按钮文案】**
> * `「表示」`（显示 / 查看——伪装受保护 OneNote 页面提示用户点击以查看文件内容的图形按钮）
>
> **【原文转述话术】**
> * 打开 `.one` 文件后页面显示为看似受保护的文档，要求目标用户点击「表示」按钮以查看文件内容。

#### 阶段 3：利用确认弹窗习惯性点击触发内嵌 VBScript 下载器

* **行为序列与强迫交互**：
  1. 当受害者点击界面上的「表示」按钮时，实则触发了图形元素背后隐藏的 VBScript 附件。
  2. 此时 OneNote 会弹出内置安全提示，警告打开该嵌入内容可能存在恶意风险；但攻击者正是利用部分用户面对软件确认弹窗时习惯性直接点击确认的操作惯性，促使用户放行脚本执行。
  3. 隐藏的 VBScript 启动后立即访问攻击者控制或被入侵的外部节点，下载并加载 64 位（或 32 位）Emotet 主下载器 DLL 模块（采用 ECDH 椭圆曲线密钥交换与数字签名验证，辅以控制流平坦化、结构体顺序与常量掩码随机化，以及自 2022 年第四季度起引入的多线程 Timer Queue 回调混淆）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：主机指纹甄别、邮箱关系图谱窃密与商业横向扩散

* **行为序列与强迫交互**：
  1. 感染终端后，Emotet 首先部署 `Systeminfo`（执行 `systeminfo`、`ipconfig /all`、获取运行进程列表；2022 年 10 月前曾采集 `nltest /dclist:` 与 `GetTickCount` 运行时长）与 `Hardwareinfo`（采集计算机名、用户名、OS 主次版本、会话 ID、CPU 品牌字符串及内存大小/使用情况），用于向操作者校验受害机真实性并过滤安全研究人员环境与沙箱。
  2. 通过验证后，下发多款窃密模块收割资产：
     - **浏览器信用卡窃取（`Google Chrome Credit Card Stealer`）**：静态链接 SQLite3 查询 `%LOCALAPPDATA%\Google\Chrome\User Data\Default\Web Data` 中的 `credit_cards` 表（`name_of_card`、`expiration_month`、`expiration_year`、`card_number_encrypted`），并利用 `%LOCALAPPDATA%\Google\Chrome\User Data\Local State` 中的密钥解密卡号后回传 C&C。
     - **邮箱与凭证窃取**：通过 `Outlook Email/Contact Stealer`、`Thunderbird Email/Contact Stealer`（遍历 MBOX 收发邮件并构建内部通联图谱以筛选高频联系人）以及滥用 NirSoft `MailPassView` 与 `WebBrowserPassView` 窃取邮箱账号密码、浏览器凭证与往来邮件。
  3. 被筛选出的高信任度邮箱联系人与会话线程随后交由 `Spammer` 模块，用于下一轮回复链垃圾邮件扩散，并为第三方恶意家族提供落地分发通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **加密通信与反分析架构**：重启后的 Emotet 将加密体系由 RSA 切换为椭圆曲线密码学（ECC），每个下载器模块均内置两枚公钥，分别用于椭圆曲线迪菲-赫尔曼（ECDH）密钥交换与数字签名校验；同时采用 64 位编译、控制流平坦化（Control Flow Flattening）、结构体字段顺序随机化、指令常量掩码计算，以及基于 Windows 线程池定时器队列（Timer Queue）的多线程回调函数共享状态值，显著提高静态逆向与动态跟踪复杂度。
* **敏感文件与 SQLite 数据库读取路径**：
  * `%LOCALAPPDATA%\Google\Chrome\User Data\Default\Web Data`（查询 `credit_cards` 表）
  * `%LOCALAPPDATA%\Google\Chrome\User Data\Local State`（提取解密主密钥）
  * `C:\JSmith\Loader`（2023 年初异常 Epoch 样本中新增的本地内部状态调试输出文件路径）
* **代表性模块与 C&C 网络特征（节选）**：
  * 核心模块 SHA-1：`0CEB10940CE40D1C26FC117BC2D599C491657AEB`（`Win64/Emotet.AQ` Timer Queue 混淆下载器）、`8852B81566E8331ED43AB3C5648F8D13012C8A3B`（`Win64/Emotet.AL` x64 下载器）、`F2E79EC201160912AB48849A5B5558343000042E`（带调试字符串下载器）、`CECC5BBA6193D744837E689E68BC25C43EDA7235`（`Win32/Emotet.DG` x86 下载器）、`D938849F4C9D7892CD1558C8EDA634DADFAD2F5A`（`Win64/Emotet.AO` Chrome 信用卡窃密模块）。
  * C&C 通信采用非标准端口（如 `7080`）与 AES/ECDH 加密通道，已知代表性节点包括 `1.234.2[.]232`、`5.9.116[.]246`、`5.135.159[.]50`、`37.44.244[.]177`、`45.79.80[.]198` 等被入侵或租用基础设施。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [What's up with Emotet? (OneNote campaign analysis) - ESET WeLiveSecurity](https://www.eset.com/jp/blog/welivesecurity/whats-up-with-emotet)
